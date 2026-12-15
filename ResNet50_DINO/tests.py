"""Checks that protect the comparison with the MobileNetV2 runs. No training, about a minute on the PC.

    python ResNet50_DINO/tests.py

1. The ImageNet starting weights load strictly and are the expected ones (content hash).
2. The network gives one 2048-number vector per picture for 224-px and 96-px crops, and the same answer twice in evaluation mode.
3. The input step: the network's first layer receives the ImageNet-normalized picture (what these ImageNet weights were trained on).
4. A saved backbone loads back to exactly the same weights; a file of another architecture is refused.
5. Every config equals the MobileNetV2 run's config (CropPlacement/configs) in every section: crops, DINO settings,
   optimizer, steps. Only the run name, the note and "architecture" differ.
6. train_ssl.py and finetune.py really exchange the network (the three + three names point at backbone.py).
7. The fine-tune model: ImageNet start -> 40 class scores; a saved fine-tuned model loads back strictly.
Writes ResNet50_DINO/outputs/tests_report.json.
"""
import importlib.util
import json
import sys
import tempfile
from datetime import datetime
from pathlib import Path

import torch

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(HERE))
import backbone as B  # noqa: E402
import runs  # noqa: E402

REPORT = {}


def check(name, ok, detail=""):
    REPORT[name] = {"passed": bool(ok), "detail": detail}
    print(f"  {'ok  ' if ok else 'FAIL'}  {name}{'  (' + detail + ')' if detail else ''}", flush=True)
    if not ok:
        raise SystemExit(f"FAILED: {name}")


def load_script(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    torch.manual_seed(0)
    print(f"{B.TITLE} checks")
    # 1
    state = B.load_imagenet_state()                             # raises if the file is missing or holds other weights
    net = B.Backbone(imagenet_init=True).eval()
    n = sum(p.numel() for p in net.features.parameters())
    check("ImageNet weights load strictly and match the expected content hash", B.state_sha256(state) == B.IMAGENET_STATE_SHA256, f"{n:,} backbone parameters")
    # 2
    with torch.no_grad():
        big, small = torch.randn(2, 3, 224, 224), torch.randn(2, 3, 96, 96)
        fb, fs = net(big), net(small)
        again = net(big)
    check("one feature vector per picture at 224 px and 96 px", fb.shape == (2, B.FEATURE_DIM) and fs.shape == (2, B.FEATURE_DIM), f"{tuple(fb.shape)}, {tuple(fs.shape)}")
    check("evaluation mode gives the same features twice", torch.equal(fb, again))
    # 3
    seen = {}
    first = next(m for m in net.features.modules() if isinstance(m, torch.nn.Conv2d))
    hook = first.register_forward_hook(lambda m, inp, out: seen.update(x=inp[0].detach()))
    raw = torch.rand(2, 1, 64, 64).expand(-1, 3, -1, -1)       # a gray picture with values 0..1, as the data code makes it
    mean, std = torch.tensor(B.IMAGENET_MEAN).view(1, 3, 1, 1), torch.tensor(B.IMAGENET_STD).view(1, 3, 1, 1)
    with torch.no_grad():
        net((raw - mean) / std)                                 # what the data code hands to every network
    hook.remove()
    want = getattr(B, "FIRST_LAYER_SEES", "pixel values 0..1")
    target = raw if want == "pixel values 0..1" else (raw - mean) / std
    check(f"the first layer receives {want}", torch.allclose(seen["x"], target, atol=1e-5), f"largest difference {float((seen['x'] - target).abs().max()):.2e}")
    # 4
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "backbone_test.pth"
        meta = B.export_backbone(net.features.state_dict(), f, {"note": "tests.py"})
        back, record = B.load_backbone_file(f)
        same = all(torch.equal(back[k], v) for k, v in net.features.state_dict().items()) and len(back) == len(net.features.state_dict())
        check("a saved backbone loads back to the same weights", same and record["architecture"] == B.ARCH, f"{meta['num_tensors']} tensors")
        other = torch.load(f, map_location="cpu", weights_only=True)
        other["architecture"] = "some_other_model"
        torch.save(other, f)
        try:
            B.load_backbone_file(f)
            refused = False
        except ValueError:
            refused = True
        check("a backbone file of another architecture is refused", refused)
    # 5
    diffs = []
    for key in runs.ROWS:
        ours = json.loads(runs.config_file(key).read_text(encoding="utf-8"))
        theirs = json.loads((REPO / "CropPlacement" / "configs" / f"{runs.ROWS[key]}.json").read_text(encoding="utf-8"))
        a = {k: v for k, v in ours.items() if k not in ("run_name", "_note", "architecture")}
        b = {k: v for k, v in theirs.items() if k not in ("run_name", "_note")}
        if a != b or ours["architecture"] != B.ARCH or not ours["run_name"].endswith("_ssl_" + B.ARCH):
            diffs.append(key)
    check("every config equals the MobileNetV2 run's config except name, note and architecture", not diffs, f"{len(runs.ROWS)} configs" if not diffs else f"differ: {diffs}")
    # 6
    ssl = load_script("this_train_ssl", HERE / "train_ssl.py")
    ok = (ssl.regiondino.MobileNetV2Backbone is B.Backbone and ssl.region_engine.export_backbone is B.export_backbone
          and ssl.region_engine.imagenet_weights_record is B.imagenet_weights_record)
    check("train_ssl.py: DINO builds, saves and records this folder's network", ok)
    ft = load_script("this_finetune", HERE / "finetune.py")
    ok = (ft.train_supervised.build_model is B.build_classifier and ft.train_supervised.init_provenance is B.init_provenance
          and ft.evaluate.load_finetuned is B.load_finetuned)
    check("finetune.py: training and scoring build this folder's network", ok)
    # 7
    model = B.build_classifier({"type": "imagenet", "backbone_checkpoint": None}, 40).eval()
    with torch.no_grad():
        out = model(big)
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "best.pt"
        torch.save({"model_state_dict": model.state_dict()}, f)
        again_model, _ = B.load_finetuned(f, 40)
        with torch.no_grad():
            same = torch.equal(again_model.eval()(big), out)
    check("fine-tune model: 40 class scores, and a saved one loads back strictly", out.shape == (2, 40) and same)

    out_file = HERE / "outputs" / "tests_report.json"
    out_file.parent.mkdir(exist_ok=True)
    out_file.write_text(json.dumps({"architecture": B.ARCH, "when": datetime.now().isoformat(timespec="seconds"), "torch": torch.__version__,
                                    "all_passed": True, "checks": REPORT}, indent=1), encoding="utf-8")
    print(f"all {len(REPORT)} checks passed; report: {out_file}")


if __name__ == "__main__":
    main()
