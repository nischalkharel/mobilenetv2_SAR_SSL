"""ResNet-50: the only file in this folder that knows the model.

Everything else in ResNet50_DINO/ (DINO training, fine-tuning, the frozen test) is the code the MobileNetV2 runs used,
read from its own folders and not edited. Those files ask this one for four things:

    Backbone(imagenet_init)        the network DINO trains: image batch -> one feature vector per image (2048 numbers)
    export_backbone(...)           how the network is saved after SSL (and checked by loading it again)
    build_classifier(init, n)      backbone + a new n-class layer, for fine-tuning
    load_finetuned(file, n)        a fine-tuned model read back for scoring

Why ResNet-50: it is the convolutional network the DINO paper itself trained, and with 23,508,032 backbone parameters it
is about ten times MobileNetV2 (2,223,872). It answers one question: with the same DINO recipe and the same pictures,
does a much larger network learn more? It is the reference for "is the small model the limit", not a deployment candidate.

How it is used: torchvision's `resnet50` with its ImageNet class layer (`fc`) replaced by a pass-through, which is exactly
what the DINO repository does for ResNets (utils.py MultiCropWrapper: `backbone.fc = nn.Identity()`). The output is then
the 2048 numbers after the network's own global average pooling. Its ImageNet weights expect the usual ImageNet mean /
spread step, which our data code already applies, so the input needs no change.

One thing to know: the DINO repository's README trains ResNet-50 with another optimizer recipe (SGD, lr 0.03, weight decay
1e-4, crop areas 0.14-1 and 0.05-0.14). Here the recipe of the MobileNetV2 runs is kept unchanged (AdamW and the crop
areas in the config), because the question is what changes when ONLY the network changes.

Sizes not to confuse:
    2048  feature vector per image (after global average pooling)
    4096  DINO head output (config "out_dim"); unrelated to the number of classes
    40    ATRNet-STAR classes; only used in fine-tuning and the frozen test
"""
import hashlib
import os
from pathlib import Path

import torch
from torch import nn
from torchvision.models import resnet50

HERE = Path(__file__).resolve().parent

ARCH = "resnet50"                          # written into every saved file; a file from another model is refused
TITLE = "ResNet-50"
FEATURE_DIM = 2048
IMAGENET_NAME = "torchvision ResNet50_Weights.IMAGENET1K_V2"
# Saved once by download_weights.py. On another machine set the environment variable instead of editing this line.
IMAGENET_WEIGHTS = Path(os.environ.get("RESNET50_IMAGENET_WEIGHTS",
                                       HERE / "checkpoints" / "pretrained" / "resnet50_imagenet1k_v2.pth"))
# Content hash of the starting weights (tensor values, not the file): the PC and CRC must start from the same numbers.
IMAGENET_STATE_SHA256 = "6221ecfb7503373babab23666f6b5e7c4b91e48d88191b7df8e3c06efeba50cc"
IMAGENET_MEAN = (0.485, 0.456, 0.406)      # the step our data code applies; ResNet-50's ImageNet weights expect it
IMAGENET_STD = (0.229, 0.224, 0.225)
FIRST_LAYER_SEES = "the ImageNet-normalized picture"     # checked by tests.py


