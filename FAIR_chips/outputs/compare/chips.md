# FAIR-CSAR SL chip classification (22 classes): SSL on the trainval slices, fine-tuned and tested on chips

Mean per-class accuracy on test_clean, % (headline); per split and mean (sd). Then overall accuracy, then both on the full test set.

## Mean per-class accuracy, test_clean

| method | 1pct (s1 / s2 / s3) | mean (sd) | 3pct (s1 / s2 / s3) | mean (sd) | 10pct (s1 / s2 / s3) | mean (sd) |
|---|---|---|---|---|---|---|
| SSL-none / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / ImageNet start | 21.9 / 28.0 / 24.8 | 24.9 (3.1) | 30.5 / 29.5 / 27.5 | 29.2 (1.5) | 40.6 / 39.3 / 38.8 | 39.6 (0.9) |
| SSL-FAIR-CSAR tiles / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 22.2 / 28.6 / 27.9 | 26.2 (3.5) | 29.7 / 30.6 / 31.3 | 30.5 (0.8) | 43.0 / 42.1 / 44.8 | 43.3 (1.3) |
| SSL-FAIR-CSAR tiles / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 25.9 / 29.6 / 28.3 | 27.9 (1.9) | 31.7 / 35.2 / 33.4 | 33.4 (1.8) | 42.5 / 39.8 / 44.8 | 42.4 (2.5) |
| SSL-FAIR-CSAR tiles / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 24.4 / 31.0 / 27.1 | 27.5 (3.3) | 33.1 / 35.5 / 32.9 | 33.8 (1.4) | 41.1 / 40.0 / 45.4 | 42.2 (2.9) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 27.6 / 29.5 / 24.8 | 27.3 (2.4) | 34.3 / 35.1 / 29.4 | 32.9 (3.1) | 44.2 / 43.4 / 43.3 | 43.6 (0.5) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 27.1 / 31.0 / 27.8 | 28.6 (2.1) | 35.1 / 34.4 / 32.6 | 34.0 (1.3) | 42.2 / 44.3 / 44.5 | 43.7 (1.3) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 26.7 / 32.7 / 27.0 | 28.8 (3.3) | 32.7 / 31.8 / 34.1 | 32.9 (1.1) | 39.0 / 41.1 / 44.4 | 41.5 (2.7) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | 26.3 / 31.0 / 28.0 | 28.5 (2.4) | 34.9 / 34.4 / 32.1 | 33.8 (1.5) | 42.5 / 41.9 / 46.5 | 43.7 (2.5) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / teacher-size random windows (control) | 22.7 / 27.0 / 25.3 | 25.0 (2.2) | 30.0 / 32.1 / 32.1 | 31.4 (1.2) | 39.0 / 40.3 / 43.0 | 40.8 (2.1) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | 27.9 / 31.1 / 27.8 | 28.9 (1.9) | 35.4 / 32.9 / 33.6 | 34.0 (1.3) | 45.5 / 42.4 / 46.2 | 44.7 (2.0) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / gradient-size random windows (control) | 22.8 / 29.0 / 27.1 | 26.3 (3.2) | 30.2 / 30.1 / 33.3 | 31.2 (1.8) | 42.2 / 38.7 / 43.2 | 41.4 (2.4) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / LeJEPA | 21.7 / 29.0 / 25.3 | 25.3 (3.6) | 33.3 / 33.7 / 31.4 | 32.8 (1.2) | 40.5 / 44.0 / 41.2 | 41.9 (1.9) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / SparK | 19.6 / 25.2 / 26.8 | 23.9 (3.8) | 28.4 / 28.4 / 29.2 | 28.7 (0.4) | 38.1 / 38.5 / 40.9 | 39.2 (1.5) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 22.0 / 24.0 / 22.2 | 22.7 (1.1) | 28.9 / 27.1 / 27.0 | 27.7 (1.1) | 36.3 / 36.5 / 37.6 | 36.8 (0.7) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 25.2 / 28.2 / 26.3 | 26.6 (1.5) | 30.6 / 32.6 / 32.4 | 31.9 (1.1) | 42.0 / 38.0 / 42.7 | 40.9 (2.5) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 23.0 / 27.4 / 27.1 | 25.8 (2.5) | 27.0 / 30.0 / 30.5 | 29.2 (1.9) | 42.6 / 37.9 / 41.7 | 40.7 (2.5) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / LeJEPA | 18.3 / 24.1 / 21.9 | 21.4 (2.9) | 26.9 / 26.5 / 24.1 | 25.8 (1.5) | 36.0 / 34.8 / 35.5 | 35.4 (0.6) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / SparK | 22.3 / 25.5 / 24.6 | 24.1 (1.7) | 29.0 / 27.5 / 30.7 | 29.1 (1.6) | 39.4 / 37.0 / 39.9 | 38.8 (1.6) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | 25.5 / 29.0 / 26.7 | 27.1 (1.8) | 32.6 / 33.1 / 32.6 | 32.8 (0.3) | 42.1 / 38.9 / 43.5 | 41.5 (2.4) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / teacher-size random windows (control) | 20.8 / 26.9 / 25.6 | 24.4 (3.2) | 28.5 / 25.7 / 29.6 | 27.9 (2.0) | 41.2 / 35.4 / 40.5 | 39.0 (3.2) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | 26.0 / 29.5 / 29.2 | 28.2 (1.9) | 32.5 / 33.4 / 34.7 | 33.5 (1.1) | 44.1 / 40.7 / 44.2 | 43.0 (2.0) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / gradient-size random windows (control) | 21.6 / 27.3 / 25.8 | 24.9 (3.0) | 29.5 / 29.5 / 29.2 | 29.4 (0.1) | 41.8 / 38.9 / 40.8 | 40.5 (1.5) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 27.1 / 29.3 / 27.6 | 28.0 (1.2) | 35.2 / 34.7 / 30.6 | 33.5 (2.6) | 43.9 / 43.2 / 41.8 | 43.0 (1.1) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / LeJEPA | 21.4 / 27.0 / 24.7 | 24.4 (2.8) | 31.3 / 30.4 / 31.5 | 31.1 (0.6) | 40.7 / 40.8 / 42.1 | 41.2 (0.7) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / SparK | 21.7 / 25.7 / 26.1 | 24.5 (2.4) | 28.5 / 31.4 / 29.6 | 29.9 (1.5) | 40.2 / 38.9 / 41.8 | 40.3 (1.4) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO, RegionSSL engine | 27.4 / 27.8 / 28.2 | 27.8 (0.4) | 34.6 / 35.6 / 32.7 | 34.3 (1.5) | 42.7 / 41.6 / 45.5 | 43.3 (2.0) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 24.4 / 26.8 / 25.8 | 25.7 (1.2) | 32.4 / 31.8 / 31.7 | 32.0 (0.3) | 44.9 / 41.9 / 43.8 | 43.5 (1.5) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 26.2 / 28.4 / 25.1 | 26.6 (1.7) | 32.1 / 32.2 / 32.1 | 32.1 (0.1) | 40.2 / 40.6 / 42.5 | 41.1 (1.2) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | 23.7 / 28.1 / 24.9 | 25.6 (2.3) | 32.0 / 32.8 / 29.9 | 31.6 (1.5) | 39.5 / 41.1 / 43.5 | 41.4 (2.0) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / teacher-size random windows (control) | 20.0 / 26.6 / 25.2 | 23.9 (3.5) | 30.0 / 27.5 / 30.6 | 29.3 (1.7) | 38.9 / 39.9 / 41.2 | 40.0 (1.1) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | 25.7 / 29.9 / 26.6 | 27.4 (2.2) | 34.4 / 33.7 / 31.2 | 33.1 (1.7) | 42.7 / 41.8 / 44.0 | 42.8 (1.1) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / gradient-size random windows (control) | 22.4 / 25.3 / 24.8 | 24.2 (1.6) | 31.1 / 30.7 / 29.4 | 30.4 (0.9) | 42.4 / 39.7 / 41.5 | 41.2 (1.4) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at random places | 24.6 / 29.6 / 26.6 | 26.9 (2.5) | 33.3 / 31.9 / 32.7 | 32.6 (0.7) | 41.7 / 39.6 / 45.7 | 42.3 (3.1) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at brightness-rule spots | 25.5 / 30.1 / 25.7 | 27.1 (2.6) | 33.4 / 32.0 / 32.5 | 32.6 (0.7) | 42.7 / 41.3 / 43.2 | 42.4 (1.0) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at SARMAE spots | 26.2 / 30.4 / 25.8 | 27.5 (2.6) | 30.6 / 34.3 / 32.6 | 32.5 (1.8) | 41.4 / 41.1 / 42.4 | 41.6 (0.7) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at DINOSAR-map spots | 25.8 / 30.6 / 27.8 | 28.0 (2.4) | 32.2 / 33.0 / 33.2 | 32.8 (0.5) | 42.9 / 40.5 / 44.1 | 42.5 (1.8) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at random places | 26.6 / 29.8 / 28.2 | 28.2 (1.6) | 32.8 / 35.4 / 32.2 | 33.5 (1.7) | 43.9 / 42.4 / 43.5 | 43.3 (0.8) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at brightness-rule spots | 26.8 / 30.6 / 25.9 | 27.8 (2.5) | 32.3 / 35.7 / 30.4 | 32.8 (2.7) | 41.5 / 41.2 / 43.1 | 41.9 (1.0) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at SARMAE spots | 25.6 / 31.0 / 28.1 | 28.2 (2.7) | 33.0 / 32.9 / 31.7 | 32.5 (0.8) | 41.8 / 39.2 / 42.9 | 41.3 (1.9) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at DINOSAR-map spots | 27.6 / 29.6 / 26.3 | 27.8 (1.7) | 32.8 / 34.2 / 29.7 | 32.2 (2.3) | 39.7 / 40.6 / 44.1 | 41.5 (2.3) |

