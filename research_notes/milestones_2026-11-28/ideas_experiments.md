# Ideas and experiments for the paper (milestone review, 2026-11-28)

Written by a review agent from BRIEF.md, RESEARCH_STATUS.md, the Story page data, the idea box, the six study
DESIGN files and the code (RegionSSL engine, SARDet engine, the fine-tune wrappers). Nothing here has been run.
All numbers are means over three repetitions at 1 / 3 / 10 % labels, from the BRIEF.

## How the costs were estimated

Measured from run records on disk (tracker/data/runs.json and FAIR_chips/outputs/ssl/*/run_info.json):

| job | A100 GPU-hours |
|---|---|
| plain DINO, SARDet-100K pool, 146,900 steps | 7.0 to 7.2 (one slow node 23) |
| object-only RegionDINO or a random-window control, SARDet-100K pool | 5.2 to 5.4 |
| scene+object RegionDINO, SARDet-100K pool | 10 |
| LeJEPA / SparK, SARDet-100K pool | 15 / 16 (first runs up to 24 to 25) |
| plain DINO / object-only, FAIR-CSAR tiles, 500 epochs (148,500 steps) | 7.5 / 5.6 |
| DINO / object-only on ATRNet-STAR chips, RegionSSL engine | 5 to 7 / 6 |
| one ATRNet-STAR fine-tune (one budget, one repetition) | about 2.5 minutes |
| one FAIR-CSAR or SARDet chip fine-tune | about 8 minutes |
| one SARDet-100K detection fine-tune | about 35 minutes measured (budget about 1 h) |

So one new SSL variant on one pool, three repetitions, is about 16 GPU-h (object-window recipes) to 22 GPU-h (plain
DINO) to 48 GPU-h (SparK / LeJEPA). Its fine-tunes cost about 0.4 GPU-h on ATRNet-STAR, 1.2 GPU-h on FAIR-CSAR chips,
and 5 to 9 GPU-h on SARDet-100K detection (9 fine-tunes each: 3 budgets x 3 repetitions).

Useful facts for sizing: the ATRNet-STAR labeled sets hold 652 / 1,961 / 6,542 chips, so the fine-tune at 1 % labels is
only about 300 optimizer steps (30 epochs, batch 64, one learning rate for backbone and head). Every fine-tune already
writes per-chip test predictions (eval_test/predictions.csv), so paired statistics need no new GPU time.

Tags: **[NEW]** = could be a new contribution (no published paper we know of does it, and the result would be
interesting either way); **[ENG]** = an engineering improvement or a required check, not a claim of its own.

---

## List 1: experiments that make the claims stronger or close reviewer holes (ranked)

### 1. Statistics from the predictions we already have, then fine-tune seeds on the headline comparisons [ENG]

- **What changes:** (a) A small analysis script that reads every predictions.csv and computes, per comparison, a
  paired bootstrap over test chips within each repetition plus a test across the three repetitions (or a mixed model
  with repetition as a random effect). (b) Two extra fine-tune seeds (1 and 2) for the comparisons the paper leans on:
  no SSL, plain DINO, object-only, its random control, the gradient-map and SARMAE finders and their controls, on the
  ATRNet-STAR test from both scene pools and on the FAIR-CSAR chips.
- **Why, given our numbers:** the paper's biggest claims are large (object-only from SARDet-100K +9.4 over DINO at 1 %,
  placement +6.3), but the finer ones are not: placement from FAIR-CSAR +2.8 / +1.2 / +0.7, the finder ties within
  about a point, the three random controls on the ATRNet-STAR test spread 2.5 points (20.9 / 18.4 / 20.1) and 3.8 on
  the FAIR chips. The fine-tune seed is fixed today and the Story page lists "no formal statistical tests" as a limit.
  A reviewer will ask first.
- **Risk:** some 1 to 2 point claims may lose significance. That is information, not a loss: the paper can then
  state ties honestly.
- **Cost:** (a) zero GPU, about a day of coding. (b) about 12 key settings x 9 fine-tunes x 2 seeds on ATRNet-STAR,
  about 9 GPU-h; about 8 settings on FAIR chips, about 19 GPU-h. Script: SARDet_to_ATR/finetune_atr.py and
  FAIR_chips/finetune_chips.py with the seed overridden (config key train.seed).
- **Smallest test:** part (a) alone on the existing predictions for the 27-of-27 and 18-of-18 claims.
- **Order note:** decide the fine-tune protocol first (List 2, item 1). If it changes, run the seeds under the new
  protocol only.

### 2. Fill the 3 x 3 grid with fine-tunes of backbones that already exist [ENG, required for the framing]

Every gap below needs only fine-tunes; the backbones are on CRC.

| gap in the grid | backbones | cost |
|---|---|---|
| SSL on ATRNet-STAR chips -> FAIR-CSAR chips | DINO, LeJEPA, SparK (and object-only + control on chips) | about 6 GPU-h |
| SSL on SARDet-100K -> FAIR-CSAR chips for LeJEPA, SparK, SARMAE finder, gradient finder (+ their controls) | 6 backbones | about 7 GPU-h |
| SSL on FAIR-CSAR -> SARDet-100K detection | DINO, object-only, control (then the two finders) | 16 to 27 GPU-h (core three), up to 60 with finders |
| SSL on ATRNet-STAR chips -> SARDet-100K detection | DINO, LeJEPA, SparK | 16 to 27 GPU-h |
| gradient finder on detection (3 repetitions) and SARMAE finder repetitions 2 and 3 | 4 backbones | 20 to 35 GPU-h |

- **Why:** the paper's own framing is a 3 x 3 grid; reviewers will notice empty squares. The SARDet chip test is
  saturated (no SSL already 81 % at 1 %, all methods within noise), so FAIR -> SARDet has no informative test today;
  detection is the only one. The reverse direction (chips -> other chips) also answers the open "why is placement
  weaker on FAIR chips" question in RESEARCH_STATUS.
- **Prediction to write down first:** chip-trained backbones transfer to FAIR chips above no SSL (DINO on chips
  peaks inside the vehicle box 81 to 87 %), and do nothing for detection (everything except small views does nothing
  for detection: DINO 16.0 vs no SSL 15.7 at 1 %).
- **Risk:** detection is expensive and probably null. Run the classification gaps first (about 13 GPU-h), detection
  for the core three FAIR backbones next.
- **Code:** add the chip backbones to FAIR_chips/finetune_chips.py's method list and SARDet_to_ATR/find_backbone.py
  (a few lines each); detection uses SARDet/crc/finetune.sbatch unchanged.

### 3. A "placement ladder": oracle windows, bright-but-not-object windows, random-but-non-empty windows [NEW]

This is the experiment that answers the BRIEF's puzzle (the brightness rule also boxes sea speckle, ties precise
finders, yet size-matched random windows lose by 3 to 7 points).

- **What changes:** three new region files fed to the unchanged object-only recipe on the SARDet-100K pool (the pool
  with the largest placement effect), plus one control:
  1. **Oracle:** regions = the annotated boxes (positions only; class never read). Upper bound on placement.
  2. **Oracle-size random control:** random places, the oracle's size distribution (annotated ships have a median
     longer side of 37 px, aircraft 79, against 10 px for brightness regions, so the oracle's windows are much larger
     and need their own size control; ViewScale says size alone moves the result).
  3. **Bright but not object:** the brightness rule's regions with every region whose box touches an annotated box
     removed (93 % of the rule's regions already miss objects, so this keeps most of them).
  4. **Random but non-empty:** the existing random control with rejection sampling: redraw a window until it overlaps
     at least one brightness region (or has at least 1 % bright pixels). Same sizes, random places, never empty.
- **Why, given our numbers:** a mechanism is already hinted at. DINO's own views on SARDet-100K are background-only
  27 % (global) and 42 % (local) of the time, on FAIR-CSAR 13 % and 20 %; the placement gain on the ATRNet-STAR test
  is +6.3 from SARDet-100K and +2.8 from FAIR-CSAR at 1 %. Placement gain roughly tracks the empty-view share. Three
  finders with 6 %, 12 % and 23 % object precision all tie. If "random but non-empty" recovers the rule's 27.2 and
  "bright but not object" ties it too, the claim becomes: **what the windows need is non-empty bright structure, not
  objects**. That is a clean, surprising and cheap rule nobody has published (Jha and Tuytelaars note that no paper
  varies size and placement independently; DINOSAR has no same-size control). If the oracle is far above the rule
  (say 32+ at 1 %), there is real headroom for better finders and the "finders tie" claim gets a ceiling.
- **Risk:** low scientific risk (every outcome is publishable inside the paper). Caveat to state: SARDet-100K labels
  six classes only, so "not object" means "not an annotated object"; unannotated vehicles and buildings remain.
- **Cost:** 4 variants x 3 repetitions x 5.3 GPU-h = about 64 GPU-h, plus fine-tunes on ATRNet-STAR (about 2 GPU-h)
  and FAIR chips (about 5 GPU-h). Code: a CPU script that writes the region file with RegionSSL/rssl/regions.py's
  save() from the COCO boxes (oracle) or filters regions.npz (bright-not-object); about 20 lines in
  RegionSSL/rssl/region_data.py random_box() for the rejection sampler (new region_source value, the same pattern as
  ViewScale's "fixed").
- **Smallest test (zero GPU, do it first):** run RegionSSL/pool_hit_rate.py's measurement on the random control's own
  windows (not DINO's) and on the rule's windows. If the control windows are empty, say, 40 to 50 % of the time and
  the rule's almost never, the ladder's prediction is sharp. Then run "random but non-empty" alone (16 GPU-h).

### 4. A public SAR foundation model fine-tuned on our splits, plus a CPU cost table [ENG, reviewers expect it]

- **What changes:** fine-tune SARMAE ViT-B (86 M parameters; weights already on CRC from the finder study) on the
  ATRNet-STAR 1 / 3 / 10 % sets and the FAIR-CSAR chips, 3 repetitions each, with the standard MAE fine-tune recipe
  (layer-wise learning-rate decay, its own learning rate; documented as its own tuned recipe, not ours). Add an
  ImageNet ResNet-50 fine-tuned with our recipe as the "bigger CNN, no SAR SSL" point. Measure parameters, MACs and
  single-chip CPU latency for MobileNetV2, ResNet-50 and ViT-B on the PC (SARDet/shared/model_cost.py covers the
  detector; extend it to the classifier).
- **Why:** the Story page's limits say 35 % at 1 % cannot be placed next to published results, and the paper's
  pitch is compact models. SARMAE never saw ATRNet-STAR or FAIR-CSAR, so both tests are clean for it (SARDet-100K is
  not: SAR-1M contains it). Published hints say MAE-style foundation models are weak frozen and need fine-tuning
  (DINOSAR's table: SARMAE frozen k-NN 46.9 on SOC-40), so the fine-tuned number is the fair one.
- **Risk:** SARMAE may beat MobileNetV2 by a lot at 1 %. That is still the right table: "X points below a model 40
  times larger and N times slower on CPU" is the compact-model argument.
- **Cost:** about 1 GPU-h on ATRNet-STAR, about 2 on FAIR chips, about 1 day of coding (a ViT fine-tune wrapper
  around TeacherRegions/sarmae_code), CPU timing on the PC.
- **Smallest test:** ATRNet-STAR 1 %, repetition 1, SARMAE vs ResNet-50 vs our best MobileNetV2.

### 5. Test the upscaling explanation of SARDet-100K's negative transfer [NEW if positive]

- **What changes, two runs:**
  - **(a) Degrade FAIR-CSAR the way SARDet-100K is degraded:** a pool variant that loads each native 512-px FAIR tile,
    downsizes it to 256 and upsizes it back to 512 (bilinear, the same resize the SARDet loader applies to its
    256-px pictures). Plain DINO, 500 epochs, 3 repetitions, tested on ATRNet-STAR chips. Optionally object-only on
    the same degraded tiles.
  - **(b) Single-source pool inside SARDet-100K:** plain DINO on SAR-AIRcraft only (13,581 scenes; Gaofen-3, 1 m,
    native 512 px, the one SARDet-100K source that matches FAIR-CSAR in sensor, resolution and size), matched steps.
- **Why, given our numbers:** plain DINO from FAIR-CSAR transfers +1.8 / +4.1 / +2.4 above no SSL; from every
  SARDet-100K subset it transfers below no SSL at 1 % (15.6 to 17.4 vs 20.8), whatever the content (dense, sparse,
  land, sea, random half). The one property every subset keeps and FAIR lacks: 78 % of SARDet-100K pool images are
  smaller than 512 px and stretched to 512 (I counted from SARDet/data/ssl_pool.csv: only 20,587 of 94,034 are
  natively 512 or larger, 13,581 of them SAR-AIRcraft). Stretching doubles the speckle grain, so whole-scene DINO may
  learn a texture that ATRNet-STAR chips never show. Object windows care less about texture, which would also
  explain why they fix the sign.
- **Reading:** (a) turning FAIR's positive transfer negative is a direct causal test of one factor with everything
  else fixed; (b) a positive SAR-AIRcraft result says "a clean single-sensor native archive is fine; the mixture or
  the stretching hurts". Together they settle most of the "archive cause" question the Story page leaves open.
- **Risk:** both could be null (then the sensor-and-resolution mix is the remaining candidate). (b) also changes
  content (airports only), so it is weaker than (a).
- **Cost:** (a) 3 x 7.5 = 22 GPU-h (+17 for object-only); (b) 3 x 7 = 21 GPU-h; fine-tunes about 1 GPU-h. Code: (a) a
  pool class next to FAIRTilesPool in RegionSSL/rssl/pools.py (about 15 lines); (b) a subset list like
  PoolComposition/make_pool_lists.py's, epochs = 146,900 / 212 steps per epoch, about 693.
- **Smallest test:** (a) alone. It is the cleanest single-factor test in the whole archive question.

### 6. Frozen evaluation (k-NN and linear probe) of every exported backbone [ENG]

- **What:** for every backbone, frozen features on the ATRNet-STAR and FAIR-CSAR chips, k-NN (k = 20) and a linear
  probe on the same 1 / 3 / 10 % sets.
- **Why:** it separates "better features" from "better fine-tune dynamics" (with 300 steps at 1 %, the fine-tune
  could be hiding or creating differences), and DINOSAR reports frozen k-NN on SOC-40 (random crops 11.8, its crops
  19.8 at 5 epochs with ViT-S), which gives one external comparison for free. SARDet/shared/probes.py already exists.
- **Cost:** about 2 to 3 GPU-h for about 60 backbones. Smallest test: the six headline backbones.

### 7. Operating-condition shift (ATRNet-STAR EOC scene and depression) with the cross-dataset backbones [NEW-ish]

- **What:** build the ATRNet-STAR EOC-scene and EOC-depression labeled sets (TODO.md section 7 already did the
  overlap check), fine-tune no SSL, DINO and object-only from both scene pools, and the random controls, on the EOC
  training condition, test on the shifted condition. Add a vehicle-removed test (fill the annotated box with nearby
  clutter) to put a number on background shortcuts.
- **Why:** the backbones trained on SARDet-100K or FAIR-CSAR have never seen any ATRNet-STAR image, so they are clean
  here (the chip-trained ones are not: about two thirds of every EOC test set is in their SSL pool). Object-only
  training moves the network's peak response onto the vehicle (56 to 62 % vs 17 to 19 % for plain DINO on chips); EOC
  scene shift is exactly where that should pay, and published foundation models are weakest there (best 48.3). Also
  sponsor interest (Brittany: depression angle, scene).
- **Risk:** a manifest-building day; gains may be small.
- **Cost:** about 3 GPU-h per EOC condition (fine-tunes only) plus re-runs that save weights for the vehicle-removed
  test (the fine-tune folders keep predictions but no weights locally).

### 8. Equal numbers of unlabeled images per pool [ENG, Nischal's to-do]

- **What:** plain DINO and object-only on a random 19,036-scene subset of SARDet-100K (FAIR-CSAR's tile count) at
  500 epochs (148,500 steps), and plain DINO on 19,036 ATRNet-STAR chips at matched steps. Then all three pools have
  the same images, steps and passes per image.
- **Why:** the Story page caveat "steps matched, repetitions per picture not" sits under every cross-pool comparison
  (FAIR 500 passes on 19k tiles, SARDet 100 passes on 94k). The random-half result (47k scenes, 200 passes: 17.4 vs
  17.8 whole pool) predicts that this changes nothing, which would remove the caveat in one sentence.
- **Cost:** about 37 GPU-h (DINO + object-only on SARDet) + 15 to 21 GPU-h (ATRNet chips). Subset list as in
  PoolComposition.

### 9. Full-label budget on the key backbones, both chip tests [ENG]

- **What:** fine-tune no SSL, DINO, object-only and the best finder at 100 % labels on ATRNet-STAR and FAIR-CSAR chips.
- **Why:** reviewers ask whether SSL gains vanish at full labels (the 10 % gains are already within a point:
  73.7 vs 72.3); FAIR-CSAR chips need one published-style number for calibration (limit on the Story page).
- **Cost:** about 25 minutes per ATRNet-STAR fine-tune at 100 %, about 10 GPU-h in all.

### 10. Second compact architecture on the key setting [ENG, sponsor request since 2026-10-19]

- **What:** MobileNetV3-Large or EfficientNet-B0 (both have torchvision ImageNet weights), SSL on SARDet-100K: plain
  DINO, object-only, random control; tested on ATRNet-STAR and FAIR chips.
- **Why:** "is it MobileNetV2-specific?" Small-model literature (SSLight) predicts crop policy matters most for the
  smallest networks, so a slightly larger second model is also a first data point on size.
- **Cost:** about 50 to 60 GPU-h SSL plus a few days of code (shared/backbone.py and the export contract assume
  MobileNetV2's features.* names; the fine-tune model builder too).

### 11. Separate the SSL seed from the labeled draw [ENG]

- **What:** for plain DINO, object-only and the control on SARDet-100K, two extra SSL seeds on repetition 1's labeled
  set.
- **Why:** each repetition today changes the SSL seed and the labeled draw together; reviewers who know DINO ask how
  much the SSL seed alone moves things.
- **Cost:** 6 runs, about 35 GPU-h. Lower priority than items 1 and 3.

### 12. LeJEPA and SparK on FAIR-CSAR tiles [ENG, completes the method x pool grid]

- **What:** the two missing SSL methods on the FAIR tiles at 148,500 steps, tested on all three chip tests.
- **Why:** the paper's framing step 2 is the 3 x 3 grid for all three standard methods; also tells whether SparK's
  "exception" (positive from SARDet-100K: 22.7 vs 17.8 for DINO at 1 %) is pool-dependent.
- **Cost:** about 95 GPU-h, plus code (LeJEPA and SparK live on the SARDet engine, which reads only the SARDet pool;
  the FAIR pool lives in the RegionSSL engine). If budget is short, run SparK only (about 48 GPU-h).

### Not recommended now
- Finders with SSL on ATRNet-STAR chips: object views already lose on chip pools (32.0 vs 34.0 for the same engine's
  DINO; plain DINO already looks at the vehicle 81 to 84 % of the time). Little to learn.
- A random-start-then-SSL control: only needed if the paper claims something about the ImageNet start; it does not.

---

## List 2: ideas that could raise the compact network's accuracy (ranked)

### 1. Fix the fine-tune for tiny label budgets [ENG, cheapest possible gain]

- **What changes:** in the shared fine-tune config (SARDet_to_ATR/config_finetune.json, FAIR_chips/config_finetune.json,
  both read by Experiments/mobileNetv2_DINO/train_supervised.py): (a) linear probe first, then full fine-tune
  (LP-FT), or (b) backbone learning rate 0.1 x the head's, and (c) a fixed number of steps instead of 30 epochs at 1 %
  (today about 300 steps). Choose on the validation set (800 chips), never the test set.
- **Why, given our numbers:** a random new head at learning rate 5e-4 on a pretrained backbone for 300 steps is the
  setting where LP-FT papers report feature distortion. The SSL gains are largest exactly at 1 % (+14 in-domain) and
  shrink with more labels; if the fine-tune damages features, the measured gains understate the backbones. The
  SparK in-domain number (24.7, weak) and LeJEPA's cross-dataset 12.2 could partly be fine-tune effects.
- **Risk:** it may lift no-SSL as much as SSL (then the gaps stay and only absolute numbers rise). Any change must be
  applied to every method and re-run (about 15 GPU-h for the whole ATRNet-STAR table, cheap).
- **Cost:** smallest test about 3 GPU-h: 4 fine-tune recipes x 4 backbones (no SSL, in-domain DINO, object-only from
  SARDet-100K, gradient finder from FAIR-CSAR) x 1 % x 3 repetitions.
- **Do it before** the fine-tune seeds (List 1 item 1) and the final protocol re-run.

### 2. Archive first, then in-domain chips (staged SSL), and the small in-domain pool case [partly NEW]

- **What changes:** start the in-domain chip SSL (DINO on ATRNet-STAR chips) from the object-only backbone trained on
  SARDet-100K or FAIR-CSAR instead of from ImageNet. Second step: the same with only 10 % of the unlabeled chip pool
  (6,500 chips), where archive pretraining should matter most.
- **Why, given our numbers:** object-only gets 27.2 at 1 % from an archive with zero ATRNet-STAR images; in-domain
  DINO gets 35.1. The archive teaches "bright object vs clutter" (maps: peak in box 56 to 62 %), the chips teach the
  vehicle classes. Hierarchical pretraining (HPT) found staged SSL helps on 15 of 16 optical datasets, but nobody has
  shown it for a compact SAR network or with an object-window archive stage. The small-pool case is the realistic
  deployment story (new sensor, few unlabeled chips, big public archives).
- **Risk:** the chip stage may simply overwrite the archive stage (then no gain at the full pool; the small-pool case
  is where to look).
- **Cost:** code: an init-from-backbone option in RegionSSL/rssl/regiondino.py (today always ImageNet;
  MobileNetV2Backbone(imagenet_init=True)) and the run record; about 20 lines. SSL: 3 x 6 = 18 GPU-h for the full
  pool; the small-pool pair (ImageNet start and archive start) about 36 GPU-h at matched steps.
- **Smallest test:** archive-start chip DINO, full pool, 3 repetitions, against the engine's existing chip DINO
  (34.0 / 56.2 / 77.3).

### 3. Object windows with more context (a wider zoom range around each region) [ENG with insight]

- **What changes:** config only. In the object-only config, widen obj_global_zoom from [1.4, 2.2] to, for example,
  [1.4, 5.0] (teacher views sometimes see the region with several times its size in context), and test a second
  setting with obj_local_zoom also widened. Everything else equal.
- **Why, given our numbers:** with region extents of median 10 px, most object windows hit the 48-px floor, so the
  network almost never sees a bright object inside a large context. ViewScale shows bigger random windows help up to
  256 px (+0.6 at 32 px to +4.9 at 256 px over DINO at 1 %), and the size tail matters even inside random controls
  (SARMAE-size control, 95 % of windows under 44 px: 18.4; brightness-size control, tail to 70 px: 20.9). Placement
  and size were never combined at the larger sizes; if the two levers add, 27 could become 30+. The ATRNet-STAR chips
  themselves are a vehicle with context, not a tight crop.
- **Risk:** too much context brings back the scene effect (scene+object lost most of the gain: 20.2). Keep the window
  centred on the region so it is never empty.
- **Cost:** 3 x 5.3 = 16 GPU-h per setting on SARDet-100K; fine-tunes about 0.4 GPU-h (ATRNet) + 1.2 (FAIR chips) +
  optionally detection (where size, not placement, mattered).
- **Smallest test:** one widened setting, SARDet-100K pool, tested on ATRNet-STAR.

### 4. SparK's masked reconstruction together with object windows [NEW question]

- **What changes, cheapest first:** (a) sequential: start object-only DINO from the SparK backbone trained on
  SARDet-100K (uses the init option of item 2); (b) region-centred SparK: SparK's single 224-px input cut as a window
  centred on a brightness region (window 3 to 5 times the region, at least 64 px) and resized to 224, so the input
  looks like an ATRNet-STAR chip upscaled to 224 (which is how chips enter the fine-tune).
- **Why, given our numbers:** SparK is the only plain method that transfers positively from SARDet-100K (22.7 vs 17.8
  for DINO at 1 %), keeps its response on objects in scenes (27 to 33 % vs 8 to 11 %), and has the best scene-trained
  detection without windows (29.2 at 10 %). Object-only DINO wins the chip transfer. The two may learn different
  things (local structure vs object invariance). Our own literature check lists "does guided view selection help
  masked objectives differently" as open, and AttMask found guided selection helps masked objectives more than DINO.
  The Story page notes the object-window recipe was given only to DINO.
- **Risk:** SparK is the weakest method on chip pools (24.7 in-domain), so (b) may land near SparK's ceiling; (a) may
  show the DINO stage overwrites SparK. A true joint loss (shared encoder, SparK's sparse convolutions plus DINO's
  dense pass, fp32 vs fp16, LAMB vs AdamW) is heavy engineering: do it only if (a) shows complementarity.
- **Cost:** (a) 16 GPU-h; (b) about 48 GPU-h plus a dataset wrapper on the SARDet engine for one region-centred view.
- **Smallest test:** (a), tested on ATRNet-STAR and detection repetition 1.

### 5. LeJEPA with object windows [NEW for generality, possible accuracy gain]

- **What changes:** port LeJEPA's loss (SARDet/LeJEPA_SARDet/lejepa_lib) into the RegionSSL engine as a second method
  on the same object views (replace the DINO head and loss with LeJEPA's projector and its regularizer).
- **Why, given our numbers:** LeJEPA is the best method on chip pools at 1 % (36.2) and the worst from scenes (12.2,
  8 points below no SSL). If object windows turn scene archives into chip-like data, LeJEPA should benefit most:
  the biggest possible demonstration that the view policy, not the method, is what fails on scenes. Closes the limit
  "only plain DINO was given the object-window recipe".
- **Risk:** port work; LeJEPA's view count assumptions may differ from 3 regions x 6 views.
- **Cost:** about 1.9 x DINO compute, so about 10 GPU-h per run, about 30 GPU-h for 3 repetitions, plus 2 to 3 days of
  code and a smoke test.

### 6. Mix pools for object-only training (SARDet-100K + FAIR-CSAR) [ENG]

- **What:** one pool = the union of both archives (113k images, both region files exist), object-only recipe, matched
  steps, then also the 3x-steps version.
- **Why:** object-only is near 27 at 1 % from either archive alone (27.2 / 26.8; gradient finder from FAIR 27.6), and
  the two archives differ in sensors and content; foundation-model reports say pool composition drives chip accuracy.
- **Risk:** likely +0 to +2 only. Cost: a union pool class (small) and 16 GPU-h.

### 7. Distill a large SAR model into MobileNetV2 on object windows [NEW question, gated]

- **What:** the planned but never-built second phase of the finder study: student pooled feature -> small projector ->
  cosine to the frozen teacher's embedding of the same object window, alone and added to the object-only DINO loss.
  This answers "does where to look carry information that what the teacher thinks does not".
- **Why:** the paper's focus is teaching small models better; three finders tie, so the teacher's localization buys
  nothing, but its features have not been tried.
- **Risk:** high. SARMAE is a masked autoencoder and weak frozen (published frozen k-NN 46.9 on SOC-40). A stronger
  teacher (DINOSAR ViT-B, frozen k-NN 77.0) must first be checked for ATRNet-STAR in its pretraining pool and for
  released weights.
- **Gate (minutes of GPU):** frozen k-NN and linear probe of the teacher on our ATRNet-STAR 1 % set (List 1 item 6).
  If the teacher's frozen features are not clearly better than our object-only MobileNetV2's frozen features, stop.
- **Cost if it passes:** teacher forward on the object-global views only, about 10 to 15 GPU-h per run, about 40 GPU-h
  for 3 repetitions; 2 to 3 days of code.

### 8. Semi-supervised fine-tuning on the same unlabeled chips (FixMatch-style) [ENG]

- **What:** at 1 % labels, add a pseudo-label consistency loss on the unlabeled ATRNet-STAR training chips during
  fine-tuning (the same chips the in-domain SSL already used, so no new information enters).
- **Why:** at 16 labeled chips per class, semi-supervised fine-tuning usually adds more than any SSL recipe change; it
  makes the deployment number much better.
- **Risk:** it is a different protocol and must be reported as an add-on, never mixed into the SSL comparison; not
  novel. Cost: about 3 GPU-h for one repetition, three backbones.

### 9. Longer SSL schedules [ENG, low expected value]

- **Evidence for:** FAIR-CSAR 29,700 -> 148,500 steps lifted DINO on FAIR chips from 26.2 / 30.5 / 43.3 to 27.3 /
  32.9 / 43.6. **Evidence against:** that was an under-trained run (loss 4.6); the SARDet-100K and chip runs already
  ran 102k to 147k steps and their losses are flat over the last 20 % (object-only 1.02 -> 1.01). Small-model SSL
  papers do report gains from much longer training on chips.
- **Smallest test:** in-domain chip DINO at 300 epochs (about 21 GPU-h per run). Run only if budget is left.

### 10. Test-time flip averaging [ENG, trivial]
Average predictions over the horizontal flip at test time (the fine-tune already trains with flips). Zero training
cost, usually a few tenths of a point; apply to every method or none.

### Not recommended
- Object windows on ATRNet-STAR chips at another zoom: chips already hold the object (plain DINO peaks in the box 81
  to 87 % of the time), object views lowered that to 43 to 55 % and cost 2 points; the scene+object variant on chips
  equals DINO (33.8 vs 34.0). Nothing left to fix.
- Metadata-grouped DINO (+5.7 on chips) made label-free: the gain came from the viewing-angle field, which is not
  known for an unlabeled field chip; parked by Nischal; only with a new label-free angle estimate.
- Dropped ideas (blind 2 x 2 tiles of SARDet-100K, shadow-pair SSL) stay dropped: nothing above gives them a new reason.

---

## Which ideas could be a new contribution

| idea | why it could be new |
|---|---|
| Placement ladder (List 1, item 3) | turns "finders tie" into a mechanism: non-empty bright structure vs objects vs oracle, with size held fixed; no published crop-placement study runs this |
| Upscaling test (List 1, item 5) | would be the first causal explanation of scene-to-chip negative transfer in SAR, and a practical rule for building SSL archives |
| EOC with archive-trained backbones (List 1, item 7) | object-window SSL as a fix for background shortcuts under scene shift, on clean (never-seen) data |
| Staged archive -> chips SSL with a small chip pool (List 2, item 2) | HPT exists for optical; the compact SAR, small-unlabeled-pool version with object windows does not |
| SparK + object windows (List 2, item 4) | answers the open "guided views for masked objectives" question |
| LeJEPA + object windows (List 2, item 5) | shows the view policy, not the method, is what fails on scenes |
| Distillation vs regions (List 2, item 7) | separates "where to look" from "what the teacher knows" for a compact student |

Everything else is engineering or a required check: still worth doing, but not a claim.

## Suggested order and budget

1. Zero-GPU first: statistics from predictions.csv; empty-window rates of the random controls; the fine-tune
   protocol check (3 GPU-h). Freeze the fine-tune protocol.
2. Cheap fine-tune bundle (about 30 GPU-h): grid gaps for classification, frozen evaluation, SARMAE and ResNet-50
   references with the CPU table, fine-tune seeds on the headline comparisons.
3. Placement ladder (about 70 GPU-h) and the degraded-FAIR upscaling test (about 22 to 40 GPU-h) in parallel.
4. Then, by what those show: context-zoom object windows (16), staged archive -> chips (18 to 54), SparK sequential
   (16), detection grid gaps (30 to 60), equal-count pools (50), second architecture (60).

## TL;DR

**What this note does:** lists what would make the paper harder to attack, and what could make the small network
more accurate, using our measured numbers.

**Top 3 to run next, and why:**
1. **The placement ladder (about 70 GPU-h).** Oracle windows, bright-but-not-object windows and never-empty random
   windows, each through the same object-window recipe. It explains the central puzzle (a cheap brightness rule that
   also boxes sea speckle ties expert finders, while random windows lose by 3 to 7 points). Our numbers already hint
   at the answer: placement is worth +6.3 from SARDet-100K, where 42 % of small random views are empty, and +2.8 from
   FAIR-CSAR, where 20 % are. Any outcome is a new, clean finding.
2. **The cheap fine-tune bundle (about 30 GPU-h).** Fill the grid squares that need only fine-tunes, fine-tune SARMAE
   and ResNet-50 on our splits with a CPU latency table, add frozen k-NN, and add fine-tune seeds plus proper
   statistics from the per-chip predictions we already save. This closes most of what a reviewer will ask first.
   Check the fine-tune recipe for the 1 % budget (only about 300 steps today) before adding seeds.
3. **The upscaling test (about 22 GPU-h).** Shrink and re-stretch FAIR-CSAR's native tiles the way 78 % of
   SARDet-100K's pictures are stretched, then train plain DINO. If FAIR's positive transfer turns negative, we have the
   cause of the archive-specific failure, which the pool-content study ruled out.

**How good or bad for the story:** none of these can break the main claim (object windows beat plain DINO on
every split from both archives). The ladder and the upscaling test can each add a new finding; the bundle makes the
existing ones defensible. For raw accuracy, the cheapest bets are a better 1 % fine-tune and wider-context object
windows; the biggest possible gain is the staged archive-then-chips SSL.

**What is next after that:** context-zoom windows, the staged SSL, SparK with object windows, then the second
architecture the sponsors asked for.
