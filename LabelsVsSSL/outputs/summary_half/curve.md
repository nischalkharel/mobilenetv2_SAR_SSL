# Labels versus SSL on the same pictures: frozen ATRNet-STAR accuracy

Key. Backbone: MobileNetV2 from the ImageNet start, then ONE of: nothing (no SSL); SSL with the published DINO crop recipe and random crops on every picture of the source dataset, no labels; labeled training on a share of the same pictures (object chips with class labels, or whole pictures with boxes). Test: the backbone is frozen, a logistic-regression classifier is trained on 1 %, 3 % or 10 % of the ATRNet-STAR labels and scored on the ATRNet-STAR test set. Numbers are test accuracy in %, the mean over the repeats; in brackets, in how many repeats the labeled backbone is above its SSL partner (repeat k with repeat k). Labeled pictures and objects are the mean over the repeats.

Labeled-training backbone scored here: `frozen_atrnet_half` (frozen_atrnet = after the last epoch, the main result; frozen_atrnet_best = the epoch picked on the source's selection set; _quarter / _half = after 1/4 and 1/2 of the epochs, 100 % runs only).

## Source: SARDet-100K

| training on the source | labeled pictures | labeled objects | GPU minutes | ATRNet-STAR 1 % labels | ATRNet-STAR 3 % labels | ATRNet-STAR 10 % labels |
|---|---|---|---|---|---|---|
| none (ImageNet start) | 0 | 0 | 0 | 10.1 | 13.9 | 19.2 |
| SSL, plain DINO, every picture, no labels | 0 | 0 | see README | 16.2 (3 repeats) | 23.5 (3 repeats) | 33.7 (3 repeats) |
| labeled chips (classification), 100 % of the pictures | 94034 | 197686 | 34 | 11.9 (0/3) | 16.2 (0/3) | 22.7 (0/3) |
| labeled boxes (detector), 100 % of the pictures | 94034 | 197686 | 285 | 16.3 (2/3) | 22.9 (0/3) | 31.9 (0/3) |

Where labels catch up with SSL (only shares run in all 3 repeats count):
- labeled chips (classification), ATRNet-STAR 1 % labels: mean first reaches the SSL mean at no tested share; stays at or above it from no tested share upward; above SSL in every repeat first at no tested share.
- labeled chips (classification), ATRNet-STAR 3 % labels: mean first reaches the SSL mean at no tested share; stays at or above it from no tested share upward; above SSL in every repeat first at no tested share.
- labeled chips (classification), ATRNet-STAR 10 % labels: mean first reaches the SSL mean at no tested share; stays at or above it from no tested share upward; above SSL in every repeat first at no tested share.
- labeled boxes (detector), ATRNet-STAR 1 % labels: mean first reaches the SSL mean at 100 % of the pictures; stays at or above it from 100 % of the pictures upward; above SSL in every repeat first at no tested share.
- labeled boxes (detector), ATRNet-STAR 3 % labels: mean first reaches the SSL mean at no tested share; stays at or above it from no tested share upward; above SSL in every repeat first at no tested share.
- labeled boxes (detector), ATRNet-STAR 10 % labels: mean first reaches the SSL mean at no tested share; stays at or above it from no tested share upward; above SSL in every repeat first at no tested share.

Chart: `labels_vs_ssl_sardet.png`.

## Source: FAIR-CSAR

| training on the source | labeled pictures | labeled objects | GPU minutes | ATRNet-STAR 1 % labels | ATRNet-STAR 3 % labels | ATRNet-STAR 10 % labels |
|---|---|---|---|---|---|---|
| none (ImageNet start) | 0 | 0 | 0 | 10.1 | 13.9 | 19.2 |
| SSL, plain DINO, every picture, no labels | 0 | 0 | see README | 17.6 (3 repeats) | 25.9 (3 repeats) | 36.2 (3 repeats) |
| labeled chips (classification), 100 % of the pictures | 10769 | 18990 | 21 | 15.0 (0/3) | 20.8 (0/3) | 28.9 (0/3) |
| labeled boxes (detector), 100 % of the pictures | 10769 | 18515 | 78 | 13.8 (0/3) | 19.5 (0/3) | 26.9 (0/3) |

Where labels catch up with SSL (only shares run in all 3 repeats count):
- labeled chips (classification), ATRNet-STAR 1 % labels: mean first reaches the SSL mean at no tested share; stays at or above it from no tested share upward; above SSL in every repeat first at no tested share.
- labeled chips (classification), ATRNet-STAR 3 % labels: mean first reaches the SSL mean at no tested share; stays at or above it from no tested share upward; above SSL in every repeat first at no tested share.
- labeled chips (classification), ATRNet-STAR 10 % labels: mean first reaches the SSL mean at no tested share; stays at or above it from no tested share upward; above SSL in every repeat first at no tested share.
- labeled boxes (detector), ATRNet-STAR 1 % labels: mean first reaches the SSL mean at no tested share; stays at or above it from no tested share upward; above SSL in every repeat first at no tested share.
- labeled boxes (detector), ATRNet-STAR 3 % labels: mean first reaches the SSL mean at no tested share; stays at or above it from no tested share upward; above SSL in every repeat first at no tested share.
- labeled boxes (detector), ATRNet-STAR 10 % labels: mean first reaches the SSL mean at no tested share; stays at or above it from no tested share upward; above SSL in every repeat first at no tested share.

Chart: `labels_vs_ssl_fair.png`.