## Overall accuracy, test_clean

| method | 1pct (s1 / s2 / s3) | mean (sd) | 3pct (s1 / s2 / s3) | mean (sd) | 10pct (s1 / s2 / s3) | mean (sd) |
|---|---|---|---|---|---|---|
| SSL-none / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / ImageNet start | 43.6 / 44.1 / 42.2 | 43.3 (0.9) | 51.4 / 47.6 / 49.4 | 49.5 (1.9) | 58.2 / 58.8 / 60.7 | 59.2 (1.3) |
| SSL-FAIR-CSAR tiles / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 46.0 / 47.4 / 45.0 | 46.2 (1.2) | 53.3 / 51.6 / 53.0 | 52.6 (0.9) | 60.9 / 62.3 / 65.3 | 62.8 (2.3) |
| SSL-FAIR-CSAR tiles / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 47.4 / 47.1 / 44.5 | 46.3 (1.6) | 53.5 / 53.9 / 55.2 | 54.2 (0.9) | 60.6 / 61.3 / 64.4 | 62.1 (2.0) |
| SSL-FAIR-CSAR tiles / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 46.7 / 48.0 / 44.9 | 46.5 (1.5) | 55.6 / 53.3 / 54.5 | 54.5 (1.2) | 59.9 / 61.3 / 65.3 | 62.1 (2.8) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 49.7 / 48.9 / 45.3 | 47.9 (2.4) | 56.8 / 54.9 / 53.7 | 55.1 (1.6) | 61.3 / 63.2 / 64.1 | 62.9 (1.4) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 49.1 / 49.9 / 46.1 | 48.3 (2.0) | 57.5 / 53.2 / 55.7 | 55.5 (2.2) | 62.5 / 64.2 / 64.2 | 63.6 (1.0) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 47.8 / 48.3 / 44.7 | 46.9 (2.0) | 56.2 / 53.8 / 53.6 | 54.5 (1.4) | 58.9 / 63.0 / 64.6 | 62.2 (2.9) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | 51.9 / 50.2 / 45.9 | 49.4 (3.1) | 58.7 / 55.0 / 55.6 | 56.4 (2.0) | 63.1 / 64.0 / 66.2 | 64.5 (1.6) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / teacher-size random windows (control) | 47.7 / 49.5 / 43.2 | 46.8 (3.2) | 55.1 / 51.9 / 55.2 | 54.1 (1.9) | 60.3 / 63.9 / 63.9 | 62.7 (2.1) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | 51.3 / 50.9 / 45.6 | 49.3 (3.2) | 58.0 / 55.1 / 56.1 | 56.4 (1.5) | 64.7 / 64.8 / 65.1 | 64.9 (0.2) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / gradient-size random windows (control) | 47.1 / 49.4 / 44.0 | 46.8 (2.7) | 55.3 / 53.9 / 55.0 | 54.8 (0.7) | 61.1 / 62.8 / 64.5 | 62.8 (1.7) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / LeJEPA | 47.8 / 49.7 / 45.9 | 47.8 (1.9) | 57.1 / 55.3 / 56.7 | 56.4 (1.0) | 61.4 / 64.0 / 63.7 | 63.0 (1.4) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / SparK | 46.3 / 44.1 / 42.0 | 44.1 (2.2) | 54.9 / 50.1 / 51.6 | 52.2 (2.5) | 60.5 / 61.1 / 62.8 | 61.4 (1.2) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 39.4 / 43.0 / 39.7 | 40.7 (2.0) | 47.1 / 46.2 / 47.2 | 46.9 (0.5) | 56.1 / 56.8 / 59.3 | 57.4 (1.7) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 46.0 / 48.1 / 44.8 | 46.3 (1.7) | 53.6 / 52.2 / 54.8 | 53.5 (1.3) | 61.8 / 60.9 / 63.9 | 62.2 (1.6) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 41.3 / 46.1 / 41.9 | 43.1 (2.7) | 47.5 / 48.0 / 49.6 | 48.4 (1.1) | 59.5 / 59.9 / 63.7 | 61.0 (2.3) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / LeJEPA | 39.4 / 44.2 / 39.0 | 40.9 (2.9) | 48.2 / 47.1 / 49.3 | 48.2 (1.1) | 54.9 / 56.4 / 58.3 | 56.6 (1.7) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / SparK | 43.8 / 45.4 / 40.7 | 43.3 (2.4) | 51.1 / 48.6 / 52.5 | 50.7 (2.0) | 59.2 / 60.2 / 61.7 | 60.3 (1.2) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | 45.3 / 46.0 / 42.4 | 44.6 (1.9) | 54.8 / 52.3 / 53.3 | 53.5 (1.2) | 61.3 / 61.3 / 65.0 | 62.6 (2.1) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / teacher-size random windows (control) | 38.5 / 41.8 / 40.1 | 40.1 (1.6) | 45.2 / 45.1 / 47.1 | 45.8 (1.2) | 59.4 / 53.6 / 60.4 | 57.8 (3.7) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | 49.4 / 49.2 / 43.7 | 47.4 (3.2) | 56.5 / 55.6 / 53.7 | 55.3 (1.4) | 62.6 / 62.9 / 65.1 | 63.5 (1.4) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / gradient-size random windows (control) | 42.7 / 45.6 / 40.7 | 43.0 (2.5) | 48.8 / 47.1 / 49.4 | 48.5 (1.2) | 59.0 / 60.0 / 62.9 | 60.6 (2.0) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 48.8 / 50.1 / 44.7 | 47.9 (2.8) | 58.6 / 56.0 / 54.9 | 56.5 (1.9) | 63.9 / 64.8 / 63.8 | 64.2 (0.5) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / LeJEPA | 49.3 / 50.5 / 44.4 | 48.1 (3.2) | 58.1 / 53.3 / 56.5 | 56.0 (2.4) | 64.5 / 63.0 / 66.0 | 64.5 (1.5) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / SparK | 45.5 / 43.2 / 41.6 | 43.4 (1.9) | 52.5 / 50.8 / 51.3 | 51.5 (0.9) | 59.8 / 61.1 / 63.5 | 61.5 (1.9) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO, RegionSSL engine | 49.9 / 49.2 / 45.5 | 48.2 (2.3) | 59.1 / 55.6 / 55.7 | 56.8 (2.0) | 63.2 / 64.6 / 65.3 | 64.4 (1.1) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 46.9 / 48.5 / 45.3 | 46.9 (1.6) | 55.1 / 52.0 / 54.4 | 53.8 (1.6) | 62.8 / 64.3 / 63.0 | 63.4 (0.8) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 49.0 / 47.8 / 44.2 | 47.0 (2.5) | 56.5 / 51.9 / 53.9 | 54.1 (2.3) | 59.9 / 63.1 / 62.0 | 61.7 (1.6) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | 45.9 / 47.5 / 41.4 | 44.9 (3.1) | 56.2 / 52.3 / 53.5 | 54.0 (2.0) | 60.4 / 62.3 / 64.7 | 62.5 (2.2) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / teacher-size random windows (control) | 44.7 / 46.5 / 42.6 | 44.6 (2.0) | 53.4 / 47.8 / 53.1 | 51.4 (3.1) | 60.5 / 61.7 / 63.5 | 61.9 (1.5) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | 48.4 / 50.0 / 44.4 | 47.6 (2.9) | 57.1 / 54.1 / 54.1 | 55.1 (1.7) | 63.2 / 64.0 / 63.2 | 63.5 (0.4) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / gradient-size random windows (control) | 45.5 / 48.7 / 42.4 | 45.5 (3.2) | 54.9 / 50.3 / 52.5 | 52.5 (2.3) | 62.8 / 62.6 / 63.1 | 62.8 (0.3) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at random places | 44.3 / 45.5 / 43.7 | 44.5 (0.9) | 52.1 / 49.2 / 51.9 | 51.1 (1.6) | 60.0 / 60.4 / 62.5 | 60.9 (1.4) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at brightness-rule spots | 46.9 / 48.8 / 42.5 | 46.1 (3.2) | 56.1 / 50.5 / 53.9 | 53.5 (2.8) | 60.9 / 61.7 / 64.1 | 62.2 (1.7) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at SARMAE spots | 46.1 / 47.7 / 42.4 | 45.4 (2.7) | 51.0 / 49.3 / 54.0 | 51.4 (2.4) | 60.4 / 61.1 / 63.2 | 61.6 (1.4) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at DINOSAR-map spots | 47.4 / 48.2 / 44.4 | 46.7 (2.0) | 53.7 / 50.6 / 54.5 | 52.9 (2.1) | 61.4 / 62.4 / 64.7 | 62.9 (1.7) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at random places | 48.6 / 47.7 / 44.5 | 46.9 (2.2) | 54.1 / 52.2 / 51.9 | 52.7 (1.2) | 61.4 / 63.5 / 62.6 | 62.5 (1.0) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at brightness-rule spots | 48.7 / 49.5 / 43.8 | 47.3 (3.1) | 54.8 / 52.5 / 54.2 | 53.8 (1.2) | 61.6 / 62.5 / 63.9 | 62.7 (1.1) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at SARMAE spots | 47.7 / 50.0 / 44.9 | 47.5 (2.5) | 55.6 / 51.6 / 54.3 | 53.8 (2.0) | 61.0 / 61.6 / 64.1 | 62.2 (1.6) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at DINOSAR-map spots | 49.9 / 48.5 / 44.6 | 47.7 (2.7) | 56.2 / 52.7 / 52.8 | 53.9 (2.0) | 59.3 / 61.8 / 62.6 | 61.2 (1.7) |

