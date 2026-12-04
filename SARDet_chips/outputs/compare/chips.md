# SARDet-100K chip classification (study S1: SSL on the scenes, fine-tuned and tested on chips)

Mean per-class accuracy on test_clean, % (headline); per split and mean (sd). Then overall accuracy on test_clean, then both on the full test set.


## Mean per-class accuracy, test_clean

| method | 1pct (s1 / s2 / s3) | mean (sd) | 3pct (s1 / s2 / s3) | mean (sd) | 10pct (s1 / s2 / s3) | mean (sd) |
|---|---|---|---|---|---|---|
| ImageNet start (no SSL) | 82.9 / 80.5 / 79.6 | 81.0 (1.7) | 92.5 / 91.5 / 90.2 | 91.4 (1.2) | 96.3 / 97.6 / 95.6 | 96.5 (1.0) |
| DINO on scenes | 86.4 / 81.5 / 78.8 | 82.2 (3.9) | 92.8 / 93.3 / 90.2 | 92.1 (1.6) | 96.5 / 97.9 / 96.4 | 97.0 (0.8) |
| LeJEPA on scenes | 82.5 / 82.3 / 79.1 | 81.3 (1.9) | 92.5 / 91.1 / 89.2 | 90.9 (1.7) | 95.6 / 97.7 / 96.2 | 96.5 (1.1) |
| SparK on scenes | 84.0 / 83.9 / 79.1 | 82.3 (2.8) | 91.6 / 90.7 / 89.4 | 90.6 (1.1) | 95.8 / 97.7 / 96.5 | 96.7 (0.9) |
| RegionDINO scene+object | 85.3 / 84.6 / 77.2 | 82.4 (4.5) | 92.8 / 91.6 / 90.0 | 91.5 (1.4) | 96.9 / 98.3 / 96.1 | 97.1 (1.1) |
| RegionDINO scene+object, random windows (control) | 86.0 / 85.3 / 79.6 | 83.6 (3.5) | 91.3 / 92.1 / 90.4 | 91.3 (0.9) | 96.8 / 98.1 / 96.8 | 97.2 (0.8) |
| RegionDINO object-only | 85.4 / 82.6 / 79.3 | 82.4 (3.0) | 92.7 / 92.3 / 90.6 | 91.9 (1.1) | 96.3 / 97.0 / 97.0 | 96.8 (0.4) |
| RegionDINO object-only, random windows (control) | 82.8 / 80.2 / 78.5 | 80.5 (2.2) | 91.2 / 94.8 / 90.3 | 92.1 (2.4) | 96.9 / 98.3 / 96.5 | 97.3 (1.0) |
| RegionDINO object-only, teacher regions | 84.7 / 81.2 / 80.2 | 82.0 (2.3) | 92.8 / 92.6 / 88.8 | 91.4 (2.3) | 97.0 / 98.0 / 96.5 | 97.2 (0.8) |
| RegionDINO object-only, teacher-size random windows (control) | 84.7 / 79.2 / 77.3 | 80.4 (3.8) | 92.0 / 89.6 / 89.1 | 90.2 (1.6) | 96.0 / 97.9 / 96.6 | 96.8 (1.0) |
| SSL on FAIR-CSAR tiles: DINO | 83.2 / 81.2 / 78.9 | 81.1 (2.2) | 93.7 / 93.0 / 91.6 | 92.8 (1.1) | 96.5 / 97.9 / 97.3 | 97.2 (0.7) |
| SSL on FAIR-CSAR tiles: RegionDINO object-only | 84.5 / 80.4 / 82.5 | 82.5 (2.0) | 91.0 / 91.1 / 89.8 | 90.6 (0.7) | 96.4 / 97.3 / 96.5 | 96.7 (0.5) |
| SSL on FAIR-CSAR tiles: random windows (control) | 84.1 / 83.0 / 78.8 | 81.9 (2.8) | 92.1 / 92.2 / 90.4 | 91.6 (1.0) | 95.6 / 98.3 / 96.3 | 96.7 (1.4) |
| SSL on FAIR-CSAR tiles: teacher regions | 83.0 / 80.7 / 79.3 | 81.0 (1.9) | 91.5 / 91.7 / 89.8 | 91.0 (1.0) | 96.3 / 97.5 / 97.2 | 97.0 (0.6) |
| SSL on FAIR-CSAR tiles: teacher-size random windows (control) | 83.5 / 80.9 / 80.0 | 81.5 (1.9) | 92.3 / 91.7 / 91.1 | 91.7 (0.6) | 95.9 / 97.9 / 96.6 | 96.8 (1.0) |
| RegionDINO object-only, gradient regions | 85.1 / 82.0 / 78.3 | 81.8 (3.4) | 93.2 / 93.2 / 89.2 | 91.9 (2.3) | 96.1 / 98.4 / 96.8 | 97.1 (1.2) |
| RegionDINO object-only, gradient-size random windows (control) | 85.9 / 81.4 / 78.3 | 81.9 (3.9) | 92.9 / 93.3 / 89.4 | 91.8 (2.2) | 96.7 / 97.7 / 96.2 | 96.9 (0.8) |
| SSL on FAIR-CSAR tiles: gradient regions | 83.9 / 78.4 / 79.5 | 80.6 (2.9) | 92.8 / 91.0 / 89.7 | 91.2 (1.5) | 96.5 / 98.0 / 96.4 | 97.0 (0.9) |
| SSL on FAIR-CSAR tiles: gradient-size random windows (control) | 81.8 / 81.4 / 78.9 | 80.7 (1.6) | 92.5 / 91.8 / 90.5 | 91.6 (1.0) | 96.4 / 98.1 / 96.6 | 97.0 (1.0) |
| SSL on ATRNet-STAR chips: DINO | 85.1 / 77.9 / 81.9 | 81.6 (3.6) | 91.5 / 92.1 / 90.6 | 91.4 (0.8) | 95.8 / 97.9 / 97.1 | 96.9 (1.1) |
| SSL on ATRNet-STAR chips: LeJEPA | 82.0 / 76.9 / 80.1 | 79.7 (2.6) | 91.2 / 90.3 / 89.6 | 90.4 (0.8) | 95.6 / 97.7 / 95.6 | 96.3 (1.2) |
| SSL on ATRNet-STAR chips: SparK | 83.2 / 79.7 / 80.3 | 81.1 (1.8) | 90.6 / 90.2 / 88.4 | 89.7 (1.2) | 95.6 / 97.5 / 96.7 | 96.6 (0.9) |
| SSL on ATRNet-STAR chips: DINO, RegionSSL engine | 85.0 / 78.4 / 77.7 | 80.4 (4.0) | 91.0 / 91.8 / 89.8 | 90.8 (1.0) | 96.3 / 96.7 / 96.3 | 96.4 (0.2) |
| SSL on ATRNet-STAR chips: RegionDINO object-only | 86.0 / 80.2 / 79.9 | 82.0 (3.4) | 91.7 / 90.2 / 87.9 | 90.0 (1.9) | 96.0 / 98.1 / 96.2 | 96.8 (1.1) |
| SSL on ATRNet-STAR chips: random windows (control) | 84.9 / 79.1 / 79.3 | 81.1 (3.3) | 91.2 / 91.3 / 89.5 | 90.7 (1.0) | 95.8 / 97.9 / 97.2 | 97.0 (1.0) |
| SSL on ATRNet-STAR chips: RegionDINO object-only, teacher (SARMAE) regions | 83.6 / 77.8 / 80.8 | 80.7 (2.9) | 92.2 / 91.5 / 90.5 | 91.4 (0.9) | 96.6 / 98.4 / 97.0 | 97.3 (0.9) |
| SSL on ATRNet-STAR chips: teacher-size random windows (control) | 84.4 / 79.7 / 80.8 | 81.7 (2.5) | 92.4 / 91.9 / 88.6 | 91.0 (2.0) | 96.2 / 97.8 / 96.9 | 97.0 (0.8) |
| SSL on ATRNet-STAR chips: RegionDINO object-only, gradient (DINOSAR content map) regions | 85.2 / 81.7 / 80.4 | 82.5 (2.5) | 91.6 / 90.9 / 89.9 | 90.8 (0.8) | 96.3 / 97.6 / 96.8 | 96.9 (0.6) |
| SSL on ATRNet-STAR chips: gradient-size random windows (control) | 81.7 / 78.4 / 79.5 | 79.8 (1.7) | 92.1 / 90.6 / 89.7 | 90.8 (1.2) | 95.3 / 97.6 / 96.7 | 96.5 (1.2) |
| SSL on FAIR-CSAR tiles: LeJEPA | 82.3 / 81.1 / 79.2 | 80.9 (1.6) | 92.7 / 92.1 / 90.1 | 91.6 (1.4) | 96.5 / 98.1 / 95.9 | 96.8 (1.1) |
| SSL on FAIR-CSAR tiles: SparK | 82.7 / 76.6 / 79.3 | 79.5 (3.1) | 91.0 / 90.0 / 89.0 | 90.0 (1.0) | 96.0 / 97.9 / 96.8 | 96.9 (0.9) |
| SSL on SARDet-100K scenes: published DINO, crops at random places | 84.1 / 85.4 / 78.8 | 82.8 (3.5) | 93.7 / 93.2 / 90.8 | 92.6 (1.6) | 96.5 / 98.1 / 96.7 | 97.1 (0.9) |
| SSL on SARDet-100K scenes: published DINO, crops at brightness-rule spots | 85.9 / 83.3 / 80.9 | 83.3 (2.5) | 93.6 / 92.3 / 90.6 | 92.2 (1.5) | 96.7 / 97.8 / 96.8 | 97.1 (0.6) |
| SSL on SARDet-100K scenes: published DINO, crops at SARMAE spots | 85.4 / 80.7 / 80.1 | 82.0 (2.9) | 93.5 / 93.8 / 90.3 | 92.6 (1.9) | 96.1 / 98.1 / 96.8 | 97.0 (1.0) |
| SSL on SARDet-100K scenes: published DINO, crops at DINOSAR-map spots | 85.2 / 82.1 / 79.2 | 82.2 (3.0) | 91.7 / 92.6 / 89.4 | 91.3 (1.6) | 96.4 / 97.9 / 96.6 | 97.0 (0.8) |
| SSL on FAIR-CSAR tiles: published DINO, crops at random places | 84.7 / 78.5 / 79.1 | 80.7 (3.4) | 92.6 / 92.8 / 89.9 | 91.8 (1.7) | 95.8 / 98.3 / 96.6 | 96.9 (1.3) |
| SSL on FAIR-CSAR tiles: published DINO, crops at brightness-rule spots | 84.5 / 83.1 / 77.9 | 81.9 (3.5) | 91.7 / 93.4 / 90.5 | 91.9 (1.5) | 95.3 / 97.8 / 97.0 | 96.7 (1.2) |
| SSL on FAIR-CSAR tiles: published DINO, crops at SARMAE spots | 80.9 / 82.3 / 79.9 | 81.0 (1.2) | 91.8 / 92.1 / 90.4 | 91.4 (0.9) | 96.6 / 97.9 / 96.2 | 96.9 (0.9) |
| SSL on FAIR-CSAR tiles: published DINO, crops at DINOSAR-map spots | 84.8 / 78.7 / 78.7 | 80.7 (3.5) | 91.5 / 91.9 / 91.0 | 91.5 (0.5) | 95.2 / 97.7 / 96.5 | 96.4 (1.3) |

## Overall accuracy, test_clean

