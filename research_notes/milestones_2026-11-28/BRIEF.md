# Brief for the 2026-11-28 milestone review (written by the coordinating session)

Paper framing Nischal gave (2026-11-28):
1. SSL helps SAR (known, no novelty).
2. A 3 x 3 grid: SSL on each of ATRNet-STAR / SARDet-100K / FAIR-CSAR, tested on each of the three (same-dataset vs cross-dataset), for the standard methods (DINO, LeJEPA, SparK).
3. The same grid with our object-window training (RegionDINO object-only: views cut around label-free bright regions, whole-scene views dropped) and its size-matched random-window control.
4. The same grid with better region finders: SARMAE attention (big pretrained radar model, 'teacher') and DINOSAR's gradient content map. Puzzle: the brightness rule also boxes sea speckle, yet ties the precise finders, while size-matched random windows do not.
5. What is truly novel against current SAR research.

Tests: ATRNet-STAR chip test (40 vehicle types, accuracy %); SARDet-100K: detection (mAP, 6 classes) and a chip test cut from its boxes (saturated, ~81 % with no SSL); FAIR-CSAR chip test (22 classes, mean per-class accuracy %, objects cropped from test scenes). Labels 1 / 3 / 10 %, 3 repetitions (n in brackets).
Network: MobileNetV2 (2.2 M params), ImageNet start. All numbers are CRC A100 runs, from tracker/data/*.json (collected by tracker/collect.py).

## Every result we have, by SSL pile and test (mean at 1 / 3 / 10 % labels, (n repetitions))

### SSL: ATRNet-STAR chips  ->  test: ATRNet-STAR test
- DINO (DINO): 35.1 / 55.9 / 77.6  (n=3)
- LeJEPA (LeJEPA): 36.2 / 56.6 / 75.5  (n=3)
- SparK (SparK): 24.7 / 50.3 / 74.6  (n=3)
- CondDINO (CondDINO): 40.8 / 60.1 / 78.6  (n=3)
- CondDINO, scrambled (CondDINO, scrambled): 34.8 / 56.3 / 77.4  (n=1)
- CondDINO, 3 fields (CondDINO, 3 fields): 34.7 / 56.0 / 76.8  (n=1)
- DINO (DINO, RegionSSL engine): 34.0 / 56.2 / 77.3  (n=3)
- scene+object (RegionDINO scene+object): 33.8 / 55.8 / 77.1  (n=3)
- scene+object control (scene+object, random windows): 33.9 / 54.8 / 77.1  (n=3)
- object windows (RegionDINO object-only): 32.0 / 54.5 / 75.7  (n=3)
- object control (object-only, random windows): 30.1 / 53.0 / 76.1  (n=3)

### SSL: FAIR-CSAR tiles (500 passes unless noted)  ->  test: ATRNet-STAR test
- DINO (DINO): 22.6 / 47.5 / 74.2  (n=3)
- object windows (RegionDINO object-only): 26.8 / 50.0 / 74.7  (n=3)
- object control (object-only, random windows): 23.9 / 48.8 / 74.0  (n=3)
- teacher windows (object-only, teacher regions): 26.4 / 49.6 / 74.4  (n=3)
- teacher control (teacher-size random windows): 23.0 / 47.7 / 73.7  (n=3)
- gradient map windows (object-only, gradient regions): 27.6 / 49.9 / 74.5  (n=3)
- gradient control (gradient-size random windows): 23.5 / 47.3 / 73.8  (n=3)

### SSL: FAIR-CSAR tiles (500 passes unless noted)  ->  test: FAIR-CSAR chips
- DINO (DINO): 26.2 / 30.5 / 43.3  (n=3)
- object windows (RegionDINO object-only): 27.9 / 33.4 / 42.4  (n=3)
- object control (object-only, random windows): 27.5 / 33.8 / 42.2  (n=3)
- DINO (DINO, 500 epochs): 27.3 / 32.9 / 43.6  (n=3)
- object windows (RegionDINO object-only, 500 epochs): 28.6 / 34.0 / 43.7  (n=3)
- object control (object-only, random windows, 500 epochs): 28.8 / 32.9 / 41.5  (n=3)
- teacher windows (object-only, teacher regions, 500 epochs): 28.5 / 33.8 / 43.7  (n=3)
- teacher control (teacher-size random windows, 500 epochs): 25.0 / 31.4 / 40.8  (n=3)
- gradient map windows (object-only, gradient regions, 500 epochs): 28.9 / 34.0 / 44.7  (n=3)
- gradient control (gradient-size random windows, 500 epochs): 26.3 / 31.2 / 41.4  (n=3)

### SSL: FAIR-CSAR tiles (500 passes unless noted)  ->  test: SARDet-100K chips
- DINO (DINO): 81.1 / 92.8 / 97.2  (n=3)
- object windows (RegionDINO object-only): 82.5 / 90.6 / 96.7  (n=3)
- object control (object-only, random windows): 81.9 / 91.6 / 96.7  (n=3)
- teacher windows (object-only, teacher regions): 81.0 / 91.0 / 97.0  (n=3)
- teacher control (teacher-size random windows): 81.5 / 91.7 / 96.8  (n=3)
- gradient map windows (object-only, gradient regions): 80.6 / 91.2 / 97.0  (n=3)
- gradient control (gradient-size random windows): 80.7 / 91.6 / 97.0  (n=3)

### SSL: no SSL  ->  test: ATRNet-STAR test
- no SSL (ImageNet start, no SSL): 20.8 / 43.4 / 71.7  (n=3)

### SSL: no SSL  ->  test: FAIR-CSAR chips
- no SSL (ImageNet start, no SSL): 24.9 / 29.1 / 39.6  (n=3)

### SSL: no SSL  ->  test: SARDet-100K chips
- no SSL (ImageNet start, no SSL): 81.0 / 91.4 / 96.5  (n=3)

### SSL: no SSL  ->  test: SARDet-100K detection
- no SSL (ImageNet start, no SSL): 15.7 / 21.3 / 28.5  (n=3)

### SSL: SARDet-100K scenes  ->  test: ATRNet-STAR test
- DINO (DINO): 17.8 / 41.9 / 72.3  (n=3)
- LeJEPA (LeJEPA): 12.2 / 32.8 / 64.6  (n=3)
- SparK (SparK): 22.7 / 48.0 / 73.9  (n=3)
- scene+object (RegionDINO scene+object): 20.2 / 45.7 / 73.4  (n=3)
- scene+object control (scene+object, random windows): 17.1 / 41.5 / 72.0  (n=3)
- object windows (RegionDINO object-only): 27.2 / 49.0 / 73.7  (n=3)
- object control (object-only, random windows): 20.9 / 45.4 / 72.7  (n=3)
- ViewScale e32 (32-px windows) (ViewScale e32 (32-px windows)): 18.3 / 42.6 / 72.3  (n=3)
- ViewScale e64 (64-px windows) (ViewScale e64 (64-px windows)): 20.0 / 44.3 / 72.5  (n=3)
- ViewScale e128 (128-px windows) (ViewScale e128 (128-px windows)): 21.4 / 46.8 / 73.2  (n=3)
- ViewScale e256 (256-px windows) (ViewScale e256 (256-px windows)): 22.6 / 46.5 / 73.6  (n=3)
- ViewScale e512 (512-px windows) (ViewScale e512 (512-px windows)): 22.0 / 45.6 / 73.2  (n=3)
- teacher windows (object-only, teacher regions): 25.3 / 49.0 / 73.5  (n=3)
- teacher control (teacher-size random windows): 18.4 / 42.5 / 72.5  (n=3)
- gradient map windows (object-only, gradient regions): 26.6 / 49.9 / 74.2  (n=3)
- gradient control (gradient-size random windows): 20.1 / 44.5 / 72.3  (n=3)
- DINO (DINO, land sources only): 15.8 / 40.6 / 72.1  (n=3)
- DINO (DINO, sea sources only): 16.4 / 42.5 / 72.0  (n=3)
- DINO (DINO, dense scenes only): 16.9 / 42.3 / 72.0  (n=3)
- DINO (DINO, sparse scenes only): 15.6 / 40.3 / 72.2  (n=3)
- DINO (DINO, random half of the pool): 17.4 / 42.9 / 72.1  (n=3)

### SSL: SARDet-100K scenes  ->  test: FAIR-CSAR chips
- DINO (DINO): 22.7 / 27.7 / 36.8  (n=3)
- object windows (RegionDINO object-only): 26.6 / 31.9 / 40.9  (n=3)
- object control (object-only, random windows): 25.8 / 29.2 / 40.7  (n=3)

### SSL: SARDet-100K scenes  ->  test: SARDet-100K chips
- DINO (DINO): 82.2 / 92.1 / 97.0  (n=3)
- LeJEPA (LeJEPA): 81.3 / 90.9 / 96.5  (n=3)
- SparK (SparK): 82.3 / 90.6 / 96.7  (n=3)
- scene+object (RegionDINO scene+object): 82.4 / 91.5 / 97.1  (n=3)
- scene+object control (scene+object, random windows): 83.6 / 91.3 / 97.2  (n=3)
- object windows (RegionDINO object-only): 82.4 / 91.9 / 96.8  (n=3)
- object control (object-only, random windows): 80.5 / 92.1 / 97.3  (n=3)
- teacher windows (object-only, teacher regions): 82.0 / 91.4 / 97.2  (n=3)
- teacher control (teacher-size random windows): 80.4 / 90.2 / 96.8  (n=3)
- gradient map windows (object-only, gradient regions): 81.8 / 91.9 / 97.1  (n=3)
- gradient control (gradient-size random windows): 81.9 / 91.8 / 96.9  (n=3)

### SSL: SARDet-100K scenes  ->  test: SARDet-100K detection
- DINO (DINO): 16.0 / 21.6 / 28.3  (n=3)
- LeJEPA (LeJEPA): 16.8 / 21.5 / 27.6  (n=3)
- SparK (SparK): 16.4 / 21.9 / 29.2  (n=3)
- CondDINO (CondDINO (source + polarization)): 15.9 / 21.6 / 28.3  (n=3)
- CondDINO, permuted (CondDINO, permuted): 16.3 / 21.7 / 28.3  (n=3)
- object windows (RegionDINO object-only): 17.3 / 22.7 / 29.8  (n=3)
- object control (object-only, random windows): 17.5 / 22.9 / 29.6  (n=3)
- ViewScale e32 (32-px windows) (ViewScale e32 (32-px windows)): 15.9 / 21.4 / 28.4  (n=1)
- ViewScale e64 (64-px windows) (ViewScale e64 (64-px windows)): 17.0 / 21.6 / 28.3  (n=1)
- ViewScale e128 (128-px windows) (ViewScale e128 (128-px windows)): 17.2 / 22.2 / 29.4  (n=1)
- ViewScale e256 (256-px windows) (ViewScale e256 (256-px windows)): 17.4 / 22.2 / 29.7  (n=1)
- ViewScale e512 (512-px windows) (ViewScale e512 (512-px windows)): 17.0 / 22.1 / 28.7  (n=1)
- teacher windows (object-only, teacher regions): 16.9 / 22.5 / 29.8  (n=1)
- teacher control (teacher-size random windows): 16.2 / 21.8 / 28.9  (n=1)
- scene+object (RegionDINO scene+object): 16.9 / 22.3 / 28.9  (n=3)
- scene+object control (scene+object, random windows): 16.3 / 22.2 / 29.2  (n=3)

## Not run (gaps in the 3 x 3 grid)
- SSL on ATRNet-STAR chips -> SARDet-100K detection and -> FAIR-CSAR chips: nothing yet (the backbones exist; only fine-tunes needed).
- LeJEPA and SparK with SSL on FAIR-CSAR: no SSL runs at all (all three tests).
- LeJEPA and SparK from SARDet-100K -> FAIR-CSAR chips: backbones exist, fine-tunes not run.
- SSL on FAIR-CSAR -> SARDet-100K detection: not run (only the saturated SARDet chip test).
- Finders: SARMAE/gradient finders with SSL on ATRNet-STAR chips not run; gradient finder on SARDet detection not run; SARMAE finder on detection only 1 repetition; SARMAE/gradient from SARDet -> FAIR chips not run.
- No oracle finder (windows on the annotated boxes) and no 'bright but not object' control.

## Where to read more
- tracker/web/story_data.js (findings with why / caveats / prior work), tracker/web/plain.js (plain summary), RESEARCH_STATUS.md, each study's DESIGN.md (RegionSSL, TeacherRegions, GradientRegions, PoolComposition, FAIR_chips, ViewScale, SARDet_to_ATR, SARDet_chips).
- Previous novelty check: reports/SAR SSL novelty check.md and research_notes/SAR SSL novelty check/ (2026-11-25; DINOSAR scooped content-aware SAR crops).
- Finder statistics already measured (unweighted region counts): SARDet 300 scenes, region centre on an annotated object: rule 6-7 %, SARMAE 12 %, gradient map 23-24 %; boxes reached ~56-62 % for all. FAIR tiles: 1.6 / 3.8 / 5.1 %. Random wide views on SARDet hold no bright structure 27 % of the time (small views 42 %); FAIR 13 / 20 %.
- RegionDINO samples K regions per image with weight sqrt(area) after dropping regions under min_object_px; all views of one sampled region (2 object-global + m object-local) are cut around that same region; the random control draws extents/aspects from the pooled weighted size distribution of real regions at random places (RegionSSL/rssl/region_data.py).