## Mean per-class accuracy, full test

| method | 1pct (s1 / s2 / s3) | mean (sd) | 3pct (s1 / s2 / s3) | mean (sd) | 10pct (s1 / s2 / s3) | mean (sd) |
|---|---|---|---|---|---|---|
| SSL-none / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / ImageNet start | 22.0 / 27.7 / 24.7 | 24.8 (2.9) | 30.0 / 29.4 / 27.7 | 29.1 (1.2) | 40.7 / 39.0 / 38.6 | 39.4 (1.1) |
| SSL-FAIR-CSAR tiles / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 22.4 / 28.6 / 28.0 | 26.3 (3.4) | 29.6 / 30.8 / 31.5 | 30.6 (1.0) | 43.1 / 41.6 / 45.0 | 43.2 (1.7) |
| SSL-FAIR-CSAR tiles / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 25.9 / 29.6 / 28.1 | 27.9 (1.9) | 31.5 / 35.1 / 33.2 | 33.3 (1.8) | 42.4 / 39.7 / 44.7 | 42.3 (2.5) |
| SSL-FAIR-CSAR tiles / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 24.5 / 31.1 / 26.9 | 27.5 (3.3) | 32.8 / 35.4 / 32.6 | 33.6 (1.6) | 41.1 / 39.9 / 45.2 | 42.1 (2.8) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 27.7 / 29.6 / 24.9 | 27.4 (2.4) | 34.5 / 35.5 / 29.4 | 33.1 (3.2) | 44.2 / 43.2 / 43.4 | 43.6 (0.5) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 27.3 / 31.1 / 27.4 | 28.6 (2.2) | 34.8 / 34.4 / 32.7 | 33.9 (1.1) | 42.3 / 44.1 / 44.5 | 43.6 (1.1) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 26.7 / 32.4 / 26.8 | 28.6 (3.2) | 32.5 / 31.7 / 33.9 | 32.7 (1.1) | 39.2 / 41.2 / 44.3 | 41.6 (2.5) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | 26.5 / 30.6 / 27.8 | 28.3 (2.1) | 34.9 / 34.2 / 32.3 | 33.8 (1.3) | 42.3 / 42.0 / 46.2 | 43.5 (2.3) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / teacher-size random windows (control) | 22.9 / 27.1 / 25.3 | 25.1 (2.1) | 30.2 / 31.7 / 32.2 | 31.4 (1.1) | 38.9 / 40.1 / 42.8 | 40.6 (2.0) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | 28.4 / 31.1 / 27.8 | 29.1 (1.7) | 35.4 / 33.1 / 33.6 | 34.0 (1.2) | 45.4 / 42.5 / 46.2 | 44.7 (2.0) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / gradient-size random windows (control) | 23.0 / 29.3 / 27.1 | 26.5 (3.2) | 30.0 / 30.3 / 33.6 | 31.3 (2.0) | 42.1 / 38.4 / 42.9 | 41.1 (2.4) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / LeJEPA | 21.9 / 28.9 / 24.9 | 25.2 (3.5) | 33.3 / 33.8 / 31.5 | 32.8 (1.2) | 40.9 / 44.1 / 41.3 | 42.1 (1.7) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / SparK | 19.7 / 24.7 / 26.6 | 23.7 (3.5) | 28.2 / 28.4 / 29.1 | 28.6 (0.4) | 38.0 / 38.3 / 40.5 | 38.9 (1.4) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 22.2 / 23.9 / 22.0 | 22.7 (1.1) | 28.9 / 27.0 / 27.0 | 27.7 (1.1) | 36.3 / 36.6 / 37.4 | 36.7 (0.6) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 25.2 / 28.1 / 26.4 | 26.6 (1.4) | 30.6 / 32.4 / 32.1 | 31.7 (1.0) | 42.3 / 38.3 / 42.5 | 41.0 (2.3) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 23.3 / 27.4 / 27.8 | 26.2 (2.5) | 27.1 / 30.1 / 30.9 | 29.4 (2.0) | 42.2 / 37.9 / 41.3 | 40.5 (2.3) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / LeJEPA | 18.7 / 24.1 / 22.1 | 21.6 (2.8) | 26.8 / 26.4 / 24.1 | 25.8 (1.5) | 36.3 / 34.7 / 35.0 | 35.3 (0.8) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / SparK | 22.2 / 25.4 / 24.7 | 24.1 (1.7) | 29.1 / 27.3 / 30.9 | 29.1 (1.8) | 39.7 / 37.1 / 39.4 | 38.7 (1.4) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | 25.5 / 29.2 / 26.9 | 27.2 (1.9) | 32.6 / 33.4 / 32.4 | 32.8 (0.6) | 42.2 / 39.0 / 42.8 | 41.3 (2.1) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / teacher-size random windows (control) | 21.0 / 26.8 / 26.0 | 24.6 (3.1) | 28.5 / 25.8 / 29.5 | 27.9 (1.9) | 40.8 / 35.3 / 40.1 | 38.7 (3.0) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | 26.3 / 29.3 / 29.3 | 28.3 (1.7) | 32.4 / 33.2 / 34.7 | 33.5 (1.2) | 44.1 / 41.0 / 43.7 | 42.9 (1.7) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / gradient-size random windows (control) | 21.6 / 27.1 / 25.9 | 24.9 (2.9) | 29.4 / 29.7 / 29.6 | 29.6 (0.2) | 41.5 / 38.6 / 40.8 | 40.3 (1.5) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 27.0 / 29.3 / 27.6 | 28.0 (1.2) | 35.4 / 34.7 / 30.4 | 33.5 (2.7) | 43.7 / 43.0 / 41.5 | 42.7 (1.2) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / LeJEPA | 21.4 / 26.8 / 24.4 | 24.2 (2.7) | 31.2 / 30.4 / 31.3 | 30.9 (0.5) | 40.5 / 40.6 / 42.1 | 41.0 (0.9) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / SparK | 22.0 / 25.6 / 25.4 | 24.3 (2.0) | 28.3 / 31.7 / 29.3 | 29.8 (1.7) | 40.2 / 38.8 / 41.5 | 40.2 (1.4) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO, RegionSSL engine | 27.3 / 27.7 / 28.7 | 27.9 (0.7) | 34.4 / 35.7 / 32.8 | 34.3 (1.4) | 42.9 / 41.4 / 45.0 | 43.1 (1.8) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 24.5 / 26.9 / 25.9 | 25.8 (1.2) | 32.7 / 31.7 / 31.7 | 32.0 (0.6) | 44.8 / 42.1 / 43.7 | 43.5 (1.4) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 26.2 / 28.0 / 25.4 | 26.5 (1.3) | 32.4 / 31.9 / 32.2 | 32.2 (0.2) | 40.3 / 40.6 / 42.4 | 41.1 (1.1) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | 23.8 / 28.1 / 24.8 | 25.6 (2.3) | 31.9 / 32.6 / 29.7 | 31.4 (1.5) | 39.8 / 40.7 / 43.3 | 41.3 (1.8) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / teacher-size random windows (control) | 20.2 / 26.6 / 24.9 | 23.9 (3.3) | 29.8 / 27.5 / 30.8 | 29.3 (1.7) | 38.9 / 39.8 / 41.1 | 39.9 (1.1) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | 25.7 / 29.9 / 26.8 | 27.5 (2.2) | 34.3 / 33.5 / 31.1 | 33.0 (1.7) | 43.0 / 41.9 / 43.3 | 42.7 (0.7) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / gradient-size random windows (control) | 22.4 / 25.4 / 24.8 | 24.2 (1.6) | 31.0 / 30.5 / 29.4 | 30.3 (0.8) | 42.3 / 39.3 / 41.5 | 41.0 (1.6) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at random places | 24.5 / 30.1 / 26.7 | 27.1 (2.8) | 33.1 / 31.7 / 32.6 | 32.5 (0.7) | 42.0 / 39.6 / 45.6 | 42.4 (3.0) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at brightness-rule spots | 25.4 / 29.8 / 25.6 | 26.9 (2.5) | 33.0 / 32.0 / 32.4 | 32.5 (0.5) | 42.9 / 41.4 / 42.7 | 42.4 (0.8) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at SARMAE spots | 26.2 / 30.5 / 26.0 | 27.5 (2.5) | 30.8 / 34.2 / 32.7 | 32.5 (1.7) | 41.6 / 40.9 / 42.4 | 41.6 (0.7) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at DINOSAR-map spots | 25.6 / 30.5 / 28.1 | 28.1 (2.5) | 32.0 / 32.9 / 33.2 | 32.7 (0.6) | 42.8 / 40.9 / 43.8 | 42.5 (1.5) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at random places | 26.7 / 29.9 / 28.0 | 28.2 (1.6) | 32.8 / 35.6 / 32.2 | 33.6 (1.8) | 44.1 / 42.2 / 43.7 | 43.3 (1.0) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at brightness-rule spots | 26.6 / 30.5 / 25.7 | 27.6 (2.6) | 32.3 / 35.9 / 30.5 | 32.9 (2.7) | 41.3 / 40.9 / 42.7 | 41.6 (1.0) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at SARMAE spots | 25.8 / 31.4 / 28.2 | 28.5 (2.8) | 32.9 / 33.2 / 31.5 | 32.5 (1.0) | 42.0 / 39.4 / 42.9 | 41.4 (1.8) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at DINOSAR-map spots | 27.8 / 29.5 / 26.2 | 27.8 (1.7) | 32.6 / 34.1 / 29.8 | 32.2 (2.2) | 39.9 / 40.9 / 43.4 | 41.4 (1.8) |