| method | 1pct (s1 / s2 / s3) | mean (sd) | 3pct (s1 / s2 / s3) | mean (sd) | 10pct (s1 / s2 / s3) | mean (sd) |
|---|---|---|---|---|---|---|
| ImageNet start (no SSL) | 92.2 / 90.6 / 92.2 | 91.7 (1.0) | 96.9 / 96.8 / 96.2 | 96.7 (0.4) | 98.7 / 98.9 / 97.7 | 98.4 (0.6) |
| DINO on scenes | 93.8 / 91.8 / 91.1 | 92.3 (1.4) | 97.5 / 96.8 / 95.7 | 96.7 (0.9) | 98.9 / 99.1 / 99.0 | 99.0 (0.1) |
| LeJEPA on scenes | 93.2 / 91.9 / 90.9 | 92.0 (1.1) | 97.4 / 96.5 / 95.6 | 96.5 (0.9) | 98.9 / 99.1 / 98.8 | 98.9 (0.1) |
| SparK on scenes | 93.1 / 92.1 / 92.4 | 92.5 (0.5) | 97.0 / 96.1 / 96.0 | 96.4 (0.6) | 98.7 / 99.0 / 98.5 | 98.7 (0.3) |
| RegionDINO scene+object | 93.6 / 93.5 / 91.1 | 92.7 (1.4) | 97.0 / 96.8 / 95.5 | 96.4 (0.8) | 99.1 / 99.3 / 98.3 | 98.9 (0.5) |
| RegionDINO scene+object, random windows (control) | 93.4 / 92.3 / 91.0 | 92.2 (1.2) | 96.9 / 96.7 / 95.6 | 96.4 (0.7) | 99.0 / 99.2 / 99.0 | 99.1 (0.1) |
| RegionDINO object-only | 94.3 / 92.4 / 91.1 | 92.6 (1.6) | 97.3 / 96.8 / 96.4 | 96.8 (0.5) | 98.6 / 99.0 / 98.7 | 98.8 (0.2) |
| RegionDINO object-only, random windows (control) | 92.5 / 91.5 / 91.7 | 91.9 (0.6) | 97.1 / 96.8 / 96.4 | 96.8 (0.4) | 99.0 / 99.3 / 98.8 | 99.0 (0.2) |
| RegionDINO object-only, teacher regions | 93.1 / 91.9 / 90.9 | 92.0 (1.1) | 97.3 / 96.8 / 95.7 | 96.6 (0.8) | 99.0 / 99.3 / 98.6 | 99.0 (0.3) |
| RegionDINO object-only, teacher-size random windows (control) | 93.3 / 91.4 / 91.4 | 92.0 (1.1) | 96.9 / 95.8 / 95.8 | 96.2 (0.6) | 98.7 / 99.2 / 99.0 | 98.9 (0.3) |
| SSL on FAIR-CSAR tiles: DINO | 92.6 / 92.2 / 91.6 | 92.1 (0.5) | 97.1 / 96.9 / 95.7 | 96.6 (0.7) | 98.7 / 99.0 / 99.0 | 98.9 (0.1) |
| SSL on FAIR-CSAR tiles: RegionDINO object-only | 93.3 / 91.3 / 93.1 | 92.6 (1.1) | 95.0 / 95.9 / 96.2 | 95.7 (0.6) | 98.8 / 99.0 / 98.8 | 98.9 (0.1) |
| SSL on FAIR-CSAR tiles: random windows (control) | 93.7 / 92.0 / 91.9 | 92.6 (1.0) | 96.7 / 96.7 / 96.1 | 96.5 (0.3) | 98.7 / 99.2 / 98.2 | 98.7 (0.5) |
| SSL on FAIR-CSAR tiles: teacher regions | 92.3 / 91.7 / 91.4 | 91.8 (0.5) | 96.6 / 96.7 / 96.1 | 96.5 (0.3) | 98.8 / 98.9 / 98.7 | 98.8 (0.1) |
| SSL on FAIR-CSAR tiles: teacher-size random windows (control) | 91.0 / 91.7 / 92.2 | 91.6 (0.6) | 96.7 / 96.6 / 96.7 | 96.7 (0.0) | 98.6 / 99.2 / 98.7 | 98.8 (0.3) |
| RegionDINO object-only, gradient regions | 94.5 / 91.9 / 91.6 | 92.7 (1.6) | 97.5 / 96.9 / 96.0 | 96.8 (0.8) | 98.9 / 99.3 / 99.0 | 99.0 (0.2) |
| RegionDINO object-only, gradient-size random windows (control) | 93.4 / 92.3 / 90.9 | 92.2 (1.2) | 96.7 / 96.8 / 95.8 | 96.4 (0.6) | 98.9 / 99.2 / 98.6 | 98.9 (0.3) |
| SSL on FAIR-CSAR tiles: gradient regions | 93.3 / 91.5 / 92.5 | 92.4 (0.9) | 96.5 / 96.4 / 96.0 | 96.3 (0.2) | 98.5 / 99.2 / 98.8 | 98.8 (0.4) |
| SSL on FAIR-CSAR tiles: gradient-size random windows (control) | 91.7 / 92.4 / 91.5 | 91.9 (0.5) | 96.9 / 96.0 / 96.3 | 96.4 (0.4) | 98.7 / 99.1 / 98.9 | 98.9 (0.2) |
| SSL on ATRNet-STAR chips: DINO | 93.9 / 90.9 / 92.0 | 92.3 (1.5) | 96.0 / 97.0 / 95.5 | 96.2 (0.8) | 98.6 / 99.2 / 99.0 | 98.9 (0.3) |
| SSL on ATRNet-STAR chips: LeJEPA | 92.8 / 90.8 / 92.5 | 92.0 (1.1) | 96.5 / 95.6 / 95.3 | 95.8 (0.6) | 98.6 / 99.2 / 98.2 | 98.7 (0.5) |
| SSL on ATRNet-STAR chips: SparK | 91.9 / 91.1 / 91.9 | 91.6 (0.5) | 96.5 / 96.3 / 95.7 | 96.2 (0.4) | 98.6 / 99.1 / 98.3 | 98.7 (0.4) |
| SSL on ATRNet-STAR chips: DINO, RegionSSL engine | 93.4 / 90.6 / 91.8 | 91.9 (1.4) | 96.7 / 96.2 / 95.6 | 96.2 (0.5) | 98.6 / 99.1 / 98.4 | 98.7 (0.3) |
| SSL on ATRNet-STAR chips: RegionDINO object-only | 92.5 / 91.8 / 91.7 | 92.0 (0.4) | 97.1 / 96.2 / 94.5 | 96.0 (1.4) | 98.9 / 99.1 / 98.3 | 98.8 (0.4) |
| SSL on ATRNet-STAR chips: random windows (control) | 93.6 / 91.1 / 92.1 | 92.3 (1.3) | 96.4 / 96.3 / 96.2 | 96.3 (0.1) | 98.3 / 98.7 / 99.0 | 98.7 (0.3) |
| SSL on ATRNet-STAR chips: RegionDINO object-only, teacher (SARMAE) regions | 93.1 / 90.6 / 92.2 | 92.0 (1.2) | 96.9 / 96.6 / 96.5 | 96.7 (0.2) | 98.9 / 99.2 / 98.8 | 99.0 (0.2) |
| SSL on ATRNet-STAR chips: teacher-size random windows (control) | 93.2 / 91.2 / 91.9 | 92.1 (1.0) | 97.4 / 96.5 / 95.5 | 96.5 (1.0) | 98.5 / 99.1 / 98.8 | 98.8 (0.3) |
| SSL on ATRNet-STAR chips: RegionDINO object-only, gradient (DINOSAR content map) regions | 94.1 / 91.8 / 92.4 | 92.8 (1.2) | 97.2 / 96.5 / 96.4 | 96.7 (0.5) | 98.9 / 99.0 / 98.8 | 98.9 (0.1) |
| SSL on ATRNet-STAR chips: gradient-size random windows (control) | 93.4 / 91.6 / 92.9 | 92.6 (0.9) | 96.5 / 96.4 / 95.6 | 96.2 (0.5) | 98.5 / 99.1 / 98.7 | 98.7 (0.3) |
| SSL on FAIR-CSAR tiles: LeJEPA | 91.9 / 91.9 / 91.6 | 91.8 (0.2) | 97.4 / 96.4 / 96.2 | 96.7 (0.6) | 98.9 / 99.0 / 98.3 | 98.8 (0.4) |
| SSL on FAIR-CSAR tiles: SparK | 92.1 / 91.2 / 91.7 | 91.7 (0.4) | 95.9 / 96.4 / 95.7 | 96.0 (0.3) | 98.6 / 99.1 / 98.5 | 98.7 (0.3) |
| SSL on SARDet-100K scenes: published DINO, crops at random places | 92.7 / 92.8 / 91.8 | 92.4 (0.5) | 97.9 / 96.9 / 96.1 | 97.0 (0.9) | 98.9 / 99.3 / 98.8 | 99.0 (0.3) |
| SSL on SARDet-100K scenes: published DINO, crops at brightness-rule spots | 94.0 / 92.7 / 93.4 | 93.4 (0.7) | 97.4 / 96.8 / 96.4 | 96.9 (0.5) | 98.9 / 99.2 / 98.8 | 99.0 (0.2) |
| SSL on SARDet-100K scenes: published DINO, crops at SARMAE spots | 93.4 / 91.7 / 91.4 | 92.2 (1.0) | 97.5 / 97.4 / 96.3 | 97.1 (0.7) | 98.8 / 99.2 / 98.9 | 98.9 (0.2) |
| SSL on SARDet-100K scenes: published DINO, crops at DINOSAR-map spots | 93.2 / 92.2 / 92.2 | 92.6 (0.6) | 97.3 / 97.3 / 96.1 | 96.9 (0.7) | 98.9 / 99.2 / 98.8 | 99.0 (0.2) |
| SSL on FAIR-CSAR tiles: published DINO, crops at random places | 93.7 / 91.2 / 91.4 | 92.1 (1.4) | 97.1 / 96.2 / 96.4 | 96.6 (0.5) | 98.8 / 99.3 / 98.6 | 98.9 (0.3) |
| SSL on FAIR-CSAR tiles: published DINO, crops at brightness-rule spots | 93.2 / 92.1 / 91.2 | 92.2 (1.0) | 97.2 / 96.5 / 96.7 | 96.8 (0.4) | 96.9 / 99.1 / 98.8 | 98.3 (1.2) |
| SSL on FAIR-CSAR tiles: published DINO, crops at SARMAE spots | 92.2 / 91.3 / 91.4 | 91.6 (0.5) | 97.0 / 97.0 / 95.7 | 96.6 (0.8) | 98.9 / 99.2 / 98.6 | 98.9 (0.3) |
| SSL on FAIR-CSAR tiles: published DINO, crops at DINOSAR-map spots | 93.3 / 90.5 / 92.0 | 91.9 (1.4) | 97.0 / 95.8 / 96.0 | 96.3 (0.6) | 98.2 / 99.2 / 98.6 | 98.7 (0.5) |

## Mean per-class accuracy, full test

