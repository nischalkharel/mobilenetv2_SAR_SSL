| SSL pool (group) | pictures | Finder | pictures with at least 1 spot (%) | exactly 1 spot (%) | 5 spots, the cap (%) | mean spots per picture | spots on a labeled object (%) | labeled objects with a spot (%) | mean spots on a labeled object per picture |
|---|---|---|---|---|---|---|---|---|---|
| SARDet-100K, all | 94,034 | brightness rule | 88.9 | 40.4 | 24.9 | 2.28 | 41.8 | 43.3 | 0.95 |
| SARDet-100K, all | 94,034 | SARMAE | 100.0 | 4.2 | 85.9 | 4.63 | 19.1 | 38.0 | 0.89 |
| SARDet-100K, all | 94,034 | DINOSAR map | 86.4 | 55.5 | 6.4 | 1.50 | 39.5 | 27.6 | 0.59 |
| SARDet-100K, sea sources | 36,998 | brightness rule | 95.2 | 65.4 | 6.8 | 1.58 | 71.5 | 74.1 | 1.13 |
| SARDet-100K, sea sources | 36,998 | SARMAE | 100.0 | 8.0 | 75.8 | 4.35 | 22.4 | 60.1 | 0.97 |
| SARDet-100K, sea sources | 36,998 | DINOSAR map | 90.6 | 74.1 | 1.9 | 1.18 | 67.3 | 52.0 | 0.79 |
| SARDet-100K, land sources | 57,036 | brightness rule | 84.8 | 24.2 | 36.5 | 2.73 | 30.6 | 31.1 | 0.84 |
| SARDet-100K, land sources | 57,036 | SARMAE | 100.0 | 1.7 | 92.5 | 4.82 | 17.2 | 29.2 | 0.83 |
| SARDet-100K, land sources | 57,036 | DINOSAR map | 83.6 | 43.4 | 9.2 | 1.71 | 27.1 | 17.9 | 0.46 |
| FAIR-CSAR, all | 19,036 | brightness rule | 83.3 | 17.1 | 46.2 | 3.03 | 7.5 | 19.5 | 0.23 |
| FAIR-CSAR, all | 19,036 | SARMAE | 100.0 | 0.2 | 96.7 | 4.94 | 4.3 | 16.5 | 0.21 |
| FAIR-CSAR, all | 19,036 | DINOSAR map | 93.7 | 28.4 | 18.9 | 2.49 | 7.3 | 15.9 | 0.18 |
| ATRNet-STAR, all | 65,387 | brightness rule | 92.5 | 35.3 | 7.4 | 2.06 | 53.9 | 79.4 | 1.11 |
| ATRNet-STAR, all | 65,387 | SARMAE | 78.3 | 50.3 | 0.0 | 1.11 | 41.6 | 44.3 | 0.46 |
| ATRNet-STAR, all | 65,387 | DINOSAR map | 39.9 | 39.3 | 0.0 | 0.41 | 78.6 | 31.9 | 0.32 |

FAIR-CSAR pictures without any labeled object: 12,737 of 19,036; SARDet-100K: 0; ATRNet-STAR: 0.

### SARDet-100K per source: plain-background share of small crops, random -> brightness rule / SARMAE / DINOSAR map; share of brightness spots on a labeled object

| Source | pictures | random | brightness rule | SARMAE | DINOSAR map | brightness spots on an object (%) | SARMAE spots on an object (%) | DINOSAR spots on an object (%) |
|---|---|---|---|---|---|---|---|---|
| AIR_SARShip | 708 | 35.8 | 8.6 | 26.3 | 8.2 | 52.0 | 22.5 | 55.5 |
| HRSID | 3,640 | 47.3 | 0.6 | 26.7 | 0.7 | 79.4 | 27.7 | 72.2 |
| MSAR | 27,159 | 49.8 | 10.2 | 33.0 | 11.0 | 49.6 | 22.7 | 43.3 |
| OGSOD | 14,664 | 18.8 | 12.2 | 17.0 | 13.9 | 13.6 | 4.1 | 4.3 |
| SADD | 795 | 22.0 | 5.2 | 16.5 | 7.5 | 57.4 | 40.0 | 48.5 |
| SAR-AIRcraft | 13,581 | 17.2 | 3.7 | 9.7 | 3.9 | 14.6 | 18.6 | 18.5 |
| SIVED | 837 | 5.5 | 1.3 | 8.9 | 1.8 | 69.2 | 36.2 | 65.0 |
| SSDD | 916 | 34.7 | 1.1 | 18.9 | 1.8 | 83.3 | 36.0 | 69.8 |
| Shipdataset | 31,734 | 53.9 | 5.1 | 35.6 | 6.6 | 70.6 | 21.3 | 66.6 |

looks_per_model.csv columns: ['test', 'model', 'pool', 'finder', 'split', 'pictures', 'mass_in_boxes_pct', 'box_area_pct', 'peak_in_box_pct', 'object_vs_empty_pct', 'object_vs_bright_empty_pct', 'probe_pictures']
tests: ['atrnet', 'fair', 'sardet'] pools: ['-', 'F', 'S', 'V'] finders: ['0', '1', '2', '3', '4']