## Overall accuracy, full test

| method | 1pct (s1 / s2 / s3) | mean (sd) | 3pct (s1 / s2 / s3) | mean (sd) | 10pct (s1 / s2 / s3) | mean (sd) |
|---|---|---|---|---|---|---|
| SSL-none / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / ImageNet start | 42.5 / 43.0 / 40.8 | 42.1 (1.2) | 50.3 / 46.8 / 48.1 | 48.4 (1.8) | 57.1 / 57.9 / 59.4 | 58.1 (1.1) |
| SSL-FAIR-CSAR tiles / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 45.0 / 46.3 / 43.6 | 45.0 (1.4) | 52.2 / 50.7 / 51.7 | 51.5 (0.8) | 59.6 / 61.0 / 64.2 | 61.6 (2.4) |
| SSL-FAIR-CSAR tiles / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 46.4 / 45.9 / 42.9 | 45.1 (1.9) | 52.3 / 52.8 / 53.6 | 52.9 (0.6) | 59.3 / 60.3 / 63.1 | 60.9 (1.9) |
| SSL-FAIR-CSAR tiles / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 45.7 / 46.9 / 43.4 | 45.3 (1.8) | 54.3 / 52.3 / 53.1 | 53.2 (1.0) | 58.7 / 60.0 / 63.8 | 60.9 (2.6) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 48.6 / 47.6 / 43.8 | 46.7 (2.5) | 55.5 / 54.0 / 52.3 | 53.9 (1.6) | 60.1 / 62.1 / 62.9 | 61.7 (1.5) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 48.1 / 48.6 / 44.3 | 47.0 (2.3) | 56.2 / 52.2 / 54.2 | 54.2 (2.0) | 61.3 / 63.0 / 62.9 | 62.4 (1.0) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 46.7 / 47.1 / 43.0 | 45.6 (2.3) | 54.9 / 52.9 / 52.3 | 53.4 (1.4) | 57.9 / 61.7 / 63.2 | 60.9 (2.7) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | 50.7 / 48.7 / 44.3 | 47.9 (3.3) | 57.4 / 53.9 / 54.2 | 55.2 (2.0) | 61.5 / 62.8 / 64.9 | 63.1 (1.7) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / teacher-size random windows (control) | 46.6 / 48.3 / 41.7 | 45.5 (3.4) | 54.0 / 50.7 / 53.8 | 52.8 (1.8) | 59.1 / 62.7 / 62.6 | 61.5 (2.1) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | 50.1 / 49.6 / 44.3 | 48.0 (3.2) | 56.9 / 54.0 / 54.8 | 55.2 (1.5) | 63.4 / 63.9 / 64.0 | 63.7 (0.3) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / gradient-size random windows (control) | 45.9 / 48.2 / 42.4 | 45.5 (2.9) | 54.1 / 52.7 / 53.6 | 53.5 (0.7) | 59.8 / 61.4 / 63.1 | 61.4 (1.6) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / LeJEPA | 46.7 / 48.3 / 44.0 | 46.3 (2.1) | 56.1 / 54.1 / 55.2 | 55.1 (1.0) | 60.4 / 63.0 / 62.5 | 62.0 (1.4) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / SparK | 45.2 / 42.8 / 40.5 | 42.8 (2.3) | 53.7 / 49.0 / 50.3 | 51.0 (2.5) | 59.1 / 59.7 / 61.3 | 60.0 (1.1) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 38.6 / 42.1 / 38.3 | 39.7 (2.1) | 46.3 / 45.3 / 46.1 | 45.9 (0.5) | 55.0 / 55.7 / 58.0 | 56.2 (1.6) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 44.9 / 47.0 / 43.4 | 45.1 (1.8) | 52.3 / 51.0 / 53.1 | 52.1 (1.0) | 60.6 / 59.8 / 62.6 | 61.0 (1.5) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 40.5 / 45.3 / 41.0 | 42.3 (2.6) | 46.7 / 47.4 / 48.5 | 47.5 (0.9) | 58.2 / 58.8 / 62.3 | 59.8 (2.2) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / LeJEPA | 38.7 / 43.3 / 37.7 | 39.9 (3.0) | 47.3 / 46.3 / 48.0 | 47.2 (0.9) | 54.0 / 55.5 / 56.8 | 55.4 (1.4) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / SparK | 42.7 / 44.3 / 39.4 | 42.2 (2.5) | 50.2 / 47.4 / 51.3 | 49.6 (2.0) | 57.9 / 59.2 / 60.3 | 59.2 (1.2) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | 44.4 / 45.0 / 41.3 | 43.5 (2.0) | 53.6 / 51.5 / 51.8 | 52.3 (1.2) | 60.0 / 60.2 / 63.4 | 61.2 (1.9) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / teacher-size random windows (control) | 37.9 / 41.0 / 39.0 | 39.3 (1.6) | 44.3 / 44.4 / 45.9 | 44.9 (0.9) | 58.1 / 52.6 / 59.0 | 56.6 (3.5) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | 48.2 / 47.9 / 42.3 | 46.1 (3.3) | 55.0 / 54.3 / 52.4 | 53.9 (1.3) | 61.2 / 61.8 / 63.7 | 62.2 (1.3) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / gradient-size random windows (control) | 41.7 / 44.6 / 39.5 | 41.9 (2.6) | 47.8 / 46.5 / 48.2 | 47.5 (0.9) | 57.8 / 58.8 / 61.6 | 59.4 (2.0) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 47.6 / 48.8 / 43.3 | 46.5 (2.9) | 57.2 / 54.9 / 53.3 | 55.1 (2.0) | 62.4 / 63.5 / 62.5 | 62.8 (0.6) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / LeJEPA | 47.9 / 49.1 / 42.6 | 46.5 (3.5) | 56.7 / 52.2 / 54.8 | 54.6 (2.3) | 63.0 / 61.9 / 64.5 | 63.1 (1.3) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / SparK | 44.3 / 42.1 / 39.7 | 42.0 (2.3) | 51.4 / 50.1 / 49.7 | 50.4 (0.9) | 58.6 / 60.0 / 62.1 | 60.2 (1.7) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO, RegionSSL engine | 48.6 / 48.0 / 44.1 | 46.9 (2.5) | 57.5 / 54.8 / 54.6 | 55.6 (1.6) | 61.9 / 63.3 / 63.9 | 63.0 (1.0) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 45.8 / 47.2 / 43.9 | 45.6 (1.6) | 53.9 / 50.9 / 53.1 | 52.6 (1.6) | 61.4 / 63.2 / 61.7 | 62.1 (0.9) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 47.6 / 46.6 / 42.9 | 45.7 (2.5) | 55.2 / 50.9 / 52.4 | 52.9 (2.2) | 58.9 / 61.8 / 61.1 | 60.6 (1.5) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | 44.7 / 46.4 / 40.0 | 43.7 (3.3) | 55.0 / 51.2 / 52.1 | 52.8 (2.0) | 59.1 / 60.9 / 63.4 | 61.1 (2.1) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / teacher-size random windows (control) | 43.7 / 45.5 / 41.1 | 43.4 (2.2) | 52.1 / 47.1 / 51.6 | 50.2 (2.8) | 59.3 / 60.4 / 62.1 | 60.6 (1.4) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | 47.0 / 48.8 / 42.9 | 46.2 (3.0) | 55.8 / 53.0 / 53.0 | 54.0 (1.6) | 62.0 / 62.8 / 61.6 | 62.1 (0.6) |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / gradient-size random windows (control) | 44.4 / 47.5 / 41.0 | 44.3 (3.3) | 53.7 / 49.3 / 51.2 | 51.4 (2.2) | 61.5 / 61.2 / 61.9 | 61.5 (0.3) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at random places | 43.4 / 44.6 / 42.4 | 43.4 (1.1) | 51.0 / 48.3 / 50.5 | 49.9 (1.5) | 58.9 / 59.3 / 61.3 | 59.8 (1.3) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at brightness-rule spots | 45.9 / 47.5 / 41.2 | 44.8 (3.3) | 54.8 / 49.9 / 52.6 | 52.4 (2.4) | 59.8 / 60.6 / 62.7 | 61.0 (1.5) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at SARMAE spots | 45.3 / 46.6 / 41.2 | 44.4 (2.8) | 49.9 / 48.5 / 52.8 | 50.4 (2.2) | 59.2 / 60.0 / 61.8 | 60.3 (1.3) |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at DINOSAR-map spots | 46.3 / 47.0 / 43.2 | 45.5 (2.0) | 52.5 / 49.7 / 53.1 | 51.8 (1.8) | 60.2 / 61.3 / 63.3 | 61.6 (1.5) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at random places | 47.4 / 46.5 / 42.9 | 45.6 (2.4) | 52.9 / 51.4 / 50.8 | 51.7 (1.1) | 60.2 / 62.0 / 61.5 | 61.2 (1.0) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at brightness-rule spots | 47.6 / 48.1 / 42.2 | 46.0 (3.3) | 53.6 / 51.7 / 52.9 | 52.8 (1.0) | 60.3 / 61.1 / 62.6 | 61.4 (1.1) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at SARMAE spots | 46.5 / 48.8 / 43.4 | 46.2 (2.7) | 54.4 / 50.7 / 52.7 | 52.6 (1.8) | 59.9 / 60.5 / 62.7 | 61.0 (1.5) |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at DINOSAR-map spots | 48.6 / 47.3 / 43.0 | 46.3 (3.0) | 54.8 / 51.8 / 51.4 | 52.7 (1.8) | 58.0 / 60.8 / 61.1 | 60.0 (1.7) |

