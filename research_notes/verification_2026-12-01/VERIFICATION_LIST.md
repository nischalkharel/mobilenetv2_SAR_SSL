# Verification list (started 2026-12-01)

Goal: every comparison in the paper changes one thing only, and every number can be traced to exactly how it was made.
Status: open / doing / done. Items are added as they come up. Nischal decides the order.

| # | item | why | status |
|---|---|---|---|
| 1 | What the training crops show: plain DINO vs brightness-rule windows vs random windows, all 94,034 SARDet-100K scenes | Does the rule put more real objects into training? | done 2026-12-01 (`crop_content.md`): object in the middle 4.2 / 27.1 / 4.0 % |
| 2 | Same measure for the SARMAE and DINOSAR-map finders, and for the FAIR-CSAR tiles | Their full region files are on CRC only | open |
| 3 | The 12 px spot minimum is in frame pixels: on the 77 % of SARDet-100K pictures enlarged about 2x, enlarged speckle passes it | Shipdataset example figure | open |
| 4 | Brightness rule + UNCHANGED DINO: the rule only prepares the images (tiles cut around bright spots), then standard DINO with its own 2 + 8 crops runs on them; random tiles of the same sizes as the control; matched steps and image counts | Today rule vs plain DINO changes several things at once (crop sizes, 6 vs 10 crops per group, 3 groups per picture, batch structure, compute). Nischal 2026-12-01: "our brightness rule was just a pre dino thing", compare DINO vs brightness rule + DINO with DINO left as is | proposed, awaiting decision |
| 5 | Untested settings of the current object-window recipe: 3 groups per picture, 4 close-ups per group (DINO uses 8), 2 wide crops | Never tuned or compared; a reviewer can ask whether the result depends on them. Becomes moot for the main claim if item 4 replaces the recipe | open |
| 6 | Docstring of `SARDet/shared/ssl_data.py` says "shorter side 512"; the code scales the LONGER side to 512 | Wording in the paper must say longer side | open (write-up) |
| 7 | PC copy of `RegionSSL/regions/regions.npz` has 1 region more than the CRC file used in training (5,620,994 vs 5,620,993) | Library version difference; negligible, but the analysis files should name which copy they used | open (low) |
| 8 | Equal numbers of SSL images per pool for the key comparisons | Memory 2026-11-27 (controlled image counts) | open |
| 9 | "Plain DINO" is not one recipe. Published DINO (main_dino.py): crops by share of the image area, large 40-100 % -> 224 px, small 5-40 % -> 96 px. Our ATRNet-STAR A1 run: the same, but small crops 15-40 % (reasoned in Experiments/mobileNetv2_DINO/README.md: 5 % of a 128 px chip is smaller than a vehicle). Our SARDet-100K suite (also FAIR-CSAR, PoolComposition, RegionSSL scene mode): fixed pixel windows, 224 or 96 px x 0.75-1.33 in the 512 frame, chosen so object scale matches detection (SARDet/DESIGN.md section 4) | Nischal 2026-12-01: plain DINO should literally be the original method, or comparisons mean little. Options: rerun plain DINO on SARDet-100K (and FAIR-CSAR) with the published crop recipe as the baseline, or label the suite recipe clearly and show it is not worse | open |
| 10 | Object-window output sizes 96 / 64 px instead of DINO's 224 / 96 | No reason recorded in RegionSSL/DESIGN.md; likely the 2x enlargement cap for small spots and compute. Moot if item 4 (unchanged DINO on rule tiles) replaces the recipe | open |
