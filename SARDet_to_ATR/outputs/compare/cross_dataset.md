# SSL on SARDet-100K scenes (XA) or on the ATRNet pool (A1-A3, P4, XI), tested on ATRNet-STAR SOC-40 (official test accuracy, %)

| method | 1 % (s1 / s2 / s3) | mean (sd) | 3 % | mean (sd) | 10 % | mean (sd) |
|---|---|---|---|---|---|---|
| A0 ImageNet (no SSL) | 20.7 / 20.8 / 20.7 | 20.7 (0.1) | 42.8 / 43.0 / 44.5 | 43.4 (0.9) | 71.2 / 71.7 / 72.3 | 71.7 (0.6) |
| A1 DINO on ATRNet | 35.1 / 34.7 / 35.6 | 35.1 (0.5) | 56.3 / 54.8 / 56.7 | 55.9 (1.0) | 77.9 / 77.6 / 77.4 | 77.6 (0.3) |
| A2 LeJEPA on ATRNet | 36.1 / 36.0 / 36.6 | 36.2 (0.3) | 57.3 / 56.7 / 55.8 | 56.6 (0.8) | 74.3 / 76.4 / 75.7 | 75.5 (1.1) |
| A3 SparK on ATRNet | 24.6 / 24.4 / 24.9 | 24.7 (0.2) | 50.7 / 50.6 / 49.6 | 50.3 (0.6) | 74.3 / 74.5 / 74.9 | 74.6 (0.3) |
| P4 CondDINO on ATRNet | 39.3 / 41.0 / 41.9 | 40.8 (1.3) | 59.6 / 60.3 / 60.4 | 60.1 (0.4) | 78.4 / 78.9 / 78.6 | 78.6 (0.2) |
| P4 scrambled (control) | 34.8 / - / - | 34.8 (0.0) | 56.3 / - / - | 56.3 (0.0) | 77.4 / - / - | 77.4 (0.0) |
| P4 3-field (control) | 34.7 / - / - | 34.7 (0.0) | 56.0 / - / - | 56.0 (0.0) | 76.8 / - / - | 76.8 (0.0) |
| XA DINO on SARDet | 17.1 / 18.0 / 18.1 | 17.8 (0.5) | 41.4 / 41.8 / 42.3 | 41.8 (0.4) | 71.3 / 72.8 / 72.7 | 72.3 (0.8) |
| XA DINO on SARDet dense scenes only | 17.2 / 17.8 / 15.7 | 16.9 (1.1) | 42.4 / 42.7 / 41.6 | 42.3 (0.6) | 71.9 / 71.8 / 72.2 | 72.0 (0.2) |
| XA DINO on SARDet sparse scenes only | 14.8 / 14.9 / 17.1 | 15.6 (1.3) | 39.9 / 40.8 / 40.0 | 40.3 (0.5) | 72.5 / 71.9 / 72.1 | 72.2 (0.3) |
| XA DINO on a random half of SARDet (size control) | 17.0 / 17.1 / 18.2 | 17.4 (0.6) | 42.2 / 43.2 / 43.3 | 42.9 (0.6) | 71.2 / 72.4 / 72.8 | 72.1 (0.8) |
| XA DINO on SARDet land sources only | 15.7 / 16.3 / 15.3 | 15.8 (0.5) | 40.9 / 42.2 / 38.7 | 40.6 (1.8) | 72.1 / 72.2 / 72.0 | 72.1 (0.1) |
| XA DINO on SARDet sea sources only | 16.6 / 15.5 / 17.1 | 16.4 (0.8) | 42.7 / 43.2 / 41.6 | 42.5 (0.8) | 71.6 / 72.0 / 72.4 | 72.0 (0.4) |
| XA LeJEPA on SARDet | 12.3 / 13.4 / 11.1 | 12.3 (1.2) | 31.6 / 34.4 / 32.4 | 32.8 (1.4) | 64.0 / 65.4 / 64.2 | 64.6 (0.8) |
| XA SparK on SARDet | 21.5 / 23.3 / 23.2 | 22.7 (1.0) | 47.4 / 48.5 / 48.2 | 48.0 (0.6) | 74.0 / 73.9 / 73.9 | 73.9 (0.1) |
| XA RegionDINO scene+object on SARDet | 19.7 / 21.0 / 20.1 | 20.2 (0.7) | 45.5 / 46.2 / 45.5 | 45.7 (0.4) | 73.4 / 73.2 / 73.5 | 73.4 (0.2) |
| XA RegionDINO scene+object, random windows (control) | 17.0 / 17.4 / 17.0 | 17.1 (0.3) | 41.8 / 42.4 / 40.4 | 41.5 (1.0) | 72.3 / 72.5 / 71.0 | 72.0 (0.8) |
| XA RegionDINO object-only on SARDet | 27.6 / 27.3 / 26.6 | 27.2 (0.5) | 48.8 / 49.3 / 48.8 | 49.0 (0.3) | 73.5 / 73.8 / 73.8 | 73.7 (0.2) |
| XA RegionDINO object-only, random windows (control) | 20.3 / 21.3 / 21.2 | 20.9 (0.6) | 45.5 / 46.2 / 44.6 | 45.4 (0.8) | 72.6 / 73.0 / 72.6 | 72.7 (0.2) |
| XA RegionDINO object-only, teacher regions | 25.9 / 24.8 / 25.2 | 25.3 (0.6) | 48.9 / 49.1 / 49.0 | 49.0 (0.1) | 72.9 / 73.7 / 73.9 | 73.5 (0.5) |
| XA RegionDINO object-only, teacher-size random windows (control) | 18.5 / 17.9 / 18.8 | 18.4 (0.5) | 42.5 / 42.9 / 41.9 | 42.5 (0.5) | 72.5 / 72.8 / 72.2 | 72.5 (0.3) |
| XA ViewScale e32 (fixed 32-px windows) | 18.6 / 17.7 / 18.8 | 18.3 (0.6) | 42.6 / 42.4 / 42.7 | 42.6 (0.2) | 72.2 / 72.3 / 72.3 | 72.3 (0.1) |
| XA ViewScale e64 (fixed 64-px windows) | 19.6 / 19.9 / 20.4 | 20.0 (0.4) | 43.3 / 45.0 / 44.6 | 44.3 (0.9) | 72.4 / 72.3 / 72.7 | 72.5 (0.2) |
| XA ViewScale e128 (fixed 128-px windows) | 22.7 / 20.5 / 21.1 | 21.4 (1.2) | 46.6 / 47.3 / 46.4 | 46.8 (0.4) | 73.2 / 72.8 / 73.6 | 73.2 (0.4) |
| XA ViewScale e256 (fixed 256-px windows) | 22.0 / 22.9 / 23.0 | 22.6 (0.6) | 46.5 / 46.4 / 46.8 | 46.6 (0.2) | 73.6 / 73.7 / 73.5 | 73.6 (0.1) |
| XA ViewScale e512 (fixed 512-px windows) | 21.2 / 22.6 / 22.3 | 22.0 (0.8) | 45.9 / 45.7 / 45.1 | 45.6 (0.4) | 73.7 / 72.9 / 72.9 | 73.2 (0.4) |
| XI DINO (suite recipe) on ATRNet | 34.1 / 33.6 / 34.4 | 34.0 (0.4) | 56.2 / 56.3 / 56.2 | 56.2 (0.1) | 77.0 / 77.5 / 77.5 | 77.3 (0.3) |
| XI RegionDINO scene+object on ATRNet, random windows (control) | 33.4 / 34.1 / 34.3 | 33.9 (0.4) | 55.3 / 56.1 / 53.1 | 54.8 (1.6) | 76.6 / 77.2 / 77.4 | 77.1 (0.4) |
| XI RegionDINO scene+object on ATRNet | 33.6 / 33.2 / 34.6 | 33.8 (0.7) | 55.2 / 56.2 / 56.0 | 55.8 (0.5) | 77.3 / 77.5 / 76.5 | 77.1 (0.5) |
| XI RegionDINO object-only on ATRNet, random windows (control) | 30.3 / 29.2 / 30.9 | 30.1 (0.9) | 53.4 / 53.7 / 51.9 | 53.0 (1.0) | 75.9 / 76.3 / 76.2 | 76.1 (0.2) |
| XI RegionDINO object-only on ATRNet, teacher regions | 28.8 / 28.4 / 29.1 | 28.8 (0.4) | 51.1 / 52.1 / 51.8 | 51.7 (0.5) | 74.5 / 74.6 / 72.9 | 74.0 (1.0) |
| XI RegionDINO object-only on ATRNet, teacher-size random windows (control) | 22.7 / 23.6 / 24.4 | 23.6 (0.8) | 48.1 / 48.5 / 47.5 | 48.0 (0.5) | 74.2 / 73.8 / 73.7 | 73.9 (0.2) |
| XI RegionDINO object-only on ATRNet, gradient regions | 32.2 / 31.6 / 31.8 | 31.9 (0.3) | 53.1 / 53.2 / 53.1 | 53.1 (0.1) | 74.9 / 74.3 / 74.6 | 74.6 (0.3) |
| XI RegionDINO object-only on ATRNet, gradient-size random windows (control) | 24.6 / 25.3 / 25.6 | 25.2 (0.5) | 49.6 / 49.0 / 49.5 | 49.4 (0.3) | 74.2 / 75.3 / 74.7 | 74.7 (0.6) |
| XI RegionDINO object-only on ATRNet | 30.5 / 32.9 / 32.6 | 32.0 (1.3) | 54.1 / 55.0 / 54.3 | 54.5 (0.5) | 75.5 / 75.9 / 75.8 | 75.7 (0.2) |
| XF DINO on FAIR-CSAR | 22.5 / 22.6 / 22.6 | 22.6 (0.1) | 48.0 / 47.6 / 46.8 | 47.5 (0.6) | 74.2 / 74.7 / 73.6 | 74.2 (0.5) |
| XF RegionDINO object-only on FAIR-CSAR, teacher regions | 26.3 / 26.7 / 26.1 | 26.4 (0.3) | 50.7 / 49.2 / 49.0 | 49.6 (0.9) | 74.3 / 74.4 / 74.4 | 74.4 (0.1) |
| XF RegionDINO object-only on FAIR-CSAR, random windows (control) | 23.8 / 24.0 / 24.1 | 23.9 (0.2) | 48.1 / 49.8 / 48.6 | 48.8 (0.9) | 73.8 / 74.1 / 74.0 | 74.0 (0.1) |
| XF RegionDINO object-only on FAIR-CSAR | 26.7 / 26.1 / 27.6 | 26.8 (0.8) | 49.8 / 50.5 / 49.5 | 49.9 (0.5) | 74.7 / 74.9 / 74.3 | 74.7 (0.3) |
| XF RegionDINO object-only on FAIR-CSAR, teacher-size random windows (control) | 22.8 / 22.8 / 23.4 | 23.0 (0.3) | 47.1 / 48.8 / 47.2 | 47.7 (1.0) | 73.7 / 73.9 / 73.6 | 73.7 (0.1) |
| XF RegionDINO object-only on FAIR-CSAR, gradient regions | 27.6 / 27.9 / 27.3 | 27.6 (0.3) | 50.1 / 49.8 / 49.7 | 49.9 (0.2) | 74.5 / 74.4 / 74.7 | 74.5 (0.2) |
| XA RegionDINO object-only, gradient regions | 27.5 / 25.1 / 27.2 | 26.6 (1.3) | 49.5 / 50.2 / 50.1 | 49.9 (0.4) | 74.2 / 74.1 / 74.3 | 74.2 (0.1) |
| XA RegionDINO object-only, gradient-size random windows (control) | 19.6 / 20.1 / 20.6 | 20.1 (0.5) | 44.3 / 45.0 / 44.1 | 44.5 (0.5) | 72.7 / 73.2 / 70.9 | 72.3 (1.2) |
| XF RegionDINO object-only on FAIR-CSAR, gradient-size random windows (control) | 23.4 / 23.2 / 23.9 | 23.5 (0.4) | 48.3 / 46.2 / 47.5 | 47.3 (1.1) | 74.1 / 74.0 / 73.4 | 73.8 (0.4) |
| XF LeJEPA on FAIR-CSAR | 21.4 / 22.1 / 22.6 | 22.1 (0.6) | 44.7 / 43.2 / 42.7 | 43.5 (1.1) | 69.6 / 69.9 / 70.1 | 69.9 (0.2) |
| XF SparK on FAIR-CSAR | 20.3 / 23.1 / 22.5 | 22.0 (1.5) | 46.9 / 47.7 / 47.5 | 47.4 (0.4) | 73.8 / 74.0 / 73.7 | 73.8 (0.1) |
| CP published DINO on SARDet, crops at random places | 23.2 / 23.4 / 23.1 | 23.3 (0.2) | 46.0 / 47.6 / 46.0 | 46.5 (0.9) | 72.3 / 74.1 / 74.1 | 73.5 (1.0) |
| CP ImageNet (no SSL), same script | 21.0 / 20.9 / 20.2 | 20.7 (0.5) | 43.3 / 43.4 / 43.0 | 43.2 (0.2) | 72.1 / 72.3 / 71.6 | 72.0 (0.4) |
| CP published DINO on SARDet, crops at brightness-rule spots | 27.2 / 25.2 / 25.9 | 26.1 (1.0) | 49.6 / 49.1 / 47.5 | 48.7 (1.1) | 73.4 / 74.3 / 74.0 | 73.9 (0.4) |
| CP published DINO on SARDet, crops at SARMAE spots | 23.2 / 22.9 / 24.2 | 23.4 (0.7) | 47.1 / 47.6 / 46.7 | 47.2 (0.5) | 73.2 / 73.9 / 72.9 | 73.3 (0.5) |
| CP published DINO on SARDet, crops at DINOSAR-map spots | 24.7 / 25.1 / 27.6 | 25.8 (1.6) | 49.2 / 49.1 / 48.0 | 48.8 (0.7) | 74.0 / 73.0 / 73.9 | 73.6 (0.5) |
| CP published DINO on FAIR-CSAR, crops at random places | 24.5 / 23.4 / 24.4 | 24.1 (0.6) | 46.9 / 47.3 / 47.9 | 47.4 (0.5) | 74.2 / 74.8 / 74.3 | 74.4 (0.3) |
| CP published DINO on FAIR-CSAR, crops at brightness-rule spots | 26.0 / 25.2 / 26.6 | 25.9 (0.7) | 47.6 / 47.7 / 48.0 | 47.8 (0.2) | 73.8 / 74.2 / 73.9 | 73.9 (0.2) |
| CP published DINO on FAIR-CSAR, crops at SARMAE spots | 25.8 / 24.5 / 25.9 | 25.4 (0.8) | 48.9 / 47.2 / 47.7 | 47.9 (0.9) | 73.3 / 74.2 / 73.8 | 73.7 (0.4) |
| CP published DINO on FAIR-CSAR, crops at DINOSAR-map spots | 26.8 / 26.6 / 26.5 | 26.7 (0.2) | 48.7 / 47.9 / 46.4 | 47.7 (1.2) | 73.9 / 74.5 / 73.4 | 73.9 (0.6) |