## Paired differences, mean per-class accuracy on test_clean (points): method minus its reference, same split and budget

References: no SSL for the DINO rows; the arm's DINO row for the object-only rows and their controls.

| method | reference | 1pct (s1 / s2 / s3) | mean | 3pct (s1 / s2 / s3) | mean | 10pct (s1 / s2 / s3) | mean |
|---|---|---|---|---|---|---|---|
| SSL-FAIR-CSAR tiles / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | SSL-none / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / ImageNet start | +0.4 / +0.6 / +3.1 | +1.3 | -0.8 / +1.1 / +3.8 | +1.4 | +2.4 / +2.8 / +5.9 | +3.7 |
| SSL-FAIR-CSAR tiles / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | SSL-FAIR-CSAR tiles / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | +3.6 / +1.0 / +0.4 | +1.7 | +2.0 / +4.7 / +2.1 | +2.9 | -0.5 / -2.3 / +0.1 | -0.9 |
| SSL-FAIR-CSAR tiles / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | SSL-FAIR-CSAR tiles / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | +2.1 / +2.4 / -0.8 | +1.2 | +3.4 / +4.9 / +1.6 | +3.3 | -1.9 / -2.1 / +0.7 | -1.1 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | SSL-none / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / ImageNet start | +5.7 / +1.5 / -0.1 | +2.4 | +3.8 / +5.6 / +1.9 | +3.8 | +3.6 / +4.1 / +4.4 | +4.0 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | -0.5 / +1.5 / +3.0 | +1.3 | +0.8 / -0.6 / +3.2 | +1.1 | -2.0 / +0.9 / +1.3 | +0.1 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | -0.9 / +3.2 / +2.3 | +1.5 | -1.5 / -3.3 / +4.7 | -0.0 | -5.2 / -2.3 / +1.1 | -2.1 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | -0.7 / +0.0 / +0.3 | -0.1 | -0.2 / -0.1 / -0.5 | -0.2 | +0.4 / -2.4 / +2.0 | -0.0 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / teacher-size random windows (control) | SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | -3.7 / -4.0 / -2.7 | -3.5 | -4.9 / -2.3 / +0.0 | -2.4 | -3.5 / -1.7 / -3.5 | -2.9 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | +0.8 / +0.1 / +0.0 | +0.3 | +0.3 / -1.5 / +1.1 | -0.0 | +3.3 / -1.9 / +1.7 | +1.0 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / gradient-size random windows (control) | SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | -5.1 / -2.1 / -0.6 | -2.6 | -5.2 / -2.8 / -0.4 | -2.8 | -3.3 / -3.7 / -3.0 | -3.3 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | SSL-none / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / ImageNet start | +0.1 / -4.1 / -2.6 | -2.2 | -1.6 / -2.4 / -0.4 | -1.5 | -4.3 / -2.8 / -1.2 | -2.8 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | +3.2 / +4.2 / +4.1 | +3.9 | +1.7 / +5.5 / +5.4 | +4.2 | +5.7 / +1.5 / +5.1 | +4.1 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | +1.0 / +3.5 / +4.9 | +3.1 | -1.9 / +2.9 / +3.5 | +1.5 | +6.2 / +1.4 / +4.1 | +3.9 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / LeJEPA | SSL-none / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / ImageNet start | -0.2 / +0.9 / +0.4 | +0.4 | +2.8 / +4.2 / +3.9 | +3.6 | -0.2 / +4.7 / +2.4 | +2.3 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / SparK | SSL-none / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / ImageNet start | -2.3 / -2.8 / +2.0 | -1.0 | -2.0 / -1.1 / +1.7 | -0.5 | -2.5 / -0.8 / +2.1 | -0.4 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / LeJEPA | SSL-none / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / ImageNet start | -3.6 / -3.9 / -2.9 | -3.5 | -3.6 / -3.0 / -3.4 | -3.3 | -4.6 / -4.5 / -3.3 | -4.1 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / SparK | SSL-none / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / ImageNet start | +0.4 / -2.5 / -0.2 | -0.8 | -1.5 / -2.0 / +3.2 | -0.1 | -1.2 / -2.3 / +1.1 | -0.8 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | +0.3 / +0.8 / +0.4 | +0.5 | +2.0 / +0.5 / +0.2 | +0.9 | +0.2 / +0.9 / +0.8 | +0.6 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / teacher-size random windows (control) | SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | -4.8 / -2.1 / -1.1 | -2.7 | -4.1 / -7.4 / -3.0 | -4.9 | -0.9 / -3.5 / -3.0 | -2.4 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | +0.8 / +1.3 / +2.9 | +1.7 | +1.9 / +0.8 / +2.3 | +1.7 | +2.2 / +2.7 / +1.5 | +2.2 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / gradient-size random windows (control) | SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | -4.4 / -2.2 / -3.4 | -3.4 | -3.0 / -4.0 / -5.4 | -4.1 | -2.4 / -1.8 / -3.5 | -2.6 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | SSL-none / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / ImageNet start | +5.2 / +1.3 / +2.7 | +3.1 | +4.7 / +5.3 / +3.1 | +4.4 | +3.3 / +3.9 / +3.0 | +3.4 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / LeJEPA | SSL-none / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / ImageNet start | -0.4 / -1.0 / -0.1 | -0.5 | +0.9 / +0.9 / +4.0 | +1.9 | +0.1 / +1.5 / +3.2 | +1.6 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / SparK | SSL-none / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / ImageNet start | -0.2 / -2.3 / +1.3 | -0.4 | -2.0 / +2.0 / +2.1 | +0.7 | -0.4 / -0.4 / +3.0 | +0.7 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO, RegionSSL engine | SSL-none / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / ImageNet start | +5.6 / -0.2 / +3.4 | +2.9 | +4.1 / +6.1 / +5.2 | +5.1 | +2.1 / +2.3 / +6.6 | +3.7 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO, RegionSSL engine | -3.0 / -1.0 / -2.4 | -2.1 | -2.2 / -3.7 / -0.9 | -2.3 | +2.1 / +0.3 / -1.7 | +0.2 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO, RegionSSL engine | -1.2 / +0.6 / -3.1 | -1.3 | -2.4 / -3.4 / -0.6 | -2.1 | -2.5 / -1.0 / -3.0 | -2.2 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | -0.7 / +1.3 / -0.9 | -0.1 | -0.4 / +1.0 / -1.8 | -0.4 | -5.4 / -0.7 / -0.3 | -2.1 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / teacher-size random windows (control) | SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | -3.7 / -1.5 / +0.3 | -1.6 | -2.0 / -5.4 / +0.7 | -2.2 | -0.6 / -1.2 / -2.4 | -1.4 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | +1.3 / +3.1 / +0.9 | +1.8 | +2.0 / +1.8 / -0.5 | +1.1 | -2.1 / -0.1 / +0.2 | -0.7 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / gradient-size random windows (control) | SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | -3.4 / -4.6 / -1.9 | -3.3 | -3.3 / -3.0 / -1.9 | -2.7 | -0.3 / -2.1 / -2.5 | -1.6 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at random places | SSL-none / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / ImageNet start | +2.7 / +1.6 / +1.7 | +2.0 | +2.8 / +2.4 / +5.2 | +3.5 | +1.1 / +0.3 / +6.9 | +2.8 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at brightness-rule spots | SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at random places | +0.9 / +0.5 / -0.9 | +0.2 | +0.1 / +0.2 / -0.2 | +0.0 | +1.0 / +1.7 / -2.5 | +0.0 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at SARMAE spots | SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at random places | +1.6 / +0.8 / -0.8 | +0.6 | -2.7 / +2.4 / -0.1 | -0.1 | -0.3 / +1.5 / -3.3 | -0.7 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at DINOSAR-map spots | SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at random places | +1.2 / +1.0 / +1.2 | +1.1 | -1.0 / +1.1 / +0.5 | +0.2 | +1.2 / +0.9 / -1.6 | +0.2 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at random places | SSL-none / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / ImageNet start | +4.7 / +1.8 / +3.4 | +3.3 | +2.3 / +5.9 / +4.7 | +4.3 | +3.3 / +3.1 / +4.6 | +3.7 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at brightness-rule spots | SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at random places | +0.2 / +0.9 / -2.3 | -0.4 | -0.5 / +0.3 / -1.8 | -0.6 | -2.4 / -1.3 / -0.4 | -1.3 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at SARMAE spots | SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at random places | -1.0 / +1.2 / -0.1 | +0.0 | +0.3 / -2.4 / -0.6 | -0.9 | -2.1 / -3.2 / -0.5 | -2.0 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at DINOSAR-map spots | SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at random places | +1.0 / -0.2 / -1.9 | -0.4 | +0.0 / -1.2 / -2.5 | -1.2 | -4.2 / -1.8 / +0.6 | -1.8 |