| method | 1pct (s1 / s2 / s3) | mean (sd) | 3pct (s1 / s2 / s3) | mean (sd) | 10pct (s1 / s2 / s3) | mean (sd) |
|---|---|---|---|---|---|---|
| ImageNet start (no SSL) | 82.8 / 80.3 / 79.5 | 80.8 (1.7) | 92.2 / 91.2 / 90.1 | 91.2 (1.1) | 96.0 / 97.5 / 95.6 | 96.4 (1.0) |
| DINO on scenes | 86.2 / 81.1 / 78.7 | 82.0 (3.8) | 92.5 / 93.0 / 90.1 | 91.9 (1.5) | 96.2 / 97.9 / 96.3 | 96.8 (0.9) |
| LeJEPA on scenes | 82.2 / 81.8 / 79.0 | 81.0 (1.8) | 92.2 / 90.6 / 88.8 | 90.5 (1.7) | 95.4 / 97.6 / 96.0 | 96.3 (1.1) |
| SparK on scenes | 83.8 / 83.8 / 79.0 | 82.2 (2.7) | 91.3 / 90.5 / 89.1 | 90.3 (1.1) | 95.6 / 97.7 / 96.5 | 96.6 (1.0) |
| RegionDINO scene+object | 85.2 / 84.2 / 77.0 | 82.1 (4.5) | 92.5 / 91.4 / 89.9 | 91.3 (1.3) | 96.8 / 98.2 / 95.9 | 97.0 (1.1) |
| RegionDINO scene+object, random windows (control) | 85.9 / 85.0 / 79.4 | 83.4 (3.5) | 91.1 / 91.9 / 90.2 | 91.1 (0.8) | 96.5 / 98.1 / 96.6 | 97.1 (0.9) |
| RegionDINO object-only | 85.3 / 82.3 / 79.3 | 82.3 (3.0) | 92.4 / 92.1 / 90.6 | 91.7 (1.0) | 96.2 / 97.0 / 96.9 | 96.7 (0.5) |
| RegionDINO object-only, random windows (control) | 82.7 / 79.9 / 78.4 | 80.3 (2.2) | 91.0 / 94.7 / 90.3 | 92.0 (2.4) | 96.7 / 98.3 / 96.4 | 97.1 (1.0) |
| RegionDINO object-only, teacher regions | 84.5 / 80.9 / 80.1 | 81.8 (2.4) | 92.5 / 92.4 / 88.6 | 91.2 (2.2) | 96.7 / 98.0 / 96.5 | 97.1 (0.8) |
| RegionDINO object-only, teacher-size random windows (control) | 84.6 / 78.7 / 77.3 | 80.2 (3.9) | 91.8 / 89.3 / 89.0 | 90.0 (1.5) | 95.7 / 97.8 / 96.5 | 96.7 (1.1) |
| SSL on FAIR-CSAR tiles: DINO | 83.1 / 80.9 / 78.8 | 80.9 (2.2) | 93.5 / 92.9 / 91.5 | 92.6 (1.0) | 96.3 / 97.9 / 97.2 | 97.1 (0.8) |
| SSL on FAIR-CSAR tiles: RegionDINO object-only | 84.3 / 80.1 / 82.5 | 82.3 (2.1) | 90.7 / 90.8 / 89.7 | 90.4 (0.6) | 96.2 / 97.2 / 96.4 | 96.6 (0.6) |
| SSL on FAIR-CSAR tiles: random windows (control) | 83.9 / 82.7 / 78.8 | 81.8 (2.7) | 91.9 / 91.8 / 90.4 | 91.4 (0.8) | 95.5 / 98.2 / 96.2 | 96.7 (1.4) |
| SSL on FAIR-CSAR tiles: teacher regions | 82.8 / 80.4 / 79.2 | 80.8 (1.9) | 91.2 / 91.5 / 89.8 | 90.8 (0.9) | 96.2 / 97.5 / 97.2 | 97.0 (0.7) |
| SSL on FAIR-CSAR tiles: teacher-size random windows (control) | 83.4 / 80.4 / 80.0 | 81.2 (1.9) | 92.0 / 91.3 / 91.0 | 91.5 (0.5) | 95.8 / 97.9 / 96.5 | 96.7 (1.1) |
| RegionDINO object-only, gradient regions | 85.0 / 81.7 / 78.3 | 81.7 (3.4) | 92.8 / 92.9 / 89.2 | 91.6 (2.1) | 96.0 / 98.4 / 96.8 | 97.1 (1.2) |
| RegionDINO object-only, gradient-size random windows (control) | 85.8 / 81.0 / 78.3 | 81.7 (3.8) | 92.7 / 93.1 / 89.2 | 91.7 (2.1) | 96.6 / 97.7 / 96.2 | 96.8 (0.8) |
| SSL on FAIR-CSAR tiles: gradient regions | 83.8 / 78.1 / 79.5 | 80.5 (3.0) | 92.6 / 90.8 / 89.5 | 90.9 (1.6) | 96.3 / 98.1 / 96.3 | 96.9 (1.0) |
| SSL on FAIR-CSAR tiles: gradient-size random windows (control) | 81.7 / 81.0 / 78.9 | 80.5 (1.4) | 92.2 / 91.6 / 90.4 | 91.4 (0.9) | 96.3 / 98.1 / 96.6 | 97.0 (1.0) |
| SSL on ATRNet-STAR chips: DINO | 85.0 / 77.5 / 81.9 | 81.5 (3.8) | 91.2 / 91.7 / 90.5 | 91.1 (0.6) | 95.8 / 97.9 / 97.0 | 96.9 (1.1) |
| SSL on ATRNet-STAR chips: LeJEPA | 82.0 / 76.7 / 80.1 | 79.6 (2.7) | 91.0 / 90.1 / 89.5 | 90.2 (0.8) | 95.6 / 97.7 / 95.6 | 96.3 (1.2) |
| SSL on ATRNet-STAR chips: SparK | 83.0 / 79.4 / 80.0 | 80.8 (1.9) | 90.4 / 90.1 / 88.3 | 89.6 (1.1) | 95.4 / 97.4 / 96.6 | 96.5 (1.0) |
| SSL on ATRNet-STAR chips: DINO, RegionSSL engine | 85.0 / 78.1 / 77.8 | 80.3 (4.1) | 90.7 / 91.5 / 89.7 | 90.6 (0.9) | 96.1 / 96.6 / 96.2 | 96.3 (0.2) |
| SSL on ATRNet-STAR chips: RegionDINO object-only | 85.8 / 79.9 / 79.7 | 81.8 (3.4) | 91.4 / 89.9 / 87.8 | 89.7 (1.8) | 95.9 / 98.1 / 96.0 | 96.7 (1.2) |
| SSL on ATRNet-STAR chips: random windows (control) | 84.7 / 78.8 / 79.0 | 80.8 (3.3) | 91.0 / 91.1 / 89.3 | 90.5 (1.0) | 95.7 / 97.9 / 97.1 | 96.9 (1.1) |
| SSL on ATRNet-STAR chips: RegionDINO object-only, teacher (SARMAE) regions | 83.5 / 77.6 / 80.8 | 80.6 (3.0) | 91.9 / 91.2 / 90.4 | 91.2 (0.7) | 96.4 / 98.4 / 96.9 | 97.2 (1.0) |
| SSL on ATRNet-STAR chips: teacher-size random windows (control) | 84.3 / 79.6 / 80.7 | 81.5 (2.5) | 92.0 / 91.6 / 88.5 | 90.7 (1.9) | 96.0 / 97.8 / 96.8 | 96.9 (0.9) |
| SSL on ATRNet-STAR chips: RegionDINO object-only, gradient (DINOSAR content map) regions | 85.1 / 81.5 / 80.4 | 82.3 (2.4) | 91.3 / 90.7 / 89.8 | 90.6 (0.8) | 96.1 / 97.6 / 96.7 | 96.8 (0.7) |
| SSL on ATRNet-STAR chips: gradient-size random windows (control) | 81.6 / 78.1 / 79.3 | 79.7 (1.8) | 91.8 / 90.3 / 89.6 | 90.6 (1.1) | 95.2 / 97.5 / 96.6 | 96.4 (1.2) |
| SSL on FAIR-CSAR tiles: LeJEPA | 82.2 / 80.9 / 79.2 | 80.8 (1.5) | 92.5 / 92.0 / 89.8 | 91.4 (1.4) | 96.2 / 98.1 / 95.9 | 96.7 (1.2) |
| SSL on FAIR-CSAR tiles: SparK | 82.5 / 76.4 / 79.2 | 79.4 (3.1) | 90.7 / 89.7 / 88.8 | 89.7 (1.0) | 95.8 / 97.9 / 96.6 | 96.8 (1.0) |
| SSL on SARDet-100K scenes: published DINO, crops at random places | 84.1 / 85.1 / 78.8 | 82.7 (3.4) | 93.4 / 92.8 / 90.8 | 92.3 (1.4) | 96.4 / 98.1 / 96.7 | 97.1 (0.9) |
| SSL on SARDet-100K scenes: published DINO, crops at brightness-rule spots | 85.8 / 82.9 / 80.8 | 83.2 (2.5) | 93.5 / 92.2 / 90.5 | 92.0 (1.5) | 96.5 / 97.8 / 96.7 | 97.0 (0.7) |
| SSL on SARDet-100K scenes: published DINO, crops at SARMAE spots | 85.3 / 80.4 / 80.0 | 81.9 (2.9) | 93.3 / 93.7 / 90.3 | 92.4 (1.9) | 95.9 / 98.1 / 96.8 | 96.9 (1.1) |
| SSL on SARDet-100K scenes: published DINO, crops at DINOSAR-map spots | 84.9 / 81.7 / 79.2 | 81.9 (2.9) | 91.5 / 92.2 / 89.2 | 91.0 (1.6) | 96.2 / 97.9 / 96.4 | 96.9 (0.9) |
| SSL on FAIR-CSAR tiles: published DINO, crops at random places | 84.5 / 78.2 / 79.1 | 80.6 (3.4) | 92.3 / 92.7 / 89.8 | 91.6 (1.6) | 95.7 / 98.3 / 96.5 | 96.8 (1.3) |
| SSL on FAIR-CSAR tiles: published DINO, crops at brightness-rule spots | 84.4 / 82.9 / 77.8 | 81.7 (3.5) | 91.4 / 93.2 / 90.3 | 91.6 (1.5) | 95.1 / 97.7 / 96.9 | 96.6 (1.3) |
| SSL on FAIR-CSAR tiles: published DINO, crops at SARMAE spots | 80.9 / 82.1 / 79.7 | 80.9 (1.2) | 91.6 / 91.8 / 90.2 | 91.2 (0.9) | 96.3 / 97.8 / 96.1 | 96.7 (0.9) |
| SSL on FAIR-CSAR tiles: published DINO, crops at DINOSAR-map spots | 84.6 / 78.6 / 78.7 | 80.6 (3.5) | 91.3 / 91.7 / 91.0 | 91.3 (0.3) | 94.9 / 97.6 / 96.4 | 96.3 (1.4) |

## Overall accuracy, full test

| method | 1pct (s1 / s2 / s3) | mean (sd) | 3pct (s1 / s2 / s3) | mean (sd) | 10pct (s1 / s2 / s3) | mean (sd) |
|---|---|---|---|---|---|---|
| ImageNet start (no SSL) | 92.1 / 90.4 / 92.0 | 91.5 (1.0) | 96.8 / 96.7 / 96.2 | 96.5 (0.3) | 98.6 / 98.8 / 97.7 | 98.4 (0.6) |
| DINO on scenes | 93.7 / 91.6 / 90.9 | 92.1 (1.5) | 97.4 / 96.7 / 95.6 | 96.6 (0.9) | 98.8 / 99.1 / 98.9 | 98.9 (0.1) |
| LeJEPA on scenes | 92.9 / 91.7 / 90.8 | 91.8 (1.1) | 97.3 / 96.3 / 95.4 | 96.3 (0.9) | 98.8 / 99.0 / 98.8 | 98.9 (0.1) |
| SparK on scenes | 93.0 / 91.9 / 92.2 | 92.4 (0.6) | 96.9 / 96.0 / 95.9 | 96.3 (0.6) | 98.7 / 99.0 / 98.4 | 98.7 (0.3) |
| RegionDINO scene+object | 93.4 / 93.2 / 90.9 | 92.5 (1.4) | 96.9 / 96.6 / 95.5 | 96.3 (0.7) | 99.0 / 99.2 / 98.3 | 98.8 (0.5) |
| RegionDINO scene+object, random windows (control) | 93.3 / 92.2 / 90.8 | 92.1 (1.3) | 96.8 / 96.5 / 95.5 | 96.3 (0.7) | 99.0 / 99.2 / 98.9 | 99.0 (0.1) |
| RegionDINO object-only | 94.2 / 92.2 / 91.0 | 92.5 (1.6) | 97.2 / 96.6 / 96.3 | 96.7 (0.5) | 98.6 / 98.9 / 98.7 | 98.7 (0.2) |
| RegionDINO object-only, random windows (control) | 92.4 / 91.3 / 91.5 | 91.7 (0.6) | 97.0 / 96.7 / 96.4 | 96.7 (0.3) | 99.0 / 99.2 / 98.8 | 99.0 (0.2) |
| RegionDINO object-only, teacher regions | 92.9 / 91.7 / 90.7 | 91.8 (1.1) | 97.2 / 96.6 / 95.6 | 96.5 (0.8) | 98.9 / 99.3 / 98.6 | 98.9 (0.3) |
| RegionDINO object-only, teacher-size random windows (control) | 93.1 / 91.2 / 91.2 | 91.8 (1.1) | 96.8 / 95.6 / 95.7 | 96.0 (0.7) | 98.6 / 99.1 / 98.9 | 98.9 (0.3) |
| SSL on FAIR-CSAR tiles: DINO | 92.5 / 91.9 / 91.4 | 91.9 (0.5) | 97.0 / 96.8 / 95.7 | 96.5 (0.7) | 98.7 / 98.9 / 99.0 | 98.9 (0.1) |
| SSL on FAIR-CSAR tiles: RegionDINO object-only | 93.2 / 91.0 / 92.9 | 92.4 (1.2) | 94.9 / 95.7 / 96.1 | 95.6 (0.6) | 98.8 / 98.9 / 98.8 | 98.8 (0.1) |
| SSL on FAIR-CSAR tiles: random windows (control) | 93.6 / 91.8 / 91.7 | 92.4 (1.1) | 96.6 / 96.5 / 96.0 | 96.4 (0.3) | 98.6 / 99.2 / 98.2 | 98.7 (0.5) |
| SSL on FAIR-CSAR tiles: teacher regions | 92.2 / 91.5 / 91.2 | 91.6 (0.5) | 96.4 / 96.5 / 96.1 | 96.3 (0.3) | 98.7 / 98.9 / 98.6 | 98.7 (0.1) |
| SSL on FAIR-CSAR tiles: teacher-size random windows (control) | 90.8 / 91.5 / 92.0 | 91.4 (0.6) | 96.6 / 96.5 / 96.6 | 96.6 (0.1) | 98.5 / 99.2 / 98.7 | 98.8 (0.3) |
| RegionDINO object-only, gradient regions | 94.4 / 91.6 / 91.5 | 92.5 (1.6) | 97.4 / 96.7 / 95.9 | 96.7 (0.7) | 98.8 / 99.3 / 98.9 | 99.0 (0.2) |
| RegionDINO object-only, gradient-size random windows (control) | 93.3 / 92.0 / 90.8 | 92.0 (1.3) | 96.6 / 96.7 / 95.7 | 96.3 (0.6) | 98.9 / 99.1 / 98.6 | 98.9 (0.3) |
| SSL on FAIR-CSAR tiles: gradient regions | 93.2 / 91.3 / 92.4 | 92.3 (0.9) | 96.4 / 96.2 / 95.9 | 96.2 (0.2) | 98.5 / 99.2 / 98.8 | 98.8 (0.4) |
| SSL on FAIR-CSAR tiles: gradient-size random windows (control) | 91.6 / 92.2 / 91.3 | 91.7 (0.4) | 96.7 / 95.9 / 96.2 | 96.3 (0.4) | 98.7 / 99.1 / 98.8 | 98.9 (0.2) |
| SSL on ATRNet-STAR chips: DINO | 93.8 / 90.6 / 91.9 | 92.1 (1.6) | 95.9 / 96.8 / 95.5 | 96.1 (0.7) | 98.5 / 99.2 / 98.9 | 98.9 (0.3) |
| SSL on ATRNet-STAR chips: LeJEPA | 92.7 / 90.6 / 92.3 | 91.9 (1.1) | 96.4 / 95.5 / 95.3 | 95.7 (0.6) | 98.5 / 99.2 / 98.2 | 98.6 (0.5) |
| SSL on ATRNet-STAR chips: SparK | 91.7 / 90.9 / 91.8 | 91.5 (0.5) | 96.4 / 96.2 / 95.7 | 96.1 (0.4) | 98.5 / 99.1 / 98.3 | 98.6 (0.4) |
| SSL on ATRNet-STAR chips: DINO, RegionSSL engine | 93.3 / 90.4 / 91.6 | 91.8 (1.5) | 96.6 / 96.1 / 95.6 | 96.1 (0.5) | 98.5 / 99.0 / 98.3 | 98.6 (0.3) |
| SSL on ATRNet-STAR chips: RegionDINO object-only | 92.4 / 91.6 / 91.6 | 91.9 (0.5) | 97.0 / 96.1 / 94.4 | 95.8 (1.3) | 98.8 / 99.1 / 98.3 | 98.7 (0.4) |
| SSL on ATRNet-STAR chips: random windows (control) | 93.5 / 90.9 / 91.9 | 92.1 (1.3) | 96.3 / 96.2 / 96.1 | 96.2 (0.1) | 98.3 / 98.7 / 98.9 | 98.6 (0.3) |
| SSL on ATRNet-STAR chips: RegionDINO object-only, teacher (SARMAE) regions | 92.9 / 90.4 / 92.0 | 91.8 (1.3) | 96.8 / 96.4 / 96.5 | 96.6 (0.2) | 98.9 / 99.2 / 98.7 | 98.9 (0.2) |
| SSL on ATRNet-STAR chips: teacher-size random windows (control) | 93.0 / 91.0 / 91.7 | 91.9 (1.0) | 97.3 / 96.3 / 95.4 | 96.3 (1.0) | 98.4 / 99.1 / 98.8 | 98.8 (0.3) |
| SSL on ATRNet-STAR chips: RegionDINO object-only, gradient (DINOSAR content map) regions | 93.9 / 91.6 / 92.3 | 92.6 (1.2) | 97.1 / 96.4 / 96.3 | 96.6 (0.5) | 98.8 / 99.0 / 98.8 | 98.9 (0.1) |
| SSL on ATRNet-STAR chips: gradient-size random windows (control) | 93.2 / 91.3 / 92.7 | 92.4 (1.0) | 96.4 / 96.2 / 95.5 | 96.0 (0.5) | 98.4 / 99.0 / 98.6 | 98.7 (0.3) |
| SSL on FAIR-CSAR tiles: LeJEPA | 91.8 / 91.7 / 91.4 | 91.6 (0.2) | 97.3 / 96.3 / 96.1 | 96.6 (0.6) | 98.8 / 99.0 / 98.3 | 98.7 (0.4) |
| SSL on FAIR-CSAR tiles: SparK | 92.0 / 91.0 / 91.6 | 91.5 (0.5) | 95.7 / 96.2 / 95.6 | 95.9 (0.3) | 98.5 / 99.1 / 98.5 | 98.7 (0.3) |
| SSL on SARDet-100K scenes: published DINO, crops at random places | 92.6 / 92.7 / 91.7 | 92.3 (0.6) | 97.8 / 96.7 / 96.1 | 96.9 (0.9) | 98.8 / 99.3 / 98.7 | 98.9 (0.3) |
| SSL on SARDet-100K scenes: published DINO, crops at brightness-rule spots | 93.9 / 92.4 / 93.2 | 93.2 (0.8) | 97.4 / 96.7 / 96.3 | 96.8 (0.5) | 98.8 / 99.1 / 98.8 | 98.9 (0.2) |
| SSL on SARDet-100K scenes: published DINO, crops at SARMAE spots | 93.2 / 91.5 / 91.3 | 92.0 (1.1) | 97.4 / 97.3 / 96.2 | 97.0 (0.7) | 98.7 / 99.1 / 98.8 | 98.9 (0.2) |
| SSL on SARDet-100K scenes: published DINO, crops at DINOSAR-map spots | 93.0 / 92.0 / 92.1 | 92.4 (0.6) | 97.2 / 97.1 / 96.0 | 96.8 (0.7) | 98.8 / 99.1 / 98.7 | 98.9 (0.2) |
| SSL on FAIR-CSAR tiles: published DINO, crops at random places | 93.6 / 90.9 / 91.3 | 91.9 (1.5) | 97.0 / 96.1 / 96.3 | 96.5 (0.5) | 98.8 / 99.2 / 98.5 | 98.8 (0.4) |
| SSL on FAIR-CSAR tiles: published DINO, crops at brightness-rule spots | 93.1 / 91.8 / 91.1 | 92.0 (1.0) | 97.0 / 96.3 / 96.6 | 96.6 (0.4) | 96.8 / 99.1 / 98.8 | 98.2 (1.2) |
| SSL on FAIR-CSAR tiles: published DINO, crops at SARMAE spots | 92.1 / 91.1 / 91.2 | 91.4 (0.5) | 96.9 / 96.8 / 95.6 | 96.5 (0.7) | 98.8 / 99.1 / 98.6 | 98.8 (0.3) |
| SSL on FAIR-CSAR tiles: published DINO, crops at DINOSAR-map spots | 93.1 / 90.3 / 91.8 | 91.8 (1.4) | 96.9 / 95.7 / 95.9 | 96.1 (0.6) | 98.1 / 99.1 / 98.5 | 98.6 (0.5) |

