# GradientRegions: DINOSAR's content map as a third region proposer

Status 2026-11-27: done. 12 SSL runs (2026-11-26, 3 splits each) and their fine-tunes on ATRNet chips, SARDet chips
and FAIR chips are in; results in section 6 and tracker conclusion c14. Study closed as a proposer question.

## 1. Why

The novelty check (`reports/SAR SSL novelty check.md`) found that DINOSAR (Tang et al., International Journal of
Digital Earth, accepted 2026-11-04; github.com/kenanking/DINOSAR) chooses DINO's views on SAR tiles from a
label-free "ratio-gradient content map" and shows that this beats random crops (ATRNet-STAR SOC-40 k-NN 11.78 to
19.76 with ViT-S, 5 epochs; SARDet-100K 54.22 to 55.28 AP). Our RegionDINO places views on bright-region boxes from
a pixel rule. A reviewer will ask: is the brightness rule just a worse version of their content map, or does the
view policy (object-sized windows, dropped scene views, size-matched random control) carry the result whatever the
map? This study answers it by running their map through our pipeline with everything else unchanged.

The three proposers then differ only in the map that is thresholded into regions:

| proposer | map | study |
|---|---|---|
| brightness rule | Felzenszwalb segments on brightness (connected bright blobs) | RegionSSL |
| teacher | frozen SARMAE ViT-B CLS attention | TeacherRegions |
| gradient content | DINOSAR's ratio-gradient content map | this folder |

Each has a size-matched random-window control (random places, the proposer's own window sizes).

## 2. The map (content_map.py)

Ported line by line from `DINOSAR/dinosar/content_aware_crop.py` (read 2026-11-25) into numpy so it runs as a CPU
proposer: per-tile stretch to [0, 1]; bilinear downsample by 4 (coarse side max(32, side / 4)); for window sizes
r in (3, 7): box mean M_r (reflect padding), gx = log M_r(+r/2 right) - log M_r(r/2 left), gy likewise vertically,
magnitude_r = sqrt(gx^2 + gy^2) * M_r; L2 over the two scales; min-max to [0, 1]; upsample back to the pool frame.
Stated deviations: the stretch divides by (max - min) rather than by max; scipy's "mirror" padding stands in for
torch "reflect"; the map is upsampled to the frame before thresholding. Not used: DINOSAR's anchor picker (local
maxima above the 0.9 quantile, at most 4) and its crop sampler, because those produce random crop sizes and our
recipe sizes the windows from the region's own extent. Regions follow the TeacherRegions rule instead: top 2 % of
the map, connected components, min area 12 px, at most 20 boxes per image by map mass.

## 3. What the proposer finds (annotations read only to measure)

300 SARDet-100K scenes (`outputs/regions_sardet/regions_limit300_box_agreement.json`):

| proposer | annotated boxes reached | region centres on an object | regions per scene | extent median (95 %) |
|---|---|---|---|---|
| brightness rule | 61.7 % | 7.0 % | 27.5 | 10 px (70) |
| SARMAE teacher (c11) | 57 % | 12 % | 17.5 | 16 px (44) |
| gradient content | 59.6 % | 23.9 % | 8.2 | 21 px (104) |

Full-pool proposer runs on CRC, 300 sampled images each (`regions_box_agreement.json`): SARDet, gradient reached
55.5 % (rule 59.9 %), centres on an object 23.0 % (rule 6.2 %), 8.7 usable regions per scene (rule 29.5); FAIR-CSAR tiles,
gradient reached 49.8 % (rule 33.8 %), centres 5.1 % (rule 1.6 %), 13.7 regions per tile (rule 30.0). So the gradient map is the most precise object finder of the three and has the longest
size tail. If it still ties the brightness rule after SSL, that is the fourth proposer-independent result and the
"coarse objectness is enough" reading stands against the strongest label-free proposer in the literature.

## 4. Rows and cost

SARDet pool (100 epochs, 146,900 steps, as every other SARDet SSL run): `regiondino_o_gradient` and
`regiondino_o_gradient_random`, 3 splits, about 5.4 GPU-h each (32 GPU-h); tested on ATRNet transfer
(XA rows, paired against the brightness-rule row), SARDet chips, and optionally detection (`SARDet/crc/finetune.sbatch
../GradientRegions <split> auto <run_name>`). FAIR tiles (500 epochs, 148,500 steps): `fair_rog_tiles500` and
`fair_rogr_tiles500`, about 6 GPU-h each (36 GPU-h); tested on FAIR chips and, through the XF rows, on ATRNet chips
and SARDet chips. Proposer jobs: CPU, well under an hour each.