## Accuracy per major category, test_clean, 1 % labels (mean over splits)

| method | Aircraft | Ship | Bridge | Tank | Tower_Crane |
|---|---|---|---|---|---|
| SSL-none / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / ImageNet start | 22.2 | 29.7 | 26.6 | 82.3 | 14.2 |
| SSL-FAIR-CSAR tiles / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 22.6 | 32.6 | 31.1 | 87.0 | 12.0 |
| SSL-FAIR-CSAR tiles / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 24.0 | 32.8 | 28.5 | 85.9 | 18.9 |
| SSL-FAIR-CSAR tiles / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 24.4 | 33.6 | 27.6 | 85.9 | 15.2 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 23.6 | 35.1 | 31.4 | 87.2 | 23.2 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 25.7 | 35.3 | 29.2 | 87.8 | 21.0 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 25.0 | 34.1 | 26.7 | 86.2 | 15.9 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | 25.9 | 37.5 | 26.4 | 88.5 | 19.9 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / teacher-size random windows (control) | 23.4 | 32.9 | 23.8 | 89.4 | 13.9 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | 25.1 | 36.1 | 26.1 | 90.3 | 22.8 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / gradient-size random windows (control) | 22.4 | 33.4 | 25.0 | 88.9 | 15.0 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / LeJEPA | 24.4 | 32.6 | 29.5 | 92.4 | 7.1 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / SparK | 21.1 | 31.4 | 27.8 | 83.3 | 12.2 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 22.5 | 28.0 | 26.1 | 76.8 | 8.8 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 23.9 | 33.6 | 24.8 | 85.8 | 17.0 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 23.0 | 30.6 | 27.5 | 80.2 | 10.7 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / LeJEPA | 20.5 | 27.5 | 24.8 | 80.5 | 0.6 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / SparK | 22.0 | 29.3 | 24.7 | 83.1 | 15.9 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | 25.7 | 31.9 | 26.0 | 81.0 | 17.8 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / teacher-size random windows (control) | 21.4 | 28.2 | 22.3 | 75.6 | 10.9 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | 23.9 | 34.8 | 25.4 | 87.2 | 20.0 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / gradient-size random windows (control) | 22.4 | 30.6 | 26.0 | 81.0 | 6.9 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 26.4 | 34.5 | 23.9 | 87.0 | 26.2 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / LeJEPA | 24.2 | 34.4 | 15.3 | 92.3 | 14.4 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / SparK | 22.2 | 27.7 | 26.3 | 85.8 | 13.9 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO, RegionSSL engine | 26.2 | 34.2 | 23.2 | 89.3 | 23.0 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 22.5 | 33.5 | 25.1 | 88.0 | 22.3 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 23.8 | 33.1 | 27.2 | 88.0 | 20.8 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | 23.5 | 31.3 | 22.3 | 86.0 | 10.5 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / teacher-size random windows (control) | 21.2 | 32.3 | 25.1 | 84.7 | 9.2 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | 25.1 | 33.5 | 20.7 | 90.3 | 15.9 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / gradient-size random windows (control) | 21.6 | 31.5 | 26.6 | 87.2 | 16.7 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at random places | 22.9 | 31.6 | 27.2 | 82.8 | 16.1 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at brightness-rule spots | 22.8 | 32.5 | 31.4 | 85.9 | 17.4 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at SARMAE spots | 24.3 | 32.1 | 30.8 | 83.8 | 16.1 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at DINOSAR-map spots | 23.9 | 32.2 | 29.5 | 87.3 | 23.4 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at random places | 25.7 | 32.5 | 31.1 | 87.1 | 18.0 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at brightness-rule spots | 24.1 | 33.6 | 34.5 | 87.1 | 20.0 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at SARMAE spots | 25.1 | 33.5 | 30.2 | 88.3 | 17.2 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at DINOSAR-map spots | 24.1 | 34.5 | 32.6 | 87.3 | 19.3 |