## Paired differences, mean per-class accuracy on test_clean (points): method minus its reference, same split and budget

Reference: no SSL for DINO / LeJEPA / SparK; plain DINO for the RegionDINO rows and controls.

| method | budget | vs reference (s1 / s2 / s3) | mean | vs no SSL | mean |
|---|---|---|---|---|---|
| DINO on scenes | 1pct | +3.5 / +1.1 / -0.8 | +1.3 | +3.5 / +1.1 / -0.8 | +1.3 |
| DINO on scenes | 3pct | +0.3 / +1.8 / -0.0 | +0.7 | +0.3 / +1.8 / -0.0 | +0.7 |
| DINO on scenes | 10pct | +0.3 / +0.3 / +0.8 | +0.5 | +0.3 / +0.3 / +0.8 | +0.5 |
| LeJEPA on scenes | 1pct | -0.4 / +1.8 / -0.5 | +0.3 | -0.4 / +1.8 / -0.5 | +0.3 |
| LeJEPA on scenes | 3pct | +0.0 / -0.4 / -1.1 | -0.5 | +0.0 / -0.4 / -1.1 | -0.5 |
| LeJEPA on scenes | 10pct | -0.7 / +0.1 / +0.5 | -0.0 | -0.7 / +0.1 / +0.5 | -0.0 |
| SparK on scenes | 1pct | +1.1 / +3.4 / -0.4 | +1.4 | +1.1 / +3.4 / -0.4 | +1.4 |
| SparK on scenes | 3pct | -1.0 / -0.8 / -0.9 | -0.9 | -1.0 / -0.8 / -0.9 | -0.9 |
| SparK on scenes | 10pct | -0.4 / +0.1 / +0.9 | +0.2 | -0.4 / +0.1 / +0.9 | +0.2 |
| RegionDINO scene+object | 1pct | -1.1 / +3.1 / -1.6 | +0.1 | +2.4 / +4.1 / -2.4 | +1.4 |
| RegionDINO scene+object | 3pct | -0.0 / -1.7 / -0.2 | -0.6 | +0.3 / +0.1 / -0.2 | +0.0 |
| RegionDINO scene+object | 10pct | +0.4 / +0.3 / -0.4 | +0.1 | +0.7 / +0.6 / +0.4 | +0.6 |
| RegionDINO scene+object, random windows (control) | 1pct | -0.4 / +3.7 / +0.8 | +1.4 | +3.1 / +4.8 / +0.1 | +2.7 |
| RegionDINO scene+object, random windows (control) | 3pct | -1.5 / -1.1 / +0.1 | -0.8 | -1.2 / +0.6 / +0.1 | -0.2 |
| RegionDINO scene+object, random windows (control) | 10pct | +0.2 / +0.2 / +0.4 | +0.3 | +0.5 / +0.5 / +1.2 | +0.7 |
| RegionDINO object-only | 1pct | -1.0 / +1.0 / +0.6 | +0.2 | +2.5 / +2.1 / -0.2 | +1.5 |
| RegionDINO object-only | 3pct | -0.2 / -0.9 / +0.4 | -0.2 | +0.1 / +0.8 / +0.4 | +0.5 |
| RegionDINO object-only | 10pct | -0.2 / -0.9 / +0.6 | -0.2 | +0.1 / -0.6 / +1.4 | +0.3 |
| RegionDINO object-only, random windows (control) | 1pct | -3.5 / -1.4 / -0.3 | -1.7 | -0.0 / -0.3 / -1.1 | -0.5 |
| RegionDINO object-only, random windows (control) | 3pct | -1.6 / +1.6 / +0.0 | +0.0 | -1.3 / +3.3 / +0.0 | +0.7 |
| RegionDINO object-only, random windows (control) | 10pct | +0.4 / +0.4 / +0.1 | +0.3 | +0.7 / +0.7 / +0.9 | +0.7 |
| RegionDINO object-only, teacher regions | 1pct | -0.7 / -1.3 / +0.8 | -0.4 | +1.8 / +0.8 / +0.6 | +1.1 |
| RegionDINO object-only, teacher regions | 3pct | +0.1 / +0.3 / -1.9 | -0.5 | +0.3 / +1.1 / -1.5 | -0.0 |
| RegionDINO object-only, teacher regions | 10pct | +0.7 / +1.0 / -0.5 | +0.4 | +0.7 / +0.4 / +0.9 | +0.7 |
| RegionDINO object-only, teacher-size random windows (control) | 1pct | +0.0 / -2.1 / -2.9 | -1.6 | +1.8 / -1.3 / -2.2 | -0.6 |
| RegionDINO object-only, teacher-size random windows (control) | 3pct | -0.8 / -3.0 / +0.3 | -1.1 | -0.5 / -1.9 / -1.1 | -1.2 |
| RegionDINO object-only, teacher-size random windows (control) | 10pct | -1.0 / -0.2 / +0.0 | -0.4 | -0.3 / +0.2 / +0.9 | +0.3 |
| SSL on FAIR-CSAR tiles: DINO | 1pct | +0.4 / +0.7 / -0.7 | +0.1 | +0.4 / +0.7 / -0.7 | +0.1 |
| SSL on FAIR-CSAR tiles: DINO | 3pct | +1.2 / +1.5 / +1.4 | +1.4 | +1.2 / +1.5 / +1.4 | +1.4 |
| SSL on FAIR-CSAR tiles: DINO | 10pct | +0.2 / +0.3 / +1.7 | +0.7 | +0.2 / +0.3 / +1.7 | +0.7 |
| SSL on FAIR-CSAR tiles: RegionDINO object-only | 1pct | +1.3 / -0.8 / +3.6 | +1.4 | +1.6 / -0.1 / +3.0 | +1.5 |
| SSL on FAIR-CSAR tiles: RegionDINO object-only | 3pct | -2.7 / -1.9 / -1.8 | -2.2 | -1.5 / -0.4 / -0.4 | -0.8 |
| SSL on FAIR-CSAR tiles: RegionDINO object-only | 10pct | -0.1 / -0.6 / -0.8 | -0.5 | +0.1 / -0.3 / +0.9 | +0.2 |
| SSL on FAIR-CSAR tiles: random windows (control) | 1pct | +0.8 / +1.8 / -0.1 | +0.8 | +1.2 / +2.5 / -0.8 | +1.0 |
| SSL on FAIR-CSAR tiles: random windows (control) | 3pct | -1.7 / -0.9 / -1.2 | -1.2 | -0.5 / +0.7 / +0.2 | +0.1 |
| SSL on FAIR-CSAR tiles: random windows (control) | 10pct | -0.9 / +0.4 / -1.0 | -0.5 | -0.7 / +0.6 / +0.7 | +0.2 |
| SSL on FAIR-CSAR tiles: teacher regions | 1pct | -1.5 / +0.3 / -3.2 | -1.5 | +0.1 / +0.2 / -0.3 | +0.0 |
| SSL on FAIR-CSAR tiles: teacher regions | 3pct | +0.5 / +0.5 / +0.0 | +0.4 | -1.0 / +0.2 / -0.4 | -0.4 |
| SSL on FAIR-CSAR tiles: teacher regions | 10pct | -0.0 / +0.2 / +0.7 | +0.3 | +0.1 / -0.1 / +1.6 | +0.5 |
| SSL on FAIR-CSAR tiles: teacher-size random windows (control) | 1pct | +0.6 / +0.2 / +0.7 | +0.5 | +0.7 / +0.4 / +0.4 | +0.5 |
| SSL on FAIR-CSAR tiles: teacher-size random windows (control) | 3pct | +0.8 / +0.0 / +1.3 | +0.7 | -0.2 / +0.2 / +0.9 | +0.3 |
| SSL on FAIR-CSAR tiles: teacher-size random windows (control) | 10pct | -0.4 / +0.4 / -0.6 | -0.2 | -0.3 / +0.3 / +1.0 | +0.3 |
| RegionDINO object-only, gradient regions | 1pct | -0.3 / -0.6 / -1.0 | -0.6 | +2.2 / +1.5 / -1.3 | +0.8 |
| RegionDINO object-only, gradient regions | 3pct | +0.5 / +0.9 / -1.4 | -0.0 | +0.6 / +1.7 / -1.0 | +0.5 |
| RegionDINO object-only, gradient regions | 10pct | -0.2 / +1.4 / -0.2 | +0.3 | -0.2 / +0.8 / +1.2 | +0.6 |
| RegionDINO object-only, gradient-size random windows (control) | 1pct | +0.9 / -0.7 / -0.0 | +0.1 | +3.1 / +0.9 / -1.3 | +0.9 |
| RegionDINO object-only, gradient-size random windows (control) | 3pct | -0.3 / +0.1 / +0.1 | -0.0 | +0.3 / +1.8 / -0.9 | +0.4 |
| RegionDINO object-only, gradient-size random windows (control) | 10pct | +0.7 / -0.7 / -0.6 | -0.2 | +0.5 / +0.1 / +0.6 | +0.4 |
| SSL on FAIR-CSAR tiles: gradient regions | 1pct | -0.6 / -2.1 / -3.0 | -1.9 | +1.0 / -2.1 / -0.1 | -0.4 |
| SSL on FAIR-CSAR tiles: gradient regions | 3pct | +1.8 / -0.1 / -0.1 | +0.5 | +0.2 / -0.5 / -0.5 | -0.3 |
| SSL on FAIR-CSAR tiles: gradient regions | 10pct | +0.1 / +0.7 / -0.1 | +0.2 | +0.2 / +0.4 / +0.8 | +0.5 |
| SSL on FAIR-CSAR tiles: gradient-size random windows (control) | 1pct | -2.1 / +3.0 / -0.6 | +0.1 | -1.0 / +0.9 / -0.6 | -0.3 |
| SSL on FAIR-CSAR tiles: gradient-size random windows (control) | 3pct | -0.3 / +0.8 / +0.8 | +0.4 | -0.1 / +0.3 / +0.3 | +0.2 |
| SSL on FAIR-CSAR tiles: gradient-size random windows (control) | 10pct | -0.1 / +0.1 / +0.2 | +0.1 | +0.1 / +0.5 / +1.0 | +0.5 |
| SSL on ATRNet-STAR chips: DINO | 1pct | +2.2 / -2.6 / +2.3 | +0.6 | +2.2 / -2.6 / +2.3 | +0.6 |
| SSL on ATRNet-STAR chips: DINO | 3pct | -1.0 / +0.6 / +0.3 | -0.0 | -1.0 / +0.6 / +0.3 | -0.0 |
| SSL on ATRNet-STAR chips: DINO | 10pct | -0.4 / +0.3 / +1.5 | +0.4 | -0.4 / +0.3 / +1.5 | +0.4 |
| SSL on ATRNet-STAR chips: LeJEPA | 1pct | -0.9 / -3.6 / +0.6 | -1.3 | -0.9 / -3.6 / +0.6 | -1.3 |
| SSL on ATRNet-STAR chips: LeJEPA | 3pct | -1.3 / -1.2 / -0.6 | -1.0 | -1.3 / -1.2 / -0.6 | -1.0 |
| SSL on ATRNet-STAR chips: LeJEPA | 10pct | -0.6 / +0.0 / -0.0 | -0.2 | -0.6 / +0.0 / -0.0 | -0.2 |
| SSL on ATRNet-STAR chips: SparK | 1pct | +0.3 / -0.8 / +0.7 | +0.1 | +0.3 / -0.8 / +0.7 | +0.1 |
| SSL on ATRNet-STAR chips: SparK | 3pct | -1.9 / -1.3 / -1.8 | -1.7 | -1.9 / -1.3 / -1.8 | -1.7 |
| SSL on ATRNet-STAR chips: SparK | 10pct | -0.6 / -0.2 / +1.1 | +0.1 | -0.6 / -0.2 / +1.1 | +0.1 |
| SSL on ATRNet-STAR chips: DINO, RegionSSL engine | 1pct | +2.2 / -2.1 / -1.8 | -0.6 | +2.2 / -2.1 / -1.8 | -0.6 |
| SSL on ATRNet-STAR chips: DINO, RegionSSL engine | 3pct | -1.6 / +0.3 / -0.5 | -0.6 | -1.6 / +0.3 / -0.5 | -0.6 |
| SSL on ATRNet-STAR chips: DINO, RegionSSL engine | 10pct | +0.0 / -0.9 / +0.7 | -0.1 | +0.0 / -0.9 / +0.7 | -0.1 |
| SSL on ATRNet-STAR chips: RegionDINO object-only | 1pct | +0.9 / +1.7 / +2.2 | +1.6 | +3.1 / -0.3 / +0.3 | +1.0 |
| SSL on ATRNet-STAR chips: RegionDINO object-only | 3pct | +0.8 / -1.6 / -1.8 | -0.9 | -0.8 / -1.3 / -2.3 | -1.5 |
| SSL on ATRNet-STAR chips: RegionDINO object-only | 10pct | -0.2 / +1.3 / -0.1 | +0.3 | -0.2 / +0.4 / +0.6 | +0.3 |
| SSL on ATRNet-STAR chips: random windows (control) | 1pct | -0.2 / +0.7 / +1.6 | +0.7 | +2.0 / -1.4 / -0.2 | +0.1 |
| SSL on ATRNet-STAR chips: random windows (control) | 3pct | +0.3 / -0.5 / -0.3 | -0.2 | -1.3 / -0.2 / -0.8 | -0.8 |
| SSL on ATRNet-STAR chips: random windows (control) | 10pct | -0.4 / +1.2 / +0.9 | +0.5 | -0.4 / +0.2 / +1.6 | +0.5 |
| SSL on ATRNet-STAR chips: RegionDINO object-only, teacher (SARMAE) regions | 1pct | -2.3 / -2.4 / +0.9 | -1.3 | +0.8 / -2.7 / +1.2 | -0.2 |
| SSL on ATRNet-STAR chips: RegionDINO object-only, teacher (SARMAE) regions | 3pct | +0.5 / +1.2 / +2.6 | +1.4 | -0.3 / -0.0 / +0.3 | -0.0 |
| SSL on ATRNet-STAR chips: RegionDINO object-only, teacher (SARMAE) regions | 10pct | +0.6 / +0.3 / +0.8 | +0.6 | +0.4 / +0.7 / +1.3 | +0.8 |
| SSL on ATRNet-STAR chips: teacher-size random windows (control) | 1pct | +0.8 / +1.9 / +0.1 | +0.9 | +1.6 / -0.8 / +1.3 | +0.7 |
| SSL on ATRNet-STAR chips: teacher-size random windows (control) | 3pct | +0.1 / +0.4 / -1.9 | -0.4 | -0.2 / +0.4 / -1.6 | -0.5 |
| SSL on ATRNet-STAR chips: teacher-size random windows (control) | 10pct | -0.4 / -0.6 / -0.1 | -0.4 | -0.0 / +0.1 / +1.3 | +0.5 |
| SSL on ATRNet-STAR chips: RegionDINO object-only, gradient (DINOSAR content map) regions | 1pct | -0.8 / +1.6 / +0.5 | +0.4 | +2.3 / +1.3 / +0.9 | +1.5 |
| SSL on ATRNet-STAR chips: RegionDINO object-only, gradient (DINOSAR content map) regions | 3pct | -0.2 / +0.7 / +2.0 | +0.8 | -1.0 / -0.5 / -0.3 | -0.6 |
| SSL on ATRNet-STAR chips: RegionDINO object-only, gradient (DINOSAR content map) regions | 10pct | +0.3 / -0.5 / +0.6 | +0.2 | +0.1 / -0.0 / +1.2 | +0.4 |
| SSL on ATRNet-STAR chips: gradient-size random windows (control) | 1pct | -3.5 / -3.4 / -0.9 | -2.6 | -1.2 / -2.1 / -0.1 | -1.1 |
| SSL on ATRNet-STAR chips: gradient-size random windows (control) | 3pct | +0.6 / -0.3 / -0.1 | +0.0 | -0.4 / -0.9 / -0.5 | -0.6 |
| SSL on ATRNet-STAR chips: gradient-size random windows (control) | 10pct | -1.0 / +0.0 / -0.1 | -0.4 | -0.9 / -0.0 / +1.1 | +0.0 |
| SSL on FAIR-CSAR tiles: LeJEPA | 1pct | -0.5 / +0.6 / -0.3 | -0.1 | -0.5 / +0.6 / -0.3 | -0.1 |
| SSL on FAIR-CSAR tiles: LeJEPA | 3pct | +0.2 / +0.6 / -0.2 | +0.2 | +0.2 / +0.6 / -0.2 | +0.2 |
| SSL on FAIR-CSAR tiles: LeJEPA | 10pct | +0.2 / +0.5 / +0.3 | +0.3 | +0.2 / +0.5 / +0.3 | +0.3 |
| SSL on FAIR-CSAR tiles: SparK | 1pct | -0.1 / -3.9 / -0.3 | -1.4 | -0.1 / -3.9 / -0.3 | -1.4 |
| SSL on FAIR-CSAR tiles: SparK | 3pct | -1.5 / -1.5 / -1.3 | -1.4 | -1.5 / -1.5 / -1.3 | -1.4 |
| SSL on FAIR-CSAR tiles: SparK | 10pct | -0.2 / +0.3 / +1.1 | +0.4 | -0.2 / +0.3 / +1.1 | +0.4 |
| SSL on SARDet-100K scenes: published DINO, crops at random places | 1pct | +1.3 / +4.9 / -0.7 | +1.8 | +1.3 / +4.9 / -0.7 | +1.8 |
| SSL on SARDet-100K scenes: published DINO, crops at random places | 3pct | +1.2 / +1.7 / +0.6 | +1.1 | +1.2 / +1.7 / +0.6 | +1.1 |
| SSL on SARDet-100K scenes: published DINO, crops at random places | 10pct | +0.3 / +0.5 / +1.1 | +0.6 | +0.3 / +0.5 / +1.1 | +0.6 |
| SSL on SARDet-100K scenes: published DINO, crops at brightness-rule spots | 1pct | +1.7 / -2.1 / +2.0 | +0.6 | +3.0 / +2.8 / +1.3 | +2.4 |
| SSL on SARDet-100K scenes: published DINO, crops at brightness-rule spots | 3pct | -0.1 / -0.9 / -0.2 | -0.4 | +1.1 / +0.8 / +0.3 | +0.7 |
| SSL on SARDet-100K scenes: published DINO, crops at brightness-rule spots | 10pct | +0.2 / -0.3 / +0.1 | -0.0 | +0.5 / +0.2 / +1.2 | +0.6 |
| SSL on SARDet-100K scenes: published DINO, crops at SARMAE spots | 1pct | +1.2 / -4.7 / +1.2 | -0.7 | +2.5 / +0.2 / +0.5 | +1.1 |
| SSL on SARDet-100K scenes: published DINO, crops at SARMAE spots | 3pct | -0.2 / +0.6 / -0.4 | +0.0 | +1.0 / +2.3 / +0.1 | +1.1 |
| SSL on SARDet-100K scenes: published DINO, crops at SARMAE spots | 10pct | -0.4 / +0.0 / +0.1 | -0.1 | -0.2 / +0.5 / +1.2 | +0.5 |
| SSL on SARDet-100K scenes: published DINO, crops at DINOSAR-map spots | 1pct | +1.1 / -3.3 / +0.3 | -0.6 | +2.4 / +1.6 / -0.4 | +1.2 |
| SSL on SARDet-100K scenes: published DINO, crops at DINOSAR-map spots | 3pct | -2.0 / -0.6 / -1.3 | -1.3 | -0.8 / +1.1 / -0.8 | -0.2 |
| SSL on SARDet-100K scenes: published DINO, crops at DINOSAR-map spots | 10pct | -0.1 / -0.2 / -0.1 | -0.1 | +0.1 / +0.3 / +1.0 | +0.5 |
| SSL on FAIR-CSAR tiles: published DINO, crops at random places | 1pct | +1.8 / -2.0 / -0.5 | -0.2 | +1.8 / -2.0 / -0.5 | -0.2 |
| SSL on FAIR-CSAR tiles: published DINO, crops at random places | 3pct | +0.1 / +1.4 / -0.3 | +0.4 | +0.1 / +1.4 / -0.3 | +0.4 |
| SSL on FAIR-CSAR tiles: published DINO, crops at random places | 10pct | -0.4 / +0.7 / +1.0 | +0.4 | -0.4 / +0.7 / +1.0 | +0.4 |
| SSL on FAIR-CSAR tiles: published DINO, crops at brightness-rule spots | 1pct | -0.1 / +4.7 / -1.2 | +1.1 | +1.7 / +2.6 / -1.7 | +0.9 |
| SSL on FAIR-CSAR tiles: published DINO, crops at brightness-rule spots | 3pct | -0.9 / +0.6 / +0.6 | +0.1 | -0.8 / +1.9 / +0.2 | +0.4 |
| SSL on FAIR-CSAR tiles: published DINO, crops at brightness-rule spots | 10pct | -0.5 / -0.5 / +0.4 | -0.2 | -0.9 / +0.1 / +1.4 | +0.2 |
| SSL on FAIR-CSAR tiles: published DINO, crops at SARMAE spots | 1pct | -3.7 / +3.8 / +0.8 | +0.3 | -2.0 / +1.8 / +0.3 | +0.0 |
| SSL on FAIR-CSAR tiles: published DINO, crops at SARMAE spots | 3pct | -0.8 / -0.8 / +0.5 | -0.4 | -0.7 / +0.6 / +0.2 | +0.0 |
| SSL on FAIR-CSAR tiles: published DINO, crops at SARMAE spots | 10pct | +0.8 / -0.4 / -0.5 | -0.0 | +0.4 / +0.2 / +0.5 | +0.4 |
| SSL on FAIR-CSAR tiles: published DINO, crops at DINOSAR-map spots | 1pct | +0.2 / +0.3 / -0.4 | +0.0 | +2.0 / -1.7 / -0.9 | -0.2 |
| SSL on FAIR-CSAR tiles: published DINO, crops at DINOSAR-map spots | 3pct | -1.1 / -0.9 / +1.1 | -0.3 | -1.0 / +0.4 / +0.7 | +0.1 |
| SSL on FAIR-CSAR tiles: published DINO, crops at DINOSAR-map spots | 10pct | -0.7 / -0.6 / -0.2 | -0.5 | -1.1 / +0.0 / +0.8 | -0.1 |