# ---- hashes (same definitions as SARDet/shared/run_record.py) ---------------------------------------------------------
def file_sha256(path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def state_sha256(state: dict) -> str:
    h = hashlib.sha256()
    for k in sorted(state):
        h.update(k.encode())
        h.update(state[k].detach().cpu().contiguous().numpy().tobytes())
    return h.hexdigest()


# ---- the network -------------------------------------------------------------------------------------------------------
def fresh_features() -> nn.Module:
    """torchvision's ResNet-50 without its ImageNet class layer, random weights: picture batch -> (batch, 2048)."""
    net = resnet50(weights=None)
    net.fc = nn.Identity()                  # as the DINO repository does; the saved weights then have no `fc` entries
    return net


def load_imagenet_state() -> dict:
    if not IMAGENET_WEIGHTS.exists():
        raise FileNotFoundError(f"{IMAGENET_WEIGHTS} not found: run  python ResNet50_DINO/download_weights.py  once "
                                "(or set RESNET50_IMAGENET_WEIGHTS)")
    state = torch.load(IMAGENET_WEIGHTS, map_location="cpu", weights_only=True)
    got = state_sha256(state)
    if got != IMAGENET_STATE_SHA256:
        raise ValueError(f"{IMAGENET_WEIGHTS} holds other weights than the ones this study starts from "
                         f"(content hash {got[:12]}..., expected {IMAGENET_STATE_SHA256[:12]}...)")
    return state


def imagenet_weights_record() -> dict:
    """What a run writes down about its starting point."""
    return {"architecture": ARCH, "weights": IMAGENET_NAME, "file": str(IMAGENET_WEIGHTS),
            "sha256": file_sha256(IMAGENET_WEIGHTS), "state_sha256": IMAGENET_STATE_SHA256}


class Backbone(nn.Module):
    """ResNet-50 as a DINO backbone: (batch, 3, H, W) ImageNet-normalized -> (batch, 2048). Works for 224 and 96 px.

    The network sits in `self.features`, so `self.features.state_dict()` is exactly what gets saved and loaded (the same
    arrangement as the MobileNetV2 backbone, whose saved keys are those of torchvision's `model.features`).
    """

    def __init__(self, imagenet_init: bool):
        super().__init__()
        self.features = fresh_features()
        if imagenet_init:
            self.features.load_state_dict(load_imagenet_state(), strict=True)    # fails loudly on any missing key
        self.feature_dim = FEATURE_DIM

    def forward(self, x):
        return self.features(x)                 # convolution stages + global average pool -> (batch, 2048)


# ---- saving and loading the backbone after SSL -------------------------------------------------------------------------
def export_backbone(features_state: dict, path, metadata: dict) -> dict:
    """Write the SSL result: {"architecture", "backbone_state_dict", ...run records}. Loaded again strictly as a check.
    Same file layout as the MobileNetV2 export (SARDet/shared/backbone.py) plus the "architecture" field."""
    fresh = fresh_features()
    fresh.load_state_dict(features_state, strict=True)
    state = {k: v.detach().cpu().clone() for k, v in features_state.items()}
    record = dict(metadata)
    record.update(architecture=ARCH, backbone_state_dict=state, num_tensors=len(state), state_sha256=state_sha256(state))
    path = Path(path)
    tmp = path.with_suffix(".tmp")
    torch.save(record, tmp)                                  # written to a temporary name first: a kill never leaves half a file
    torch.load(tmp, map_location="cpu", weights_only=True)   # must be readable without running any pickled code
    os.replace(tmp, path)
    record["file_sha256"] = file_sha256(path)
    return {k: v for k, v in record.items() if k != "backbone_state_dict"}


def load_backbone_file(path):
    """(backbone weights, the run records stored with them) from a file written by export_backbone."""
    record = torch.load(path, map_location="cpu", weights_only=True)
    if record.get("architecture") != ARCH:
        raise ValueError(f"{path} is not a {TITLE} backbone (architecture field: {record.get('architecture')!r})")
    state = record.pop("backbone_state_dict")
    return state, record


# ---- the model that is fine-tuned ---------------------------------------------------------------------------------------
class Classifier(nn.Module):
    """Backbone + one new linear layer (2048 -> classes). The layer starts like the MobileNetV2 fine-tune's new layer
    (weights normal with spread 0.01, biases 0). No dropout: torchvision's ResNet classifier has none
    (MobileNetV2's standard classifier has Dropout 0.2; that difference belongs to the two architectures)."""

    def __init__(self, backbone: Backbone, num_classes: int):
        super().__init__()
        self.backbone = backbone
        self.classifier = nn.Linear(FEATURE_DIM, num_classes)
        nn.init.normal_(self.classifier.weight, 0, 0.01)
        nn.init.zeros_(self.classifier.bias)

    def forward(self, x):
        return self.classifier(self.backbone(x))


def build_backbone(init_cfg: dict) -> Backbone:
    """init_cfg["type"]: "imagenet" (no SSL), "backbone_checkpoint" (a file from an SSL run) or "none" (random)."""
    kind = init_cfg["type"]
    if kind not in ("imagenet", "backbone_checkpoint", "none"):
        raise ValueError(f"unknown init type: {kind}")
    net = Backbone(imagenet_init=(kind == "imagenet"))
    if kind == "backbone_checkpoint":
        state, _ = load_backbone_file(init_cfg["backbone_checkpoint"])
        net.features.load_state_dict(state, strict=True)
    return net


def build_classifier(init_cfg: dict, num_classes: int) -> nn.Module:
    return Classifier(build_backbone(init_cfg), num_classes)


def init_provenance(init_cfg: dict) -> dict:
    """Where a fine-tune starts, with hashes; for an SSL backbone also its full SSL record."""
    if init_cfg["type"] == "imagenet":
        return {"type": "imagenet", **imagenet_weights_record()}
    file = Path(init_cfg["backbone_checkpoint"])
    _, record = load_backbone_file(file)
    return {"type": "backbone_checkpoint", "architecture": ARCH, "file": str(file), "sha256": file_sha256(file), "ssl_record": record}


def load_finetuned(checkpoint_path, num_classes: int):
    """Rebuild a fine-tuned model (backbone + class layer) from a run's best.pt, for scoring."""
    ckpt = torch.load(checkpoint_path, map_location="cpu", weights_only=False)
    model = build_classifier({"type": "none"}, num_classes)
    model.load_state_dict(ckpt["model_state_dict"], strict=True)
    return model, ckpt