## Per-class accuracy, test_clean, 1 % labels (mean over splits)

| method | Airbus_A220 | Airbus_A320 | Airbus_A330 | Airfreighter | Boeing737 | Boeing747 | Boeing767 | Boeing777 | Fokker-50 | Gulfstream | Helicopter | Other_Aircraft | Bulk_Carrier | Container_Ship | General_Cargo_Ship | Motion_Defocusing_Ship | Oil_Tanker | Other_Ship | Warship | Bridge | Tank | Tower_Crane |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SSL-none / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / ImageNet start | 33 | 9 | 28 | 6 | 12 | 31 | 36 | 8 | 26 | 8 | 32 | 16 | 21 | 25 | 35 | 52 | 8 | 23 | 17 | 27 | 82 | 14 |
| SSL-FAIR-CSAR tiles / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 37 | 9 | 36 | 6 | 22 | 33 | 40 | 10 | 33 | 2 | 13 | 14 | 29 | 20 | 38 | 50 | 8 | 29 | 19 | 31 | 87 | 12 |
| SSL-FAIR-CSAR tiles / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 32 | 15 | 45 | 17 | 30 | 40 | 42 | 6 | 28 | 2 | 12 | 18 | 29 | 15 | 40 | 49 | 9 | 27 | 23 | 28 | 86 | 19 |
| SSL-FAIR-CSAR tiles / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 32 | 14 | 43 | 6 | 30 | 31 | 39 | 11 | 28 | 6 | 19 | 19 | 30 | 21 | 39 | 49 | 9 | 30 | 21 | 28 | 86 | 15 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 31 | 10 | 36 | 6 | 26 | 33 | 37 | 14 | 31 | 8 | 18 | 21 | 24 | 16 | 41 | 45 | 7 | 35 | 20 | 31 | 87 | 23 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 35 | 18 | 44 | 3 | 29 | 25 | 44 | 10 | 44 | 5 | 10 | 22 | 22 | 20 | 41 | 50 | 12 | 33 | 23 | 29 | 88 | 21 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 31 | 14 | 45 | 11 | 26 | 31 | 45 | 9 | 46 | 3 | 18 | 23 | 26 | 23 | 39 | 49 | 10 | 31 | 24 | 27 | 86 | 16 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | 37 | 21 | 38 | 8 | 27 | 33 | 40 | 9 | 39 | 3 | 17 | 21 | 17 | 20 | 46 | 52 | 12 | 34 | 16 | 26 | 89 | 20 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / teacher-size random windows (control) | 42 | 4 | 38 | 11 | 16 | 27 | 33 | 5 | 13 | 3 | 17 | 20 | 23 | 22 | 42 | 50 | 7 | 24 | 24 | 24 | 89 | 14 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | 33 | 13 | 45 | 11 | 33 | 46 | 28 | 9 | 41 | 8 | 16 | 20 | 18 | 17 | 47 | 46 | 11 | 30 | 25 | 26 | 90 | 23 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / gradient-size random windows (control) | 34 | 5 | 34 | 3 | 20 | 35 | 37 | 6 | 46 | 5 | 17 | 17 | 14 | 25 | 42 | 51 | 11 | 26 | 21 | 25 | 89 | 15 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / LeJEPA | 41 | 7 | 36 | 0 | 28 | 29 | 43 | 8 | 24 | 4 | 21 | 12 | 18 | 15 | 42 | 45 | 4 | 27 | 23 | 30 | 92 | 7 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / SparK | 35 | 7 | 26 | 8 | 22 | 29 | 28 | 4 | 30 | 6 | 16 | 16 | 20 | 12 | 38 | 48 | 12 | 28 | 18 | 28 | 83 | 12 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 40 | 7 | 23 | 3 | 21 | 23 | 35 | 14 | 26 | 3 | 15 | 18 | 22 | 20 | 34 | 37 | 11 | 25 | 15 | 26 | 77 | 9 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 33 | 14 | 36 | 8 | 24 | 25 | 42 | 9 | 31 | 9 | 18 | 18 | 25 | 21 | 38 | 43 | 9 | 33 | 20 | 25 | 86 | 17 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 36 | 8 | 37 | 6 | 25 | 25 | 38 | 8 | 39 | 6 | 14 | 16 | 33 | 26 | 36 | 49 | 11 | 25 | 16 | 27 | 80 | 11 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / LeJEPA | 36 | 3 | 27 | 0 | 15 | 25 | 40 | 6 | 20 | 8 | 16 | 12 | 20 | 19 | 40 | 35 | 6 | 17 | 19 | 25 | 81 | 1 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / SparK | 37 | 8 | 27 | 3 | 22 | 21 | 37 | 5 | 37 | 5 | 14 | 16 | 26 | 19 | 36 | 48 | 9 | 23 | 15 | 25 | 83 | 16 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | 37 | 16 | 35 | 8 | 26 | 23 | 44 | 10 | 37 | 7 | 17 | 22 | 33 | 15 | 38 | 46 | 10 | 28 | 21 | 26 | 81 | 18 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / teacher-size random windows (control) | 30 | 3 | 30 | 3 | 23 | 33 | 45 | 12 | 26 | 5 | 23 | 14 | 26 | 25 | 29 | 45 | 7 | 26 | 22 | 22 | 76 | 11 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | 28 | 18 | 43 | 14 | 21 | 31 | 44 | 9 | 37 | 7 | 18 | 22 | 22 | 24 | 42 | 47 | 8 | 30 | 24 | 25 | 87 | 20 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / gradient-size random windows (control) | 31 | 7 | 28 | 0 | 17 | 27 | 48 | 11 | 30 | 15 | 18 | 18 | 28 | 23 | 41 | 49 | 8 | 20 | 15 | 26 | 81 | 7 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO | 39 | 22 | 47 | 8 | 25 | 25 | 42 | 11 | 26 | 3 | 20 | 18 | 32 | 21 | 44 | 52 | 4 | 27 | 15 | 24 | 87 | 26 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / LeJEPA | 45 | 9 | 35 | 8 | 23 | 23 | 32 | 3 | 33 | 1 | 12 | 17 | 16 | 13 | 46 | 47 | 5 | 28 | 16 | 15 | 92 | 14 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / SparK | 35 | 11 | 24 | 14 | 19 | 25 | 40 | 8 | 35 | 3 | 12 | 20 | 20 | 15 | 32 | 50 | 11 | 23 | 15 | 26 | 86 | 14 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / DINO, RegionSSL engine | 42 | 16 | 46 | 8 | 24 | 23 | 49 | 9 | 30 | 7 | 14 | 15 | 22 | 23 | 43 | 52 | 10 | 27 | 19 | 23 | 89 | 23 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only | 34 | 14 | 33 | 14 | 23 | 25 | 33 | 6 | 20 | 4 | 15 | 20 | 21 | 19 | 42 | 45 | 8 | 28 | 24 | 25 | 88 | 22 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / random windows (control) | 36 | 14 | 39 | 3 | 19 | 23 | 45 | 6 | 41 | 5 | 15 | 17 | 21 | 19 | 42 | 48 | 10 | 27 | 18 | 27 | 88 | 21 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, teacher (SARMAE) regions | 33 | 12 | 36 | 8 | 22 | 23 | 42 | 6 | 39 | 6 | 16 | 21 | 17 | 18 | 40 | 47 | 9 | 24 | 24 | 22 | 86 | 10 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / teacher-size random windows (control) | 33 | 6 | 30 | 17 | 20 | 25 | 31 | 8 | 17 | 6 | 10 | 23 | 22 | 21 | 42 | 47 | 6 | 25 | 21 | 25 | 85 | 9 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / RegionDINO object-only, gradient (DINOSAR content map) regions | 33 | 19 | 40 | 6 | 27 | 29 | 38 | 11 | 33 | 7 | 21 | 21 | 17 | 22 | 41 | 49 | 13 | 28 | 23 | 21 | 90 | 16 |
| SSL-ATRNet-STAR chips / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / gradient-size random windows (control) | 37 | 7 | 30 | 14 | 19 | 12 | 35 | 5 | 30 | 4 | 11 | 20 | 15 | 20 | 38 | 51 | 10 | 26 | 18 | 27 | 87 | 17 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at random places | 34 | 15 | 39 | 3 | 17 | 33 | 37 | 6 | 46 | 4 | 16 | 17 | 29 | 24 | 35 | 53 | 10 | 28 | 20 | 27 | 83 | 16 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at brightness-rule spots | 29 | 11 | 36 | 8 | 27 | 44 | 28 | 6 | 31 | 6 | 22 | 22 | 25 | 20 | 36 | 52 | 11 | 30 | 18 | 31 | 86 | 17 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at SARMAE spots | 32 | 17 | 31 | 3 | 18 | 42 | 40 | 5 | 43 | 10 | 23 | 22 | 26 | 20 | 34 | 47 | 9 | 32 | 21 | 31 | 84 | 16 |
| SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at DINOSAR-map spots | 31 | 13 | 29 | 3 | 26 | 44 | 36 | 6 | 43 | 3 | 23 | 25 | 23 | 23 | 36 | 54 | 12 | 28 | 19 | 30 | 87 | 23 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at random places | 39 | 15 | 38 | 3 | 29 | 42 | 44 | 9 | 46 | 5 | 15 | 16 | 24 | 13 | 40 | 49 | 9 | 27 | 22 | 31 | 87 | 18 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at brightness-rule spots | 35 | 19 | 42 | 6 | 27 | 46 | 38 | 4 | 19 | 2 | 18 | 16 | 27 | 20 | 40 | 53 | 10 | 29 | 21 | 35 | 87 | 20 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at SARMAE spots | 36 | 21 | 45 | 3 | 28 | 44 | 42 | 13 | 31 | 2 | 15 | 13 | 22 | 15 | 38 | 55 | 11 | 31 | 20 | 30 | 88 | 17 |
| SSL-FAIR-CSAR tiles, 500 epochs / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR / published DINO, crops at DINOSAR-map spots | 34 | 13 | 44 | 3 | 26 | 44 | 32 | 8 | 31 | 6 | 17 | 18 | 30 | 13 | 43 | 53 | 8 | 28 | 21 | 33 | 87 | 19 |