## Per-class accuracy on test_clean, mean of splits (%)


1pct:

| method | ship | aircraft | car | tank | bridge | harbor |
|---|---|---|---|---|---|---|
| ImageNet start (no SSL) | 96.7 | 92.2 | 82.9 | 64.4 | 96.0 | 53.6 |
| DINO on scenes | 97.9 | 92.3 | 87.5 | 62.4 | 95.2 | 58.1 |
| LeJEPA on scenes | 97.8 | 93.8 | 88.9 | 47.1 | 97.3 | 62.7 |
| SparK on scenes | 96.5 | 94.0 | 86.1 | 73.2 | 93.9 | 50.4 |
| RegionDINO scene+object | 97.8 | 92.8 | 87.3 | 65.8 | 96.4 | 54.2 |
| RegionDINO scene+object, random windows (control) | 96.5 | 93.4 | 85.9 | 76.2 | 90.5 | 59.2 |
| RegionDINO object-only | 97.5 | 93.7 | 86.9 | 63.6 | 95.7 | 57.1 |
| RegionDINO object-only, random windows (control) | 97.5 | 93.1 | 82.9 | 58.9 | 96.1 | 54.5 |
| RegionDINO object-only, teacher regions | 97.0 | 92.2 | 83.7 | 66.8 | 95.3 | 57.2 |
| RegionDINO object-only, teacher-size random windows (control) | 96.6 | 94.8 | 82.0 | 61.8 | 95.6 | 51.7 |
| SSL on FAIR-CSAR tiles: DINO | 97.7 | 92.2 | 87.6 | 61.8 | 95.7 | 51.7 |
| SSL on FAIR-CSAR tiles: RegionDINO object-only | 97.5 | 93.2 | 85.2 | 69.6 | 94.3 | 55.1 |
| SSL on FAIR-CSAR tiles: random windows (control) | 97.2 | 94.5 | 87.2 | 62.4 | 95.5 | 54.8 |
| SSL on FAIR-CSAR tiles: teacher regions | 97.0 | 92.8 | 83.6 | 63.4 | 95.1 | 54.2 |
| SSL on FAIR-CSAR tiles: teacher-size random windows (control) | 95.8 | 93.1 | 85.8 | 64.2 | 95.8 | 54.1 |
| RegionDINO object-only, gradient regions | 97.4 | 94.3 | 89.3 | 61.0 | 96.1 | 52.5 |
| RegionDINO object-only, gradient-size random windows (control) | 97.6 | 92.1 | 86.0 | 65.2 | 95.5 | 54.6 |
| SSL on FAIR-CSAR tiles: gradient regions | 97.5 | 94.6 | 87.0 | 59.2 | 96.0 | 49.3 |
| SSL on FAIR-CSAR tiles: gradient-size random windows (control) | 97.1 | 92.8 | 84.6 | 59.7 | 97.0 | 53.1 |
| SSL on ATRNet-STAR chips: DINO | 96.3 | 94.7 | 85.1 | 65.4 | 95.3 | 52.9 |
| SSL on ATRNet-STAR chips: LeJEPA | 96.8 | 94.4 | 82.2 | 62.4 | 95.9 | 46.3 |
| SSL on ATRNet-STAR chips: SparK | 96.1 | 92.2 | 86.2 | 65.1 | 96.7 | 50.1 |
| SSL on ATRNet-STAR chips: DINO, RegionSSL engine | 97.4 | 93.7 | 86.3 | 55.6 | 96.3 | 53.2 |
| SSL on ATRNet-STAR chips: RegionDINO object-only | 96.1 | 94.0 | 87.2 | 65.7 | 94.6 | 54.5 |
| SSL on ATRNet-STAR chips: random windows (control) | 97.6 | 92.8 | 85.0 | 62.5 | 96.5 | 52.1 |
| SSL on ATRNet-STAR chips: RegionDINO object-only, teacher (SARMAE) regions | 96.9 | 93.0 | 84.9 | 66.1 | 94.7 | 48.7 |
| SSL on ATRNet-STAR chips: teacher-size random windows (control) | 96.3 | 94.0 | 83.3 | 66.6 | 95.1 | 54.6 |
| SSL on ATRNet-STAR chips: RegionDINO object-only, gradient (DINOSAR content map) regions | 96.8 | 94.9 | 85.5 | 67.8 | 95.4 | 54.3 |
| SSL on ATRNet-STAR chips: gradient-size random windows (control) | 97.6 | 95.7 | 80.8 | 59.2 | 96.9 | 48.9 |
| SSL on FAIR-CSAR tiles: LeJEPA | 97.0 | 93.0 | 81.7 | 62.6 | 95.8 | 55.3 |
| SSL on FAIR-CSAR tiles: SparK | 96.2 | 93.6 | 81.7 | 64.1 | 96.3 | 45.2 |
| SSL on SARDet-100K scenes: published DINO, crops at random places | 96.8 | 93.1 | 80.8 | 75.7 | 94.0 | 56.2 |
| SSL on SARDet-100K scenes: published DINO, crops at brightness-rule spots | 97.9 | 94.6 | 88.1 | 68.8 | 95.1 | 55.5 |
| SSL on SARDet-100K scenes: published DINO, crops at SARMAE spots | 97.0 | 93.8 | 81.3 | 67.2 | 94.3 | 58.8 |
| SSL on SARDet-100K scenes: published DINO, crops at DINOSAR-map spots | 96.1 | 95.6 | 87.1 | 62.7 | 96.6 | 54.8 |
| SSL on FAIR-CSAR tiles: published DINO, crops at random places | 97.4 | 93.9 | 83.8 | 58.2 | 96.7 | 54.4 |
| SSL on FAIR-CSAR tiles: published DINO, crops at brightness-rule spots | 96.4 | 94.2 | 88.7 | 60.5 | 96.3 | 55.0 |
| SSL on FAIR-CSAR tiles: published DINO, crops at SARMAE spots | 95.4 | 94.8 | 84.2 | 68.2 | 92.5 | 51.0 |
| SSL on FAIR-CSAR tiles: published DINO, crops at DINOSAR-map spots | 97.1 | 93.1 | 87.1 | 60.0 | 96.0 | 51.3 |

