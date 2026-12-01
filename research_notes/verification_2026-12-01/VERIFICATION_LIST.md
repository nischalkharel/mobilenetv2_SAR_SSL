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
