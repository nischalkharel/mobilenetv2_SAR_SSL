"""MobileViT-XS: the only file in this folder that knows the model.

Everything else in MobileViT_DINO/ (DINO training, fine-tuning, the frozen test) is the code the MobileNetV2 runs used,
read from its own folders and not edited. Those files ask this one for four things:

    Backbone(imagenet_init)        the network DINO trains: image batch -> one feature vector per image (384 numbers)
    export_backbone(...)           how the network is saved after SSL (and checked by loading it again)
    build_classifier(init, n)      backbone + a new n-class layer, for fine-tuning
    load_finetuned(file, n)        a fine-tuned model read back for scoring

What MobileViT-XS is: a small hybrid network (Mehta and Rastegari, 2022). It starts and ends with MobileNetV2-style
convolution blocks and has three "MobileViT blocks" in between, where the feature map is cut into 2 x 2 patches and
transformer layers (self-attention) mix information across the whole picture. Backbone size: 1,932,848 parameters
(MobileNetV2's backbone: 2,223,872). The implementation is timm's `mobilevit_xs` (pip package timm, version in README.md).

Two things differ from MobileNetV2 and are handled HERE, so nothing in the DINO code changes:

1. Input values. These ImageNet weights (Apple's cvnets release) were trained on pixel values between 0 and 1 with NO
   mean / spread step (timm lists mean 0, std 1 for them). Our data code hands every network the usual ImageNet-normalized
   picture, so `Backbone.forward` first undoes that step. The data code stays byte-identical to the MobileNetV2 runs and
   the network still sees the kind of input its starting weights expect.
2. Crop sizes. A MobileViT block needs a feature map whose height and width are even (it cuts 2 x 2 patches). A 224-px
   crop gives 28, 14 and 7 at the three blocks; a 96-px crop gives 12, 6 and 3. Where the size is odd (7 and 3), timm's
   block resizes the map up to the next even size before the attention layers and back after them. Nothing to configure.

Sizes not to confuse:
    384   feature vector per image (after the last 1 x 1 convolution and global average pooling)
    4096  DINO head output (config "out_dim"); unrelated to the number of classes
    40    ATRNet-STAR classes; only used in fine-tuning and the frozen test
"""
import hashlib
import os
from pathlib import Path

import timm
import torch
from torch import nn

HERE = Path(__file__).resolve().parent

ARCH = "mobilevit_xs"                      # written into every saved file; a file from another model is refused
TITLE = "MobileViT-XS"
FEATURE_DIM = 384
IMAGENET_NAME = "timm mobilevit_xs.cvnets_in1k (Apple cvnets ImageNet-1k weights)"
# Saved once by download_weights.py. On another machine set the environment variable instead of editing this line.
IMAGENET_WEIGHTS = Path(os.environ.get("MOBILEVIT_XS_IMAGENET_WEIGHTS",
                                       HERE / "checkpoints" / "pretrained" / "mobilevit_xs_cvnets_in1k.pth"))
# Content hash of the starting weights (tensor values, not the file): the PC and CRC must start from the same numbers.
IMAGENET_STATE_SHA256 = "f807fab2163a42a1644a42cfd460c1aa717bbba229545130896ebd2acec64214"
IMAGENET_MEAN = (0.485, 0.456, 0.406)      # the step our data code applies (SARDet/shared/ssl_data.py, the fine-tune transform)
IMAGENET_STD = (0.229, 0.224, 0.225)
FIRST_LAYER_SEES = "pixel values 0..1"     # checked by tests.py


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
    """timm's MobileViT-XS without its ImageNet classifier, random weights: picture batch -> (batch, 384)."""
    return timm.create_model(ARCH, pretrained=False, num_classes=0)


def load_imagenet_state() -> dict:
    if not IMAGENET_WEIGHTS.exists():
        raise FileNotFoundError(f"{IMAGENET_WEIGHTS} not found: run  python MobileViT_DINO/download_weights.py  once "
                                "(or set MOBILEVIT_XS_IMAGENET_WEIGHTS)")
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
    """MobileViT-XS as a DINO backbone: (batch, 3, H, W) ImageNet-normalized -> (batch, 384). Works for 224 and 96 px.

    The network sits in `self.features`, so `self.features.state_dict()` is exactly what gets saved and loaded (the same
    arrangement as the MobileNetV2 backbone, whose saved keys are those of torchvision's `model.features`).
    """

    def __init__(self, imagenet_init: bool):
        super().__init__()
        self.features = fresh_features()
        if imagenet_init:
            self.features.load_state_dict(load_imagenet_state(), strict=True)    # fails loudly on any missing key
        self.feature_dim = FEATURE_DIM
        # not saved with the weights (persistent=False): fixed numbers, not something that is learned
        self.register_buffer("in_mean", torch.tensor(IMAGENET_MEAN).view(1, 3, 1, 1), persistent=False)
        self.register_buffer("in_std", torch.tensor(IMAGENET_STD).view(1, 3, 1, 1), persistent=False)

    def forward(self, x):
        x = x * self.in_std + self.in_mean      # undo the ImageNet mean / spread step: back to pixel values 0..1 (see top)
        return self.features(x)                 # convolutions + MobileViT blocks + global average pool -> (batch, 384)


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
    """Backbone + one new linear layer (384 -> classes). The layer starts like the MobileNetV2 fine-tune's new layer
    (weights normal with spread 0.01, biases 0). No dropout: timm's MobileViT classifier has none by default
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