3pct:

| method | ship | aircraft | car | tank | bridge | harbor |
|---|---|---|---|---|---|---|
| ImageNet start (no SSL) | 98.4 | 97.5 | 96.1 | 88.3 | 97.0 | 71.3 |
| DINO on scenes | 99.0 | 97.4 | 97.0 | 86.6 | 94.8 | 77.8 |
| LeJEPA on scenes | 98.8 | 98.2 | 96.7 | 80.8 | 96.1 | 74.9 |
| SparK on scenes | 98.3 | 97.1 | 93.7 | 88.2 | 97.2 | 68.9 |
| RegionDINO scene+object | 98.5 | 97.7 | 97.3 | 84.0 | 95.5 | 75.7 |
| RegionDINO scene+object, random windows (control) | 98.3 | 97.4 | 94.1 | 89.1 | 95.4 | 73.2 |
| RegionDINO object-only | 98.6 | 97.3 | 96.8 | 89.4 | 96.6 | 72.5 |
| RegionDINO object-only, random windows (control) | 98.6 | 97.8 | 97.0 | 91.1 | 94.3 | 73.8 |
| RegionDINO object-only, teacher regions | 98.8 | 97.4 | 96.1 | 87.0 | 95.7 | 73.4 |
| RegionDINO object-only, teacher-size random windows (control) | 98.1 | 97.4 | 94.3 | 85.8 | 96.6 | 69.3 |
| SSL on FAIR-CSAR tiles: DINO | 98.3 | 97.6 | 95.2 | 91.4 | 93.6 | 80.6 |
| SSL on FAIR-CSAR tiles: RegionDINO object-only | 98.0 | 96.7 | 90.7 | 88.5 | 94.4 | 75.5 |
| SSL on FAIR-CSAR tiles: random windows (control) | 98.6 | 96.9 | 95.1 | 87.3 | 96.5 | 74.9 |
| SSL on FAIR-CSAR tiles: teacher regions | 98.3 | 97.2 | 94.6 | 88.3 | 96.7 | 71.0 |
| SSL on FAIR-CSAR tiles: teacher-size random windows (control) | 98.2 | 97.3 | 96.2 | 91.5 | 96.5 | 70.7 |
| RegionDINO object-only, gradient regions | 98.7 | 98.0 | 96.6 | 87.6 | 95.6 | 74.7 |
| RegionDINO object-only, gradient-size random windows (control) | 98.7 | 98.0 | 95.4 | 85.0 | 94.1 | 79.9 |
| SSL on FAIR-CSAR tiles: gradient regions | 98.2 | 97.0 | 93.9 | 87.0 | 97.2 | 73.8 |
| SSL on FAIR-CSAR tiles: gradient-size random windows (control) | 98.6 | 96.6 | 94.6 | 88.6 | 95.9 | 75.3 |
| SSL on ATRNet-STAR chips: DINO | 97.8 | 96.9 | 95.1 | 89.6 | 96.1 | 72.9 |
| SSL on ATRNet-STAR chips: LeJEPA | 97.7 | 96.5 | 94.0 | 91.5 | 94.3 | 68.4 |
| SSL on ATRNet-STAR chips: SparK | 98.1 | 97.3 | 92.3 | 91.9 | 94.8 | 64.0 |
| SSL on ATRNet-STAR chips: DINO, RegionSSL engine | 98.1 | 96.5 | 93.9 | 90.6 | 96.0 | 70.0 |
| SSL on ATRNet-STAR chips: RegionDINO object-only | 98.1 | 97.4 | 94.8 | 80.7 | 97.2 | 71.6 |
| SSL on ATRNet-STAR chips: random windows (control) | 98.4 | 96.5 | 95.2 | 87.7 | 97.2 | 69.0 |
| SSL on ATRNet-STAR chips: RegionDINO object-only, teacher (SARMAE) regions | 98.4 | 97.5 | 95.6 | 88.9 | 96.8 | 71.2 |
| SSL on ATRNet-STAR chips: teacher-size random windows (control) | 98.1 | 97.5 | 94.4 | 88.6 | 97.1 | 70.2 |
| SSL on ATRNet-STAR chips: RegionDINO object-only, gradient (DINOSAR content map) regions | 98.4 | 97.9 | 95.0 | 87.5 | 97.2 | 68.7 |
| SSL on ATRNet-STAR chips: gradient-size random windows (control) | 97.5 | 97.4 | 95.0 | 87.0 | 97.4 | 70.7 |
| SSL on FAIR-CSAR tiles: LeJEPA | 98.4 | 97.4 | 95.9 | 88.3 | 96.7 | 72.9 |
| SSL on FAIR-CSAR tiles: SparK | 97.8 | 96.5 | 94.1 | 88.9 | 96.7 | 65.9 |
| SSL on SARDet-100K scenes: published DINO, crops at random places | 98.5 | 97.9 | 96.6 | 91.4 | 95.5 | 75.3 |
| SSL on SARDet-100K scenes: published DINO, crops at brightness-rule spots | 98.6 | 97.4 | 96.9 | 89.0 | 96.7 | 74.4 |
| SSL on SARDet-100K scenes: published DINO, crops at SARMAE spots | 98.6 | 97.8 | 95.2 | 93.6 | 95.7 | 74.5 |
| SSL on SARDet-100K scenes: published DINO, crops at DINOSAR-map spots | 98.8 | 97.9 | 93.7 | 88.7 | 97.2 | 71.3 |
| SSL on FAIR-CSAR tiles: published DINO, crops at random places | 98.5 | 96.6 | 96.7 | 90.8 | 96.0 | 72.1 |
| SSL on FAIR-CSAR tiles: published DINO, crops at brightness-rule spots | 98.7 | 97.1 | 97.3 | 90.2 | 95.8 | 72.0 |
| SSL on FAIR-CSAR tiles: published DINO, crops at SARMAE spots | 98.3 | 97.2 | 95.9 | 89.6 | 96.4 | 71.1 |
| SSL on FAIR-CSAR tiles: published DINO, crops at DINOSAR-map spots | 98.4 | 96.2 | 94.9 | 90.1 | 95.8 | 73.5 |

10pct:

