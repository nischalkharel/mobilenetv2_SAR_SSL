"""One-time download of the ImageNet starting weights for MobileViT-XS. Needs internet (on CRC: a login node).

    python MobileViT_DINO/download_weights.py

Source: the timm project's copy of Apple's cvnets release, https://huggingface.co/timm/mobilevit_xs.cvnets_in1k
(file pytorch_model.bin, 9,422,441 bytes; license: Apple's cvnets license, see the page). The download is checked
against the SHA-256 that page lists, read WITHOUT running any pickled code (weights_only=True), loaded strictly into
timm's 1000-class MobileViT-XS, and saved as the backbone alone (the ImageNet class layer is dropped):
    MobileViT_DINO/checkpoints/pretrained/mobilevit_xs_cvnets_in1k.pth      (or $MOBILEVIT_XS_IMAGENET_WEIGHTS)
The content hash printed at the end must equal backbone.IMAGENET_STATE_SHA256 on every machine.
"""
import hashlib
import urllib.request
from pathlib import Path

import timm
import torch

import backbone as B

URL = "https://huggingface.co/timm/mobilevit_xs.cvnets_in1k/resolve/main/pytorch_model.bin"
SOURCE_SHA256 = "7f1967be26dd94dcdb053e916390d5e8233390cda58b58adb458462972d62416"
SOURCE_BYTES = 9422441


def main():
    out = B.IMAGENET_WEIGHTS
    out.parent.mkdir(parents=True, exist_ok=True)
    source_dir = out.parent / "source_mobilevit_xs"            # the downloaded file sits alone in its own folder
    source_dir.mkdir(exist_ok=True)
    src = source_dir / "pytorch_model.bin"
    if not src.exists() or hashlib.sha256(src.read_bytes()).hexdigest() != SOURCE_SHA256:
        print(f"downloading {URL}\n  ({SOURCE_BYTES:,} bytes) -> {src}")
        urllib.request.urlretrieve(URL, src)
    got = hashlib.sha256(src.read_bytes()).hexdigest()
    if got != SOURCE_SHA256:
        raise SystemExit(f"download does not match the expected SHA-256 ({got}); nothing saved")
    state = torch.load(src, map_location="cpu", weights_only=True)

    full = timm.create_model(B.ARCH, pretrained=False)         # with the 1000-class ImageNet layer
    full.load_state_dict(state, strict=True)                   # every key must match timm's MobileViT-XS
    features = B.fresh_features()
    backbone_state = {k: v for k, v in full.state_dict().items() if k in features.state_dict()}
    features.load_state_dict(backbone_state, strict=True)
    dropped = sorted(set(full.state_dict()) - set(backbone_state))
    torch.save(features.state_dict(), out)

    sha = B.state_sha256(features.state_dict())
    print(f"Architecture: {B.TITLE} (timm {timm.__version__})\nStarting weights: {B.IMAGENET_NAME}\n"
          f"Backbone parameters: {sum(p.numel() for p in features.parameters()):,}\n"
          f"Dropped (ImageNet class layer): {dropped}\nSaved to: {out}\nContent hash: {sha}")
    if B.IMAGENET_STATE_SHA256 != sha:
        print(f"NOTE: backbone.IMAGENET_STATE_SHA256 is {B.IMAGENET_STATE_SHA256!r}; it must be set to the hash above "
              "(first download) or this machine got other weights than the study uses.")


if __name__ == "__main__":
    main()
