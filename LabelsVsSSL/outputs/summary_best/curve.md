# Labels versus SSL on the same pictures: frozen ATRNet-STAR accuracy

Key. Backbone: MobileNetV2 from the ImageNet start, then ONE of: nothing (no SSL); SSL with the published DINO crop recipe and random crops on every picture of the source dataset, no labels; labeled training on a share of the same pictures (object chips with class labels, or whole pictures with boxes). Test: the backbone is frozen, a logistic-regression classifier is trained on 1 %, 3 % or 10 % of the ATRNet-STAR labels and scored on the ATRNet-STAR test set. Numbers are test accuracy in %, the mean over the repeats; in brackets, in how many repeats the labeled backbone is above its SSL partner (repeat k with repeat k). Labeled pictures and objects are the mean over the repeats.

Labeled-training backbone scored here: `frozen_atrnet_best` (frozen_atrnet = after the last epoch, the main result; frozen_atrnet_best = the epoch picked on the source's selection set; _quarter / _half = after 1/4 and 1/2 of the epochs, 100 % runs only).

## Source: SARDet-100K

| training on the source | labeled pictures | labeled objects | GPU minutes | ATRNet-STAR 1 % labels | ATRNet-STAR 3 % labels | ATRNet-STAR 10 % labels |
|---|---|---|---|---|---|---|
| none (ImageNet start) | 0 | 0 | 0 | 10.1 | 13.9 | 19.2 |
| SSL, plain DINO, every picture, no labels | 0 | 0 | see README | 16.2 (3 repeats) | 23.5 (3 repeats) | 33.7 (3 repeats) |
| labeled chips (classification), 1 % of the pictures | 952 | 2102 | 5 | 13.0 (0/3) | 18.6 (0/3) | 25.0 (0/3) |
| labeled chips (classification), 3 % of the pictures | 2844 | 5990 | 9 | 14.1 (0/3) | 20.3 (0/3) | 27.0 (0/3) |
| labeled chips (classification), 10 % of the pictures | 9455 | 20056 | 23 | 12.9 (0/3) | 18.6 (0/3) | 26.8 (0/3) |
| labeled chips (classification), 20 % of the pictures | 18916 | 39702 | 13 | 12.2 (0/3) | 17.8 (0/3) | 25.8 (0/3) |
| labeled chips (classification), 30 % of the pictures | 28369 | 59767 | 18 | 12.0 (0/3) | 16.9 (0/3) | 24.1 (0/3) |
| labeled chips (classification), 40 % of the pictures | 37826 | 79483 | 17 | 12.3 (0/3) | 17.9 (0/3) | 24.9 (0/3) |
| labeled chips (classification), 50 % of the pictures | 47253 | 99583 | 18 | 12.3 (0/3) | 17.9 (0/3) | 25.6 (0/3) |
| labeled chips (classification), 60 % of the pictures | 56713 | 119550 | 21 | 12.4 (0/3) | 17.4 (0/3) | 24.9 (0/3) |
| labeled chips (classification), 70 % of the pictures | 66165 | 139541 | 24 | 11.5 (0/3) | 17.0 (0/3) | 23.2 (0/3) |
| labeled chips (classification), 80 % of the pictures | 75604 | 159389 | 27 | 12.5 (0/3) | 17.1 (0/3) | 23.9 (0/3) |
| labeled chips (classification), 90 % of the pictures | 85051 | 178681 | 30 | 11.8 (0/3) | 17.4 (0/3) | 24.0 (0/3) |
| labeled chips (classification), 100 % of the pictures | 94034 | 197686 | 34 | 12.1 (0/3) | 17.3 (0/3) | 23.6 (0/3) |
| labeled boxes (detector), 1 % of the pictures | 952 | 2102 | 32 | 14.3 (0/3) | 19.6 (0/3) | 26.4 (0/3) |
| labeled boxes (detector), 3 % of the pictures | 2844 | 5990 | 39 | 14.6 (0/3) | 20.3 (0/3) | 27.9 (0/3) |
| labeled boxes (detector), 10 % of the pictures | 9455 | 20056 | 64 | 15.7 (1/3) | 22.1 (0/3) | 30.1 (0/3) |
| labeled boxes (detector), 20 % of the pictures | 18916 | 39702 | 80 | 16.0 (0/3) | 22.5 (0/3) | 30.8 (0/3) |
| labeled boxes (detector), 30 % of the pictures | 28369 | 59767 | 118 | 15.7 (0/3) | 22.4 (0/3) | 31.0 (0/3) |
| labeled boxes (detector), 40 % of the pictures | 37826 | 79483 | 116 | 16.7 (3/3) | 23.3 (1/3) | 31.9 (0/3) |
| labeled boxes (detector), 50 % of the pictures | 47253 | 99583 | 145 | 16.3 (1/3) | 23.3 (1/3) | 31.8 (0/3) |
| labeled boxes (detector), 60 % of the pictures | 56713 | 119550 | 172 | 16.6 (2/3) | 23.2 (0/3) | 32.1 (0/3) |
| labeled boxes (detector), 70 % of the pictures | 66165 | 139541 | 201 | 16.7 (2/3) | 23.4 (1/3) | 32.8 (1/3) |
| labeled boxes (detector), 80 % of the pictures | 75604 | 159389 | 227 | 16.2 (1/3) | 23.0 (0/3) | 31.9 (0/3) |
| labeled boxes (detector), 90 % of the pictures | 85051 | 178681 | 256 | 16.6 (2/3) | 23.3 (2/3) | 31.8 (0/3) |
| labeled boxes (detector), 100 % of the pictures | 94034 | 197686 | 285 | 16.7 (3/3) | 23.2 (1/3) | 31.0 (0/3) |

Where labels catch up with SSL (only shares run in all 3 repeats count):
- labeled chips (classification), ATRNet-STAR 1 % labels: mean first reaches the SSL mean at no tested share; stays at or above it from no tested share upward; above SSL in every repeat first at no tested share.
- labeled chips (classification), ATRNet-STAR 3 % labels: mean first reaches the SSL mean at no tested share; stays at or above it from no tested share upward; above SSL in every repeat first at no tested share.
- labeled chips (classification), ATRNet-STAR 10 % labels: mean first reaches the SSL mean at no tested share; stays at or above it from no tested share upward; above SSL in every repeat first at no tested share.
- labeled boxes (detector), ATRNet-STAR 1 % labels: mean first reaches the SSL mean at 40 % of the pictures; stays at or above it from 90 % of the pictures upward; above SSL in every repeat first at 40 % of the pictures.
- labeled boxes (detector), ATRNet-STAR 3 % labels: mean first reaches the SSL mean at no tested share; stays at or above it from no tested share upward; above SSL in every repeat first at no tested share.
- labeled boxes (detector), ATRNet-STAR 10 % labels: mean first reaches the SSL mean at no tested share; stays at or above it from no tested share upward; above SSL in every repeat first at no tested share.

Chart: `labels_vs_ssl_sardet.png`.

## Source: FAIR-CSAR

| training on the source | labeled pictures | labeled objects | GPU minutes | ATRNet-STAR 1 % labels | ATRNet-STAR 3 % labels | ATRNet-STAR 10 % labels |
|---|---|---|---|---|---|---|
| none (ImageNet start) | 0 | 0 | 0 | 10.1 | 13.9 | 19.2 |
| SSL, plain DINO, every picture, no labels | 0 | 0 | see README | 17.6 (3 repeats) | 25.9 (3 repeats) | 36.2 (3 repeats) |
| labeled chips (classification), 1 % of the pictures | 130 | 290 | 2 | 10.9 (0/3) | 14.7 (0/3) | 18.9 (0/3) |
| labeled chips (classification), 3 % of the pictures | 300 | 575 | 2 | 11.5 (0/3) | 15.4 (0/3) | 20.8 (0/3) |
| labeled chips (classification), 10 % of the pictures | 1074 | 1914 | 3 | 13.4 (0/3) | 18.1 (0/3) | 25.0 (0/3) |
| labeled chips (classification), 20 % of the pictures | 2071 | 3803 | 5 | 14.3 (0/3) | 20.4 (0/3) | 27.9 (0/3) |
| labeled chips (classification), 30 % of the pictures | 3160 | 5702 | 7 | 14.8 (0/3) | 19.9 (0/3) | 26.8 (0/3) |
| labeled chips (classification), 40 % of the pictures | 4226 | 7600 | 9 | 15.0 (0/3) | 21.0 (0/3) | 28.6 (0/3) |
| labeled chips (classification), 50 % of the pictures | 5305 | 9496 | 11 | 14.3 (0/3) | 20.9 (0/3) | 26.7 (0/3) |
| labeled chips (classification), 60 % of the pictures | 6374 | 11400 | 13 | 15.5 (0/3) | 21.5 (0/3) | 29.4 (0/3) |
| labeled chips (classification), 70 % of the pictures | 7424 | 13293 | 15 | 14.7 (0/3) | 21.1 (0/3) | 29.1 (0/3) |
| labeled chips (classification), 80 % of the pictures | 8500 | 15195 | 17 | 15.0 (0/3) | 20.8 (0/3) | 28.5 (0/3) |
| labeled chips (classification), 90 % of the pictures | 9635 | 17095 | 19 | 15.0 (0/3) | 21.1 (0/3) | 29.2 (0/3) |
| labeled chips (classification), 100 % of the pictures | 10769 | 18990 | 21 | 14.9 (0/3) | 20.9 (0/3) | 28.7 (0/3) |
| labeled boxes (detector), 1 % of the pictures | 130 | 224 | 25 | 8.4 (0/3) | 11.7 (0/3) | 14.9 (0/3) |
| labeled boxes (detector), 3 % of the pictures | 300 | 519 | 31 | 9.2 (0/3) | 12.5 (0/3) | 16.0 (0/3) |
| labeled boxes (detector), 10 % of the pictures | 1074 | 1828 | 34 | 10.4 (0/3) | 14.4 (0/3) | 19.5 (0/3) |
| labeled boxes (detector), 20 % of the pictures | 2071 | 3605 | 50 | 11.7 (0/3) | 16.1 (0/3) | 22.1 (0/3) |
| labeled boxes (detector), 30 % of the pictures | 3160 | 5495 | 41 | 12.6 (0/3) | 17.6 (0/3) | 23.5 (0/3) |
| labeled boxes (detector), 40 % of the pictures | 4226 | 7386 | 52 | 12.7 (0/3) | 17.4 (0/3) | 23.9 (0/3) |
| labeled boxes (detector), 50 % of the pictures | 5305 | 9276 | 62 | 13.1 (0/3) | 19.0 (0/3) | 26.0 (0/3) |
| labeled boxes (detector), 60 % of the pictures | 6374 | 10999 | 72 | 13.7 (0/3) | 18.7 (0/3) | 26.5 (0/3) |
| labeled boxes (detector), 70 % of the pictures | 7424 | 12807 | 56 | 13.1 (0/3) | 19.3 (0/3) | 26.3 (0/3) |
| labeled boxes (detector), 80 % of the pictures | 8500 | 14692 | 62 | 13.7 (0/3) | 18.9 (0/3) | 27.0 (0/3) |
| labeled boxes (detector), 90 % of the pictures | 9635 | 16592 | 69 | 14.0 (0/3) | 19.9 (0/3) | 27.6 (0/3) |
| labeled boxes (detector), 100 % of the pictures | 10769 | 18515 | 78 | 14.1 (0/3) | 19.9 (0/3) | 27.4 (0/3) |

Where labels catch up with SSL (only shares run in all 3 repeats count):
- labeled chips (classification), ATRNet-STAR 1 % labels: mean first reaches the SSL mean at no tested share; stays at or above it from no tested share upward; above SSL in every repeat first at no tested share.
- labeled chips (classification), ATRNet-STAR 3 % labels: mean first reaches the SSL mean at no tested share; stays at or above it from no tested share upward; above SSL in every repeat first at no tested share.
- labeled chips (classification), ATRNet-STAR 10 % labels: mean first reaches the SSL mean at no tested share; stays at or above it from no tested share upward; above SSL in every repeat first at no tested share.
- labeled boxes (detector), ATRNet-STAR 1 % labels: mean first reaches the SSL mean at no tested share; stays at or above it from no tested share upward; above SSL in every repeat first at no tested share.
- labeled boxes (detector), ATRNet-STAR 3 % labels: mean first reaches the SSL mean at no tested share; stays at or above it from no tested share upward; above SSL in every repeat first at no tested share.
- labeled boxes (detector), ATRNet-STAR 10 % labels: mean first reaches the SSL mean at no tested share; stays at or above it from no tested share upward; above SSL in every repeat first at no tested share.

Chart: `labels_vs_ssl_fair.png`.