| method | ship | aircraft | car | tank | bridge | harbor |
|---|---|---|---|---|---|---|
| ImageNet start (no SSL) | 98.8 | 99.2 | 99.0 | 97.3 | 97.4 | 87.3 |
| DINO on scenes | 99.6 | 99.9 | 99.5 | 96.1 | 97.7 | 89.0 |
| LeJEPA on scenes | 99.7 | 99.7 | 99.8 | 94.2 | 98.2 | 87.3 |
| SparK on scenes | 99.3 | 99.5 | 99.2 | 96.2 | 97.9 | 88.1 |
| RegionDINO scene+object | 99.6 | 99.4 | 99.9 | 95.2 | 98.1 | 90.3 |
| RegionDINO scene+object, random windows (control) | 99.6 | 99.8 | 99.7 | 96.0 | 98.2 | 90.1 |
| RegionDINO object-only | 99.1 | 99.8 | 99.6 | 95.8 | 97.9 | 88.4 |
| RegionDINO object-only, random windows (control) | 99.6 | 99.8 | 99.8 | 95.5 | 98.3 | 90.5 |
| RegionDINO object-only, teacher regions | 99.2 | 99.8 | 99.8 | 97.3 | 98.4 | 88.7 |
| RegionDINO object-only, teacher-size random windows (control) | 99.6 | 99.5 | 99.9 | 95.6 | 98.1 | 88.1 |
| SSL on FAIR-CSAR tiles: DINO | 99.4 | 99.4 | 99.4 | 97.0 | 98.0 | 90.2 |
| SSL on FAIR-CSAR tiles: RegionDINO object-only | 99.4 | 99.6 | 99.6 | 96.8 | 98.1 | 87.0 |
| SSL on FAIR-CSAR tiles: random windows (control) | 99.1 | 99.5 | 99.6 | 96.7 | 97.9 | 87.6 |
| SSL on FAIR-CSAR tiles: teacher regions | 99.2 | 99.6 | 98.9 | 96.3 | 97.9 | 90.2 |
| SSL on FAIR-CSAR tiles: teacher-size random windows (control) | 99.3 | 99.4 | 99.7 | 96.2 | 98.3 | 88.0 |
| RegionDINO object-only, gradient regions | 99.5 | 99.8 | 99.8 | 96.9 | 97.9 | 88.6 |
| RegionDINO object-only, gradient-size random windows (control) | 99.4 | 99.9 | 99.6 | 95.9 | 97.9 | 88.7 |
| SSL on FAIR-CSAR tiles: gradient regions | 99.4 | 99.4 | 99.6 | 96.4 | 98.2 | 88.8 |
| SSL on FAIR-CSAR tiles: gradient-size random windows (control) | 99.3 | 99.9 | 99.6 | 96.2 | 97.8 | 89.4 |
| SSL on ATRNet-STAR chips: DINO | 99.5 | 99.6 | 99.4 | 96.5 | 98.1 | 88.7 |
| SSL on ATRNet-STAR chips: LeJEPA | 99.3 | 99.0 | 99.5 | 96.2 | 98.2 | 85.5 |
| SSL on ATRNet-STAR chips: SparK | 99.0 | 99.6 | 98.8 | 96.6 | 97.8 | 87.8 |
| SSL on ATRNet-STAR chips: DINO, RegionSSL engine | 99.4 | 99.0 | 99.5 | 96.1 | 98.0 | 86.5 |
| SSL on ATRNet-STAR chips: RegionDINO object-only | 99.4 | 99.1 | 99.8 | 96.2 | 98.2 | 87.8 |
| SSL on ATRNet-STAR chips: random windows (control) | 99.3 | 99.3 | 99.5 | 97.1 | 96.9 | 89.8 |
| SSL on ATRNet-STAR chips: RegionDINO object-only, teacher (SARMAE) regions | 99.3 | 99.7 | 99.7 | 96.2 | 98.4 | 90.5 |
| SSL on ATRNet-STAR chips: teacher-size random windows (control) | 99.2 | 99.5 | 99.8 | 95.8 | 98.4 | 89.1 |
| SSL on ATRNet-STAR chips: RegionDINO object-only, gradient (DINOSAR content map) regions | 99.5 | 99.6 | 99.5 | 96.8 | 97.6 | 88.5 |
| SSL on ATRNet-STAR chips: gradient-size random windows (control) | 99.2 | 99.6 | 99.7 | 95.7 | 98.1 | 87.0 |
| SSL on FAIR-CSAR tiles: LeJEPA | 99.1 | 99.8 | 99.6 | 96.7 | 97.3 | 88.6 |
| SSL on FAIR-CSAR tiles: SparK | 99.2 | 99.4 | 99.6 | 96.1 | 98.1 | 89.0 |
| SSL on SARDet-100K scenes: published DINO, crops at random places | 99.4 | 99.7 | 99.3 | 96.7 | 98.4 | 89.3 |
| SSL on SARDet-100K scenes: published DINO, crops at brightness-rule spots | 99.4 | 99.7 | 99.8 | 95.9 | 98.3 | 89.6 |
| SSL on SARDet-100K scenes: published DINO, crops at SARMAE spots | 99.5 | 99.7 | 99.6 | 96.3 | 98.0 | 89.1 |
| SSL on SARDet-100K scenes: published DINO, crops at DINOSAR-map spots | 99.4 | 99.8 | 99.5 | 96.5 | 98.0 | 88.7 |
| SSL on FAIR-CSAR tiles: published DINO, crops at random places | 99.2 | 99.6 | 99.9 | 96.1 | 98.5 | 88.2 |
| SSL on FAIR-CSAR tiles: published DINO, crops at brightness-rule spots | 98.1 | 99.7 | 99.3 | 96.1 | 97.6 | 89.4 |
| SSL on FAIR-CSAR tiles: published DINO, crops at SARMAE spots | 99.3 | 99.7 | 99.6 | 96.1 | 98.3 | 88.3 |
| SSL on FAIR-CSAR tiles: published DINO, crops at DINOSAR-map spots | 99.0 | 99.8 | 99.3 | 94.5 | 98.3 | 87.7 |

## Per-source accuracy on test_clean, mean of splits (%)


1pct:

| method | AIR_SARShip | HRSID | MSAR | OGSOD | SADD | SAR-AIRcraft | SIVED | SSDD | Shipdataset |
|---|---|---|---|---|---|---|---|---|---|
| ImageNet start (no SSL) | 80.2 | 93.2 | 88.3 | 82.5 | 97.5 | 95.3 | 82.9 | 92.8 | 99.2 |
| DINO on scenes | 89.3 | 95.8 | 89.3 | 81.6 | 97.3 | 94.9 | 87.5 | 93.1 | 99.7 |
| LeJEPA on scenes | 90.6 | 95.7 | 88.9 | 77.9 | 97.1 | 96.6 | 88.9 | 93.6 | 99.6 |
| SparK on scenes | 81.1 | 93.6 | 88.7 | 83.7 | 96.0 | 97.2 | 86.1 | 88.0 | 99.1 |
| RegionDINO scene+object | 90.0 | 95.2 | 89.7 | 83.3 | 97.4 | 95.5 | 87.3 | 91.1 | 99.6 |
| RegionDINO scene+object, random windows (control) | 87.1 | 91.9 | 89.1 | 83.6 | 96.6 | 96.1 | 85.9 | 90.0 | 99.4 |
| RegionDINO object-only | 89.2 | 94.2 | 90.4 | 82.2 | 97.1 | 96.3 | 86.9 | 91.3 | 99.7 |
| RegionDINO object-only, random windows (control) | 81.1 | 95.2 | 88.5 | 80.7 | 98.2 | 96.2 | 82.9 | 92.6 | 99.6 |
| RegionDINO object-only, teacher regions | 73.0 | 94.7 | 89.5 | 82.8 | 94.8 | 95.2 | 83.7 | 92.4 | 99.4 |
| RegionDINO object-only, teacher-size random windows (control) | 79.0 | 93.2 | 88.2 | 80.9 | 96.9 | 98.3 | 82.0 | 89.3 | 99.5 |
| SSL on FAIR-CSAR tiles: DINO | 86.5 | 95.3 | 89.1 | 81.0 | 97.0 | 95.3 | 87.6 | 93.3 | 99.5 |
| SSL on FAIR-CSAR tiles: RegionDINO object-only | 83.2 | 95.2 | 88.2 | 83.3 | 95.8 | 96.7 | 85.2 | 94.2 | 99.4 |
| SSL on FAIR-CSAR tiles: random windows (control) | 79.3 | 95.2 | 88.7 | 81.3 | 97.4 | 97.9 | 87.2 | 90.6 | 99.2 |
| SSL on FAIR-CSAR tiles: teacher regions | 82.4 | 93.4 | 90.2 | 81.4 | 96.5 | 95.2 | 83.6 | 92.1 | 99.5 |
| SSL on FAIR-CSAR tiles: teacher-size random windows (control) | 71.1 | 92.1 | 89.6 | 82.1 | 97.5 | 95.6 | 85.8 | 83.3 | 99.3 |
| RegionDINO object-only, gradient regions | 85.3 | 94.2 | 89.6 | 81.2 | 95.8 | 97.5 | 89.3 | 92.3 | 99.6 |
| RegionDINO object-only, gradient-size random windows (control) | 86.9 | 95.0 | 88.3 | 82.6 | 97.8 | 95.3 | 86.0 | 91.0 | 99.6 |
| SSL on FAIR-CSAR tiles: gradient regions | 82.4 | 94.9 | 90.0 | 80.5 | 97.2 | 97.2 | 87.0 | 90.8 | 99.6 |
| SSL on FAIR-CSAR tiles: gradient-size random windows (control) | 82.3 | 94.2 | 89.9 | 81.2 | 98.3 | 95.3 | 84.6 | 91.1 | 99.4 |
| SSL on ATRNet-STAR chips: DINO | 77.6 | 92.3 | 90.8 | 81.5 | 96.4 | 97.5 | 85.1 | 92.9 | 99.1 |
| SSL on ATRNet-STAR chips: LeJEPA | 78.4 | 93.5 | 90.7 | 80.5 | 89.0 | 97.6 | 82.2 | 94.9 | 99.3 |
| SSL on ATRNet-STAR chips: SparK | 60.3 | 93.5 | 88.1 | 82.6 | 95.8 | 95.7 | 86.2 | 89.2 | 99.3 |
| SSL on ATRNet-STAR chips: DINO, RegionSSL engine | 80.7 | 94.6 | 90.2 | 79.0 | 96.2 | 96.6 | 86.3 | 94.3 | 99.6 |
| SSL on ATRNet-STAR chips: RegionDINO object-only | 74.3 | 92.7 | 90.3 | 81.7 | 95.6 | 96.7 | 87.2 | 87.2 | 99.0 |
| SSL on ATRNet-STAR chips: random windows (control) | 82.8 | 95.4 | 88.7 | 81.7 | 97.2 | 96.2 | 85.0 | 92.6 | 99.6 |
| SSL on ATRNet-STAR chips: RegionDINO object-only, teacher (SARMAE) regions | 77.4 | 93.7 | 91.8 | 81.3 | 96.7 | 95.0 | 84.9 | 93.6 | 99.4 |
| SSL on ATRNet-STAR chips: teacher-size random windows (control) | 68.9 | 93.1 | 90.1 | 82.8 | 97.2 | 96.5 | 83.3 | 89.1 | 99.3 |
| SSL on ATRNet-STAR chips: RegionDINO object-only, gradient (DINOSAR content map) regions | 73.7 | 94.1 | 89.5 | 83.3 | 95.6 | 98.0 | 85.5 | 90.6 | 99.3 |
| SSL on ATRNet-STAR chips: gradient-size random windows (control) | 86.5 | 95.5 | 91.3 | 80.5 | 96.9 | 98.1 | 80.8 | 91.4 | 99.5 |
| SSL on FAIR-CSAR tiles: LeJEPA | 81.2 | 93.2 | 90.9 | 81.7 | 97.4 | 95.0 | 81.7 | 93.8 | 99.6 |
| SSL on FAIR-CSAR tiles: SparK | 70.8 | 92.4 | 90.4 | 81.9 | 94.9 | 96.0 | 81.7 | 93.1 | 99.3 |
| SSL on SARDet-100K scenes: published DINO, crops at random places | 85.7 | 93.0 | 89.5 | 85.3 | 97.3 | 95.9 | 80.8 | 92.9 | 99.2 |
| SSL on SARDet-100K scenes: published DINO, crops at brightness-rule spots | 88.2 | 95.7 | 89.4 | 83.6 | 96.8 | 97.7 | 88.1 | 92.6 | 99.6 |
| SSL on SARDet-100K scenes: published DINO, crops at SARMAE spots | 86.7 | 93.4 | 89.6 | 82.9 | 97.6 | 96.3 | 81.3 | 88.4 | 99.5 |
| SSL on SARDet-100K scenes: published DINO, crops at DINOSAR-map spots | 79.3 | 91.7 | 88.9 | 82.1 | 96.8 | 99.0 | 87.1 | 86.9 | 99.5 |
| SSL on FAIR-CSAR tiles: published DINO, crops at random places | 79.5 | 94.9 | 89.3 | 80.8 | 98.5 | 96.7 | 83.8 | 92.7 | 99.5 |
| SSL on FAIR-CSAR tiles: published DINO, crops at brightness-rule spots | 66.7 | 94.2 | 89.6 | 81.4 | 96.6 | 96.6 | 88.7 | 89.0 | 99.4 |
| SSL on FAIR-CSAR tiles: published DINO, crops at SARMAE spots | 76.9 | 91.1 | 88.5 | 81.7 | 96.6 | 97.4 | 84.2 | 83.1 | 98.8 |
| SSL on FAIR-CSAR tiles: published DINO, crops at DINOSAR-map spots | 77.8 | 94.1 | 90.0 | 80.4 | 97.6 | 95.8 | 87.1 | 92.2 | 99.5 |

3pct:

