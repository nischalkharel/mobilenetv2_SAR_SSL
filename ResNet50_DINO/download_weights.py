"""One-time download of the ImageNet starting weights for ResNet-50. Needs internet (on CRC: a login node).

    python ResNet50_DINO/download_weights.py

Source: torchvision's own ResNet50_Weights.IMAGENET1K_V2 (https://download.pytorch.org/models/resnet50-11ad3fa6.pth,
about 98 MB; torchvision checks the file against the hash in its name). IMAGENET1K_V2 is the same generation of
torchvision weights as the MobileNetV2 start (MobileNet_V2_Weights.IMAGENET1K_V2). The ImageNet class layer is dropped
and the backbone alone is saved:
    ResNet50_DINO/checkpoints/pretrained/resnet50_imagenet1k_v2.pth      (or $RESNET50_IMAGENET_WEIGHTS)
The content hash printed at the end must equal backbone.IMAGENET_STATE_SHA256 on every machine.
"""
import torch
import torchvision
from torch import nn
from torchvision.models import ResNet50_Weights, resnet50

import backbone as B


def main():
    out = B.IMAGENET_WEIGHTS
    out.parent.mkdir(parents=True, exist_ok=True)
    weights = ResNet50_Weights.IMAGENET1K_V2
    full = resnet50(weights=weights, progress=False)                           # downloads into torch's cache if it is not there yet
    full.fc = nn.Identity()                                    # drop the 1000-class ImageNet layer
    features = B.fresh_features()
    features.load_state_dict(full.state_dict(), strict=True)   # every key must match
    torch.save(features.state_dict(), out)

    sha = B.state_sha256(features.state_dict())
    print(f"Architecture: {B.TITLE} (torchvision {torchvision.__version__})\nStarting weights: {weights.name} from {weights.url}\n"
          f"Backbone parameters: {sum(p.numel() for p in features.parameters()):,}\nSaved to: {out}\nContent hash: {sha}")
    if B.IMAGENET_STATE_SHA256 != sha:
        print(f"NOTE: backbone.IMAGENET_STATE_SHA256 is {B.IMAGENET_STATE_SHA256!r}; it must be set to the hash above "
              "(first download) or this machine got other weights than the study uses.")


if __name__ == "__main__":
    main()
