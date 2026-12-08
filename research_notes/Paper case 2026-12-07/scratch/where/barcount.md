| Test | Finder | sub-groups | (A) group-and-label-amount cases higher 3/3 in BOTH scene pools / lower in both / expected by chance each | (B) sub-groups higher 3/3 at 2+ label amounts, SSL on SARDet-100K / FAIR-CSAR; lower; expected by chance per pool | (C) sub-groups passing A at 2+ label amounts: higher / lower |
|---|---|---|---|---|---|
| ATRNet-STAR test | brightness rule | 66 | 36 / 0 / 3.1 | 32 / 11; 0 / 1; 2.8 | 7 (Background scene / sandstone; Background scene / urban; Radar band / X; Polarization / HV; Viewing direction / 135-179 degrees; Viewing direction / 180-224 degrees; Viewing direction / 315-359 degrees) / 0 (none) |
| ATRNet-STAR test | SARMAE | 66 | 4 / 3 / 3.1 | 1 / 4; 1 / 2; 2.8 | 0 (none) / 0 (none) |
| ATRNet-STAR test | DINOSAR map | 66 | 36 / 0 / 3.1 | 32 / 7; 0 / 1; 2.8 | 2 (Vehicle type / SDLG_ZL40F; Vehicle type / SHACMAN_DeLong_M3000) / 0 (none) |
| SARDet-100K chip test | brightness rule | 25 | 1 / 0 / 1.2 | 1 / 0; 0 / 3; 1.1 | 0 (none) / 0 (none) |
| SARDet-100K chip test | SARMAE | 25 | 0 / 3 / 1.2 | 1 / 0; 0 / 3; 1.1 | 0 (none) / 0 (none) |
| SARDet-100K chip test | DINOSAR map | 25 | 0 / 5 / 1.2 | 0 / 0; 3 / 7; 1.1 | 0 (none) / 0 (none) |
| FAIR-CSAR chip test | brightness rule | 29 | 6 / 4 / 1.4 | 5 / 2; 1 / 4; 1.2 | 0 (none) / 0 (none) |
| FAIR-CSAR chip test | SARMAE | 29 | 0 / 0 / 1.4 | 2 / 0; 1 / 1; 1.2 | 0 (none) / 0 (none) |
| FAIR-CSAR chip test | DINOSAR map | 29 | 4 / 1 / 1.4 | 8 / 1; 0 / 3; 1.2 | 0 (none) / 0 (none) |
| SARDet-100K detection | brightness rule | 18 | 7 / 2 / 0.8 | 8 / 4; 1 / 1; 0.8 | 1 (Object type / tank) / 0 (none) |
| SARDet-100K detection | SARMAE | 18 | 1 / 0 / 0.8 | 5 / 0; 1 / 1; 0.8 | 0 (none) / 0 (none) |
| SARDet-100K detection | DINOSAR map | 18 | 1 / 1 / 0.8 | 6 / 1; 0 / 3; 0.8 | 0 (none) / 0 (none) |

Total sub-groups looked at: 138 (ATRNet-STAR 66 = 26 condition groups + 40 vehicle types).