| method | AIR_SARShip | HRSID | MSAR | OGSOD | SADD | SAR-AIRcraft | SIVED | SSDD | Shipdataset |
|---|---|---|---|---|---|---|---|---|---|
| ImageNet start (no SSL) | 90.4 | 96.6 | 93.1 | 92.3 | 98.9 | 99.9 | 96.1 | 92.7 | 99.8 |
| DINO on scenes | 94.7 | 98.2 | 93.6 | 90.6 | 99.1 | 99.5 | 97.0 | 97.0 | 99.8 |
| LeJEPA on scenes | 94.8 | 97.6 | 94.8 | 89.0 | 99.1 | 99.8 | 96.7 | 96.9 | 99.8 |
| SparK on scenes | 89.0 | 96.5 | 93.2 | 91.8 | 99.0 | 99.6 | 93.7 | 94.1 | 99.7 |
| RegionDINO scene+object | 90.8 | 97.1 | 93.7 | 89.9 | 98.9 | 99.8 | 97.3 | 95.7 | 99.7 |
| RegionDINO scene+object, random windows (control) | 90.1 | 96.7 | 92.7 | 91.6 | 99.1 | 99.9 | 94.1 | 95.2 | 99.7 |
| RegionDINO object-only | 93.2 | 97.0 | 93.2 | 92.3 | 99.1 | 99.9 | 96.8 | 94.9 | 99.8 |
| RegionDINO object-only, random windows (control) | 91.0 | 97.2 | 94.0 | 91.5 | 99.2 | 99.8 | 97.0 | 94.7 | 99.8 |
| RegionDINO object-only, teacher regions | 91.1 | 97.6 | 92.9 | 91.0 | 99.3 | 99.9 | 96.1 | 96.4 | 99.9 |
| RegionDINO object-only, teacher-size random windows (control) | 89.9 | 97.0 | 92.8 | 90.6 | 99.1 | 99.7 | 94.3 | 90.2 | 99.5 |
| SSL on FAIR-CSAR tiles: DINO | 86.9 | 96.8 | 94.1 | 91.7 | 99.2 | 99.5 | 95.2 | 94.3 | 99.8 |
| SSL on FAIR-CSAR tiles: RegionDINO object-only | 80.7 | 96.4 | 93.9 | 90.5 | 97.8 | 98.8 | 90.7 | 92.3 | 99.8 |
| SSL on FAIR-CSAR tiles: random windows (control) | 88.9 | 97.5 | 92.4 | 91.6 | 98.5 | 99.7 | 95.1 | 95.0 | 99.8 |
| SSL on FAIR-CSAR tiles: teacher regions | 86.5 | 96.9 | 94.1 | 91.8 | 98.1 | 99.2 | 94.6 | 93.9 | 99.7 |
| SSL on FAIR-CSAR tiles: teacher-size random windows (control) | 87.7 | 96.5 | 93.2 | 92.7 | 98.7 | 99.8 | 96.2 | 91.2 | 99.8 |
| RegionDINO object-only, gradient regions | 91.4 | 97.4 | 94.7 | 91.1 | 99.1 | 99.8 | 96.6 | 95.5 | 99.8 |
| RegionDINO object-only, gradient-size random windows (control) | 92.7 | 97.6 | 93.8 | 90.1 | 99.1 | 99.8 | 95.4 | 92.9 | 99.8 |
| SSL on FAIR-CSAR tiles: gradient regions | 86.7 | 96.5 | 92.7 | 91.8 | 99.1 | 99.7 | 93.9 | 92.9 | 99.7 |
| SSL on FAIR-CSAR tiles: gradient-size random windows (control) | 88.6 | 97.3 | 92.4 | 91.7 | 98.3 | 99.4 | 94.6 | 94.9 | 99.8 |
| SSL on ATRNet-STAR chips: DINO | 87.6 | 95.5 | 93.9 | 92.0 | 98.9 | 98.8 | 95.1 | 89.7 | 99.6 |
| SSL on ATRNet-STAR chips: LeJEPA | 83.5 | 95.5 | 92.5 | 91.0 | 95.9 | 99.4 | 94.0 | 94.2 | 99.6 |
| SSL on ATRNet-STAR chips: SparK | 87.1 | 96.2 | 93.7 | 91.3 | 97.8 | 99.6 | 92.3 | 93.7 | 99.6 |
| SSL on ATRNet-STAR chips: DINO, RegionSSL engine | 88.1 | 96.2 | 92.5 | 92.0 | 97.8 | 99.3 | 93.9 | 92.8 | 99.6 |
| SSL on ATRNet-STAR chips: RegionDINO object-only | 87.1 | 96.0 | 93.3 | 89.4 | 98.9 | 99.9 | 94.8 | 94.9 | 99.7 |
| SSL on ATRNet-STAR chips: random windows (control) | 85.0 | 97.1 | 91.9 | 91.9 | 98.8 | 99.5 | 95.2 | 95.7 | 99.7 |
| SSL on ATRNet-STAR chips: RegionDINO object-only, teacher (SARMAE) regions | 89.0 | 96.5 | 93.8 | 92.1 | 98.7 | 99.8 | 95.6 | 94.7 | 99.7 |
| SSL on ATRNet-STAR chips: teacher-size random windows (control) | 87.0 | 95.9 | 95.0 | 92.2 | 98.2 | 99.0 | 94.4 | 92.1 | 99.8 |
| SSL on ATRNet-STAR chips: RegionDINO object-only, gradient (DINOSAR content map) regions | 89.3 | 96.9 | 94.1 | 91.7 | 99.1 | 99.9 | 95.0 | 93.7 | 99.8 |
| SSL on ATRNet-STAR chips: gradient-size random windows (control) | 85.0 | 94.9 | 93.3 | 91.7 | 98.5 | 99.7 | 95.0 | 90.6 | 99.6 |
| SSL on FAIR-CSAR tiles: LeJEPA | 91.5 | 96.3 | 94.6 | 91.8 | 98.2 | 99.4 | 95.9 | 96.3 | 99.8 |
| SSL on FAIR-CSAR tiles: SparK | 81.2 | 95.9 | 92.8 | 91.8 | 98.3 | 99.0 | 94.1 | 92.3 | 99.7 |
| SSL on SARDet-100K scenes: published DINO, crops at random places | 96.7 | 96.8 | 94.5 | 92.7 | 98.6 | 99.6 | 96.6 | 91.9 | 99.7 |
| SSL on SARDet-100K scenes: published DINO, crops at brightness-rule spots | 90.6 | 97.3 | 93.1 | 92.4 | 99.1 | 99.9 | 96.9 | 94.7 | 99.8 |
| SSL on SARDet-100K scenes: published DINO, crops at SARMAE spots | 91.5 | 96.9 | 94.5 | 93.3 | 98.9 | 99.7 | 95.2 | 96.4 | 99.9 |
| SSL on SARDet-100K scenes: published DINO, crops at DINOSAR-map spots | 95.4 | 97.7 | 94.1 | 92.5 | 99.0 | 99.8 | 93.7 | 92.3 | 99.8 |
| SSL on FAIR-CSAR tiles: published DINO, crops at random places | 89.3 | 97.1 | 92.1 | 92.4 | 99.0 | 99.4 | 96.7 | 94.7 | 99.8 |
| SSL on FAIR-CSAR tiles: published DINO, crops at brightness-rule spots | 90.6 | 97.6 | 93.9 | 91.9 | 97.0 | 99.5 | 97.3 | 94.5 | 99.8 |
| SSL on FAIR-CSAR tiles: published DINO, crops at SARMAE spots | 84.3 | 96.7 | 94.2 | 92.2 | 98.9 | 99.2 | 95.9 | 93.7 | 99.8 |
| SSL on FAIR-CSAR tiles: published DINO, crops at DINOSAR-map spots | 93.5 | 96.8 | 91.7 | 92.1 | 98.2 | 99.1 | 94.9 | 93.3 | 99.7 |

10pct:

| method | AIR_SARShip | HRSID | MSAR | OGSOD | SADD | SAR-AIRcraft | SIVED | SSDD | Shipdataset |
|---|---|---|---|---|---|---|---|---|---|
| ImageNet start (no SSL) | 98.7 | 97.1 | 98.5 | 96.5 | 99.3 | 99.5 | 99.0 | 94.4 | 99.7 |
| DINO on scenes | 99.3 | 99.1 | 99.3 | 96.4 | 99.5 | 99.9 | 99.5 | 99.0 | 99.9 |
| LeJEPA on scenes | 98.9 | 99.4 | 98.9 | 95.9 | 99.4 | 99.9 | 99.8 | 99.1 | 100.0 |
| SparK on scenes | 97.6 | 98.2 | 99.1 | 96.5 | 99.3 | 99.6 | 99.2 | 97.9 | 99.9 |
| RegionDINO scene+object | 98.9 | 99.0 | 98.2 | 96.5 | 99.4 | 99.9 | 99.9 | 98.4 | 99.9 |
| RegionDINO scene+object, random windows (control) | 98.9 | 99.3 | 99.1 | 96.7 | 99.6 | 99.9 | 99.7 | 99.1 | 99.9 |
| RegionDINO object-only | 98.6 | 97.7 | 99.1 | 96.4 | 99.4 | 99.9 | 99.6 | 96.7 | 99.9 |
| RegionDINO object-only, random windows (control) | 98.6 | 98.9 | 99.2 | 96.7 | 99.4 | 99.9 | 99.8 | 98.4 | 99.9 |
| RegionDINO object-only, teacher regions | 98.5 | 97.9 | 99.2 | 97.3 | 99.4 | 99.9 | 99.8 | 97.6 | 99.9 |
| RegionDINO object-only, teacher-size random windows (control) | 98.2 | 99.4 | 98.5 | 96.5 | 99.6 | 99.9 | 99.9 | 98.5 | 99.9 |
| SSL on FAIR-CSAR tiles: DINO | 99.2 | 98.7 | 99.2 | 97.0 | 99.5 | 99.4 | 99.4 | 98.1 | 99.9 |
| SSL on FAIR-CSAR tiles: RegionDINO object-only | 98.5 | 98.7 | 98.9 | 96.7 | 99.2 | 99.8 | 99.6 | 97.0 | 99.8 |
| SSL on FAIR-CSAR tiles: random windows (control) | 98.1 | 97.4 | 98.5 | 96.6 | 99.4 | 99.9 | 99.6 | 98.1 | 99.9 |
| SSL on FAIR-CSAR tiles: teacher regions | 99.0 | 97.8 | 98.7 | 96.8 | 99.3 | 99.9 | 98.9 | 98.6 | 99.8 |
| SSL on FAIR-CSAR tiles: teacher-size random windows (control) | 98.6 | 98.3 | 98.4 | 96.7 | 99.4 | 99.9 | 99.7 | 97.8 | 99.9 |
| RegionDINO object-only, gradient regions | 99.2 | 98.8 | 99.2 | 96.8 | 99.3 | 99.9 | 99.8 | 98.9 | 99.9 |
| RegionDINO object-only, gradient-size random windows (control) | 97.8 | 98.5 | 99.1 | 96.5 | 99.6 | 100.0 | 99.6 | 98.5 | 99.9 |
| SSL on FAIR-CSAR tiles: gradient regions | 99.3 | 98.4 | 98.5 | 96.8 | 99.3 | 99.8 | 99.6 | 97.8 | 99.9 |
| SSL on FAIR-CSAR tiles: gradient-size random windows (control) | 99.0 | 98.2 | 99.3 | 96.5 | 99.3 | 100.0 | 99.6 | 97.5 | 99.9 |
| SSL on ATRNet-STAR chips: DINO | 99.0 | 98.6 | 98.9 | 96.7 | 99.1 | 99.9 | 99.4 | 98.5 | 99.9 |
| SSL on ATRNet-STAR chips: LeJEPA | 98.8 | 98.3 | 98.0 | 96.4 | 99.1 | 99.7 | 99.5 | 99.0 | 99.9 |
| SSL on ATRNet-STAR chips: SparK | 97.9 | 97.3 | 99.2 | 96.5 | 99.3 | 99.7 | 98.8 | 99.3 | 99.8 |
| SSL on ATRNet-STAR chips: DINO, RegionSSL engine | 98.1 | 98.5 | 97.8 | 96.4 | 99.2 | 99.9 | 99.5 | 97.6 | 99.9 |
| SSL on ATRNet-STAR chips: RegionDINO object-only | 98.2 | 98.5 | 98.1 | 96.7 | 98.9 | 99.7 | 99.8 | 98.5 | 99.9 |
| SSL on ATRNet-STAR chips: random windows (control) | 96.6 | 98.7 | 98.1 | 96.3 | 99.2 | 99.8 | 99.5 | 98.8 | 99.9 |
| SSL on ATRNet-STAR chips: RegionDINO object-only, teacher (SARMAE) regions | 99.1 | 98.3 | 99.3 | 97.0 | 99.5 | 99.7 | 99.7 | 97.0 | 99.9 |
| SSL on ATRNet-STAR chips: teacher-size random windows (control) | 98.5 | 98.0 | 98.8 | 96.7 | 99.4 | 99.8 | 99.8 | 97.0 | 99.9 |
| SSL on ATRNet-STAR chips: RegionDINO object-only, gradient (DINOSAR content map) regions | 99.0 | 98.9 | 99.0 | 96.5 | 99.1 | 99.9 | 99.5 | 97.5 | 99.9 |
| SSL on ATRNet-STAR chips: gradient-size random windows (control) | 97.5 | 97.8 | 99.1 | 96.5 | 99.3 | 99.7 | 99.7 | 97.1 | 99.9 |
| SSL on FAIR-CSAR tiles: LeJEPA | 98.9 | 97.6 | 99.3 | 96.3 | 99.5 | 99.8 | 99.6 | 98.0 | 99.9 |
| SSL on FAIR-CSAR tiles: SparK | 98.1 | 97.7 | 99.2 | 96.6 | 99.0 | 99.6 | 99.6 | 98.6 | 99.9 |
| SSL on SARDet-100K scenes: published DINO, crops at random places | 98.7 | 98.4 | 99.0 | 97.1 | 99.5 | 99.9 | 99.3 | 98.5 | 99.9 |
| SSL on SARDet-100K scenes: published DINO, crops at brightness-rule spots | 98.7 | 98.7 | 99.0 | 96.8 | 99.5 | 99.9 | 99.8 | 97.1 | 99.9 |
| SSL on SARDet-100K scenes: published DINO, crops at SARMAE spots | 99.2 | 98.6 | 99.0 | 96.7 | 99.5 | 99.9 | 99.6 | 98.5 | 99.9 |
| SSL on SARDet-100K scenes: published DINO, crops at DINOSAR-map spots | 98.9 | 98.3 | 99.2 | 96.7 | 99.3 | 99.9 | 99.5 | 98.1 | 99.9 |
| SSL on FAIR-CSAR tiles: published DINO, crops at random places | 98.6 | 98.0 | 99.1 | 96.8 | 99.6 | 99.8 | 99.9 | 97.8 | 99.9 |
| SSL on FAIR-CSAR tiles: published DINO, crops at brightness-rule spots | 98.3 | 94.1 | 99.2 | 96.4 | 99.5 | 99.7 | 99.3 | 96.8 | 99.8 |
| SSL on FAIR-CSAR tiles: published DINO, crops at SARMAE spots | 98.2 | 98.1 | 99.0 | 96.8 | 99.0 | 99.9 | 99.6 | 98.4 | 99.9 |
| SSL on FAIR-CSAR tiles: published DINO, crops at DINOSAR-map spots | 98.7 | 97.2 | 99.3 | 96.1 | 99.5 | 99.9 | 99.3 | 97.4 | 99.8 |