## Paired differences per split (test accuracy points): SARDet-SSL minus its reference, and minus A0

Reference = the same method's ATRNet-SSL row (A1/A2/A3) for DINO/LeJEPA/SparK; = XA DINO on SARDet for the XA RegionDINO rows and the SARDet-subset DINO rows; = A1 for XI DINO (suite recipe) and = XI DINO for the XI RegionDINO rows (same engine, same pool, only the object views differ).

| method | budget | vs reference (s1 / s2 / s3) | mean | vs A0 (s1 / s2 / s3) | mean |
|---|---|---|---|---|---|
| CP published DINO on SARDet, crops at brightness-rule spots | 1pct | +4.0 / +1.8 / +2.8 | +2.9 | +6.5 / +4.4 / +5.2 | +5.4 |
| CP published DINO on SARDet, crops at brightness-rule spots | 3pct | +3.6 / +1.4 / +1.5 | +2.2 | +6.8 / +6.1 / +3.0 | +5.3 |
| CP published DINO on SARDet, crops at brightness-rule spots | 10pct | +1.1 / +0.2 / -0.0 | +0.4 | +2.2 / +2.6 / +1.7 | +2.2 |
| CP published DINO on SARDet, crops at SARMAE spots | 1pct | +0.0 / -0.6 / +1.0 | +0.2 | +2.5 / +2.1 / +3.5 | +2.7 |
| CP published DINO on SARDet, crops at SARMAE spots | 3pct | +1.2 / +0.0 / +0.7 | +0.6 | +4.3 / +4.7 / +2.2 | +3.7 |
| CP published DINO on SARDet, crops at SARMAE spots | 10pct | +0.9 / -0.2 / -1.2 | -0.2 | +2.0 / +2.3 / +0.5 | +1.6 |
| CP published DINO on SARDet, crops at DINOSAR-map spots | 1pct | +1.5 / +1.6 / +4.5 | +2.6 | +4.0 / +4.3 / +6.9 | +5.1 |
| CP published DINO on SARDet, crops at DINOSAR-map spots | 3pct | +3.2 / +1.5 / +2.0 | +2.2 | +6.4 / +6.1 / +3.5 | +5.4 |
| CP published DINO on SARDet, crops at DINOSAR-map spots | 10pct | +1.7 / -1.1 / -0.2 | +0.1 | +2.8 / +1.4 / +1.6 | +1.9 |
| CP published DINO on FAIR-CSAR, crops at brightness-rule spots | 1pct | +1.5 / +1.8 / +2.2 | +1.8 | +5.3 / +4.4 / +5.9 | +5.2 |
| CP published DINO on FAIR-CSAR, crops at brightness-rule spots | 3pct | +0.7 / +0.4 / +0.1 | +0.4 | +4.8 / +4.8 / +3.5 | +4.4 |
| CP published DINO on FAIR-CSAR, crops at brightness-rule spots | 10pct | -0.5 / -0.6 / -0.4 | -0.5 | +2.5 / +2.5 / +1.6 | +2.2 |
| CP published DINO on FAIR-CSAR, crops at SARMAE spots | 1pct | +1.4 / +1.1 / +1.5 | +1.3 | +5.1 / +3.7 / +5.2 | +4.7 |
| CP published DINO on FAIR-CSAR, crops at SARMAE spots | 3pct | +2.0 / -0.1 / -0.2 | +0.6 | +6.2 / +4.2 / +3.2 | +4.5 |
| CP published DINO on FAIR-CSAR, crops at SARMAE spots | 10pct | -0.9 / -0.6 / -0.5 | -0.7 | +2.1 / +2.5 / +1.4 | +2.0 |
| CP published DINO on FAIR-CSAR, crops at DINOSAR-map spots | 1pct | +2.4 / +3.2 / +2.1 | +2.6 | +6.1 / +5.8 / +5.8 | +5.9 |
| CP published DINO on FAIR-CSAR, crops at DINOSAR-map spots | 3pct | +1.8 / +0.6 / -1.6 | +0.3 | +5.9 / +5.0 / +1.8 | +4.2 |
| CP published DINO on FAIR-CSAR, crops at DINOSAR-map spots | 10pct | -0.3 / -0.3 / -0.9 | -0.5 | +2.7 / +2.8 / +1.0 | +2.2 |
| XA DINO on SARDet | 1pct | -18.0 / -16.6 / -17.5 | -17.4 | -3.6 / -2.8 / -2.6 | -3.0 |
| XA DINO on SARDet | 3pct | -14.9 / -12.9 / -14.4 | -14.1 | -1.4 / -1.1 / -2.2 | -1.6 |
| XA DINO on SARDet | 10pct | -6.6 / -4.8 / -4.7 | -5.4 | +0.1 / +1.2 / +0.4 | +0.5 |
| XA LeJEPA on SARDet | 1pct | -23.8 / -22.6 / -25.5 | -24.0 | -8.5 / -7.4 / -9.6 | -8.5 |
| XA LeJEPA on SARDet | 3pct | -25.7 / -22.3 / -23.4 | -23.8 | -11.2 / -8.6 / -12.1 | -10.6 |
| XA LeJEPA on SARDet | 10pct | -10.2 / -11.0 / -11.5 | -10.9 | -7.2 / -6.2 / -8.1 | -7.2 |
| XA SparK on SARDet | 1pct | -3.1 / -1.1 / -1.7 | -2.0 | +0.7 / +2.5 / +2.5 | +1.9 |
| XA SparK on SARDet | 3pct | -3.3 / -2.1 / -1.4 | -2.3 | +4.6 / +5.6 / +3.7 | +4.6 |
| XA SparK on SARDet | 10pct | -0.3 / -0.6 / -1.0 | -0.6 | +2.8 / +2.3 / +1.6 | +2.2 |
| XA RegionDINO scene+object on SARDet | 1pct | +2.5 / +2.9 / +2.0 | +2.5 | -1.1 / +0.2 / -0.6 | -0.5 |
| XA RegionDINO scene+object on SARDet | 3pct | +4.1 / +4.4 / +3.2 | +3.9 | +2.7 / +3.2 / +1.0 | +2.3 |
| XA RegionDINO scene+object on SARDet | 10pct | +2.1 / +0.4 / +0.9 | +1.1 | +2.2 / +1.6 / +1.2 | +1.7 |
| XA RegionDINO scene+object, random windows (control) | 1pct | -0.2 / -0.6 / -1.1 | -0.6 | -3.8 / -3.4 / -3.7 | -3.6 |
| XA RegionDINO scene+object, random windows (control) | 3pct | +0.3 / +0.5 / -1.9 | -0.3 | -1.0 / -0.6 / -4.1 | -1.9 |
| XA RegionDINO scene+object, random windows (control) | 10pct | +1.0 / -0.3 / -1.6 | -0.3 | +1.1 / +0.9 / -1.3 | +0.2 |
| XA RegionDINO object-only on SARDet | 1pct | +10.5 / +9.3 / +8.5 | +9.4 | +6.9 / +6.5 / +5.9 | +6.4 |
| XA RegionDINO object-only on SARDet | 3pct | +7.3 / +7.5 / +6.5 | +7.1 | +6.0 / +6.3 / +4.3 | +5.5 |
| XA RegionDINO object-only on SARDet | 10pct | +2.1 / +1.0 / +1.1 | +1.4 | +2.3 / +2.2 / +1.5 | +2.0 |
| XA RegionDINO object-only, random windows (control) | 1pct | +3.2 / +3.2 / +3.1 | +3.2 | -0.4 / +0.5 / +0.5 | +0.2 |
| XA RegionDINO object-only, random windows (control) | 3pct | +4.1 / +4.4 / +2.3 | +3.6 | +2.7 / +3.3 / +0.0 | +2.0 |
| XA RegionDINO object-only, random windows (control) | 10pct | +1.2 / +0.2 / -0.0 | +0.5 | +1.3 / +1.4 / +0.3 | +1.0 |
| XA RegionDINO object-only, teacher regions | 1pct | +8.8 / +6.7 / +7.1 | +7.5 | +5.2 / +3.9 / +4.5 | +4.6 |
| XA RegionDINO object-only, teacher regions | 3pct | +7.5 / +7.2 / +6.7 | +7.1 | +6.1 / +6.1 / +4.5 | +5.6 |
| XA RegionDINO object-only, teacher regions | 10pct | +1.6 / +0.9 / +1.2 | +1.2 | +1.7 / +2.1 / +1.6 | +1.8 |
| XA RegionDINO object-only, teacher-size random windows (control) | 1pct | +1.4 / -0.2 / +0.7 | +0.6 | -2.2 / -2.9 / -1.9 | -2.4 |
| XA RegionDINO object-only, teacher-size random windows (control) | 3pct | +1.1 / +1.1 / -0.3 | +0.6 | -0.2 / -0.0 / -2.6 | -1.0 |
| XA RegionDINO object-only, teacher-size random windows (control) | 10pct | +1.1 / -0.0 / -0.5 | +0.2 | +1.3 / +1.1 / -0.1 | +0.8 |
| XA DINO on SARDet land sources only | 1pct | -1.4 / -1.8 / -2.8 | -2.0 | -5.0 / -4.5 / -5.4 | -5.0 |
| XA DINO on SARDet land sources only | 3pct | -0.5 / +0.3 / -3.6 | -1.3 | -1.9 / -0.8 / -5.8 | -2.8 |
| XA DINO on SARDet land sources only | 10pct | +0.7 / -0.6 / -0.7 | -0.2 | +0.9 / +0.5 / -0.3 | +0.3 |
| XA DINO on SARDet sea sources only | 1pct | -0.6 / -2.5 / -1.0 | -1.4 | -4.2 / -5.3 / -3.6 | -4.3 |
| XA DINO on SARDet sea sources only | 3pct | +1.3 / +1.3 / -0.7 | +0.6 | -0.1 / +0.2 / -2.9 | -0.9 |
| XA DINO on SARDet sea sources only | 10pct | +0.3 / -0.8 / -0.3 | -0.3 | +0.4 / +0.4 / +0.0 | +0.3 |
| XA DINO on SARDet dense scenes only | 1pct | +0.0 / -0.3 / -2.4 | -0.9 | -3.6 / -3.0 / -5.0 | -3.9 |
| XA DINO on SARDet dense scenes only | 3pct | +1.0 / +0.9 / -0.7 | +0.4 | -0.4 / -0.2 / -2.9 | -1.2 |
| XA DINO on SARDet dense scenes only | 10pct | +0.6 / -1.0 / -0.4 | -0.3 | +0.7 / +0.1 / -0.1 | +0.2 |
| XA DINO on SARDet sparse scenes only | 1pct | -2.3 / -3.2 / -1.0 | -2.2 | -5.9 / -6.0 / -3.6 | -5.2 |
| XA DINO on SARDet sparse scenes only | 3pct | -1.5 / -1.0 / -2.3 | -1.6 | -2.9 / -2.1 / -4.5 | -3.2 |
| XA DINO on SARDet sparse scenes only | 10pct | +1.1 / -0.9 / -0.6 | -0.1 | +1.2 / +0.3 / -0.2 | +0.4 |
| XA DINO on a random half of SARDet (size control) | 1pct | -0.1 / -0.9 / +0.1 | -0.3 | -3.7 / -3.7 / -2.6 | -3.3 |
| XA DINO on a random half of SARDet (size control) | 3pct | +0.8 / +1.4 / +1.1 | +1.1 | -0.6 / +0.2 / -1.2 | -0.5 |
| XA DINO on a random half of SARDet (size control) | 10pct | -0.1 / -0.4 / +0.1 | -0.1 | -0.0 / +0.8 / +0.5 | +0.4 |
| XA ViewScale e32 (fixed 32-px windows) | 1pct | +1.4 / -0.4 / +0.7 | +0.6 | -2.2 / -3.2 / -1.9 | -2.4 |
| XA ViewScale e32 (fixed 32-px windows) | 3pct | +1.2 / +0.6 / +0.4 | +0.7 | -0.2 / -0.6 / -1.8 | -0.8 |
| XA ViewScale e32 (fixed 32-px windows) | 10pct | +0.9 / -0.5 / -0.3 | +0.0 | +1.0 / +0.7 / +0.0 | +0.6 |
| XA ViewScale e64 (fixed 64-px windows) | 1pct | +2.5 / +1.9 / +2.3 | +2.2 | -1.1 / -0.9 / -0.3 | -0.8 |
| XA ViewScale e64 (fixed 64-px windows) | 3pct | +1.9 / +3.2 / +2.3 | +2.5 | +0.5 / +2.1 / +0.1 | +0.9 |
| XA ViewScale e64 (fixed 64-px windows) | 10pct | +1.1 / -0.5 / +0.1 | +0.2 | +1.2 / +0.7 / +0.4 | +0.8 |
| XA ViewScale e128 (fixed 128-px windows) | 1pct | +5.6 / +2.5 / +3.0 | +3.7 | +2.0 / -0.3 / +0.4 | +0.7 |
| XA ViewScale e128 (fixed 128-px windows) | 3pct | +5.2 / +5.5 / +4.1 | +4.9 | +3.9 / +4.3 / +1.9 | +3.4 |
| XA ViewScale e128 (fixed 128-px windows) | 10pct | +1.9 / -0.1 / +0.9 | +0.9 | +2.0 / +1.1 / +1.2 | +1.5 |
| XA ViewScale e256 (fixed 256-px windows) | 1pct | +4.8 / +4.9 / +4.9 | +4.9 | +1.2 / +2.1 / +2.3 | +1.9 |
| XA ViewScale e256 (fixed 256-px windows) | 3pct | +5.0 / +4.6 / +4.5 | +4.7 | +3.7 / +3.4 / +2.3 | +3.1 |
| XA ViewScale e256 (fixed 256-px windows) | 10pct | +2.3 / +0.9 / +0.8 | +1.3 | +2.4 / +2.1 / +1.2 | +1.9 |
| XA ViewScale e512 (fixed 512-px windows) | 1pct | +4.0 / +4.6 / +4.2 | +4.3 | +0.4 / +1.8 / +1.6 | +1.3 |
| XA ViewScale e512 (fixed 512-px windows) | 3pct | +4.4 / +3.9 / +2.8 | +3.7 | +3.1 / +2.8 / +0.6 | +2.1 |
| XA ViewScale e512 (fixed 512-px windows) | 10pct | +2.3 / +0.1 / +0.3 | +0.9 | +2.4 / +1.3 / +0.6 | +1.4 |
| XI DINO (suite recipe) on ATRNet | 1pct | -1.0 / -1.1 / -1.2 | -1.1 | +13.4 / +12.8 / +13.7 | +13.3 |
| XI DINO (suite recipe) on ATRNet | 3pct | -0.1 / +1.6 / -0.5 | +0.3 | +13.4 / +13.4 / +11.7 | +12.8 |
| XI DINO (suite recipe) on ATRNet | 10pct | -0.9 / -0.1 / +0.1 | -0.3 | +5.8 / +5.9 / +5.2 | +5.6 |
| XI RegionDINO scene+object on ATRNet | 1pct | -0.5 / -0.4 / +0.2 | -0.2 | +12.9 / +12.4 / +13.9 | +13.1 |
| XI RegionDINO scene+object on ATRNet | 3pct | -1.0 / -0.2 / -0.2 | -0.5 | +12.4 / +13.2 / +11.5 | +12.4 |
| XI RegionDINO scene+object on ATRNet | 10pct | +0.3 / -0.0 / -1.0 | -0.2 | +6.1 / +5.8 / +4.1 | +5.4 |
| XI RegionDINO scene+object on ATRNet, random windows (control) | 1pct | -0.7 / +0.5 / -0.1 | -0.1 | +12.7 / +13.3 / +13.6 | +13.2 |
| XI RegionDINO scene+object on ATRNet, random windows (control) | 3pct | -0.9 / -0.2 / -3.1 | -1.4 | +12.5 / +13.1 / +8.5 | +11.4 |
| XI RegionDINO scene+object on ATRNet, random windows (control) | 10pct | -0.4 / -0.3 / -0.0 | -0.3 | +5.4 / +5.5 / +5.1 | +5.3 |
| XI RegionDINO object-only on ATRNet | 1pct | -3.6 / -0.7 / -1.8 | -2.0 | +9.7 / +12.1 / +11.9 | +11.2 |
| XI RegionDINO object-only on ATRNet | 3pct | -2.1 / -1.4 / -1.9 | -1.8 | +11.3 / +12.0 / +9.8 | +11.0 |
| XI RegionDINO object-only on ATRNet | 10pct | -1.6 / -1.6 / -1.6 | -1.6 | +4.2 / +4.2 / +3.5 | +4.0 |
| XI RegionDINO object-only on ATRNet, random windows (control) | 1pct | -3.8 / -4.4 / -3.4 | -3.9 | +9.6 / +8.4 / +10.2 | +9.4 |
| XI RegionDINO object-only on ATRNet, random windows (control) | 3pct | -2.9 / -2.7 / -4.3 | -3.3 | +10.6 / +10.7 / +7.4 | +9.5 |
| XI RegionDINO object-only on ATRNet, random windows (control) | 10pct | -1.1 / -1.2 / -1.3 | -1.2 | +4.7 / +4.6 / +3.9 | +4.4 |

Duplicate cells (newest used): ('A0 ImageNet (no SSL)', '3pct', 1): 20261013-150506_A0_imagenet_mobilenetv2_seed0 vs 20261018-190525_A0_imagenet_mobilenetv2_seed0; ('A1 DINO on ATRNet', '3pct', 1): 20261015-113640_A1_dino_mobilenetv2_seed0 vs 20261019-032810_A1_dino_mobilenetv2_seed0