## 5. Where things are

See WHAT_IS_THIS.txt. Run folders: `outputs/ssl/<stamp>_regiondino_o_gradient[_random]_ssl_mobilenetv2_split<s>_seed<s-1>/`
(SARDet pool) and `FAIR_chips/outputs/ssl/<stamp>_fair_rog[r]_tiles500_ssl_mobilenetv2_split<s>_seed<s-1>/`.

## 6. Results (2026-11-27, tracker c14)

Mean over three splits at 1 / 3 / 10 % labels; per-split pairs in `SARDet_to_ATR/outputs/compare/cross_dataset.md`,
`SARDet_chips/outputs/compare/chips.md`, `FAIR_chips/outputs/compare/chips.md`.

| test | gradient regions | brightness rule | gradient-size random control | plain DINO (same pool) |
|---|---|---|---|---|
| ATRNet chips, SSL on SARDet (accuracy) | 26.6 / 49.9 / 74.2 | 27.2 / 49.0 / 73.7 | 20.1 / 44.5 / 72.3 | 17.8 / 41.8 / 72.3 |
| ATRNet chips, SSL on FAIR tiles 500 ep (accuracy) | 27.6 / 49.9 / 74.5 | 26.8 / 50.0 / 74.7 | 23.5 / 47.3 / 73.8 | 22.6 / 47.5 / 74.2 |
| FAIR chips, SSL on FAIR tiles 500 ep (mean per-class) | 28.9 / 34.0 / 44.7 | 28.6 / 34.0 / 43.7 | 26.3 / 31.2 / 41.4 | 27.3 / 32.9 / 43.6 |
| SARDet chips, SSL on SARDet (mean per-class) | 81.8 / 91.9 / 97.1 | 82.4 / 91.9 / 96.8 | 81.9 / 91.8 / 96.9 | 82.2 / 92.1 / 97.0 |
| SARDet chips, SSL on FAIR tiles (mean per-class) | 80.6 / 91.2 / 97.0 | 82.5 / 90.6 / 96.7 | 80.7 / 91.6 / 97.0 | 81.1 / 92.8 / 97.2 |

Paired per split: gradient minus rule is -0.6 / +1.0 / +0.5 on ATRNet from SARDet (7 of 9 pairs positive, one split
-2.2 at 1 %), +0.8 / 0.0 / -0.1 on ATRNet from FAIR (5 of 9), +0.3 / 0.0 / +1.0 on FAIR chips (7 of 9): a tie within
about a point everywhere, a small but consistent 3 % edge on the SARDet pool (+0.7 / +0.9 / +1.3) and no 10 % one. Gradient minus its own
size-matched control: +6.5 / +5.5 / +1.9 (ATRNet from SARDet), +4.1 / +2.6 / +0.7 (ATRNet from FAIR), +2.6 / +2.8 /
+3.3 (FAIR chips): 27 of 27 pairs positive. SARDet chips: null, as every row (c09). Full-pool proposer check: the
gradient map centres on an annotated object 23 % of the time (rule 6 %), reaches 55.5 % of boxes (rule 59.9 %), 8.7
usable regions per scene on the 300 checked scenes (rule 29.5); on FAIR 5.1 % / 49.8 % / 13.7 (rule 1.6 % / 33.8 % / 30.0).

Reading: the third label-free finder gives the same answer as the SARMAE teacher (c11, c12, c13): placing object-sized
views on bright structure is what carries the gain on the chip transfer (on the ATRNet test each finder beats its size-matched random
control by 3 to 7 points at 1 % labels; on FAIR chips the gradient map and the teacher do, the brightness rule does
not, -0.2 at 1 %), and a finder that is three to four times as precise about annotated
objects, with a third as many regions, transfers the same. For the paper: DINOSAR's content map (the map only; its
anchor picker, crop sampler, ViT backbone and losses were not run) works no better than a pixel rule inside this view
policy, so the view policy carries the result and the
method stays cheap. A tie within about one point of the mean on three splits is a tie at this precision (95 % intervals of
about 3 points at 1 % labels), not proof of equality; across the three finders the gaps reach 1.9 points (teacher
minus rule at 1 % from the SARDet pool).
