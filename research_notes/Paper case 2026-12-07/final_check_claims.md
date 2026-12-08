# Final check of claims, logic, wording and omissions in `reports/Paper case 2026-12-07.md`

Written 2026-12-07 by the agent "final_check_claims". Read-only work; this note is the only file I wrote.
Scope: claims, logic, wording, omissions. Another agent audits the raw numbers, so I spot-checked numbers only where a
claim depends on them.

What I read in full: the report; `review_A_fix.md`, `review_B_study.md`, `review_C_when_why.md`; `audit_numbers.md`;
`3_why.md`; `4_literature.md`; `5_history.md`. In part: `1_ledger.md` (sections 4, 5, 9), `2_where_it_helps.md`
(short answers, claims, doubts), the headers of the three stories, `CropPlacement/PREDICTIONS_2026-12-04.md` (top).
What I checked on disk myself (MEASURED by me): the ATRNet-STAR 50-class folder on the PC.

Labels: MEASURED = in a note or file, source given. INFERRED = my logic on those facts. Scores are means of 3 repeats;
"a vs b (x/3)" = first score, second score, repeats in which the first is higher.

Overall: no score in the report looked wrong to me. The problems are sentences that go past the notes, flagged errors
that came back in, and left-out findings. 13 MUST FIX, 15 SHOULD FIX, 16 MINOR.

---

## A. MUST FIX

### A1. "tested frozen only" and "frozen-only papers" (flagged by the audit, repeated three times)

- Where: section 5, Story 1, "What current practice does" ("on large ViT models, tested frozen only, on a
  7-million-picture mixed pool"); Story 1, "Why it matters" ("corrects the impression from frozen-only papers");
  section 8, second answer ("a result that frozen-only papers do not report").
- What is wrong: `audit_numbers.md` section 2.2 rates this WRONG as worded. The same DINOSAR results page has a
  SARDet-100K detection table with random-crop DINO 54.22 AP next to DINOSAR 55.28 AP (also `4_literature.md` line 115).
  Only the crop ablation table is frozen only. Nobody read the article (HTTP 403, `4_literature.md` lines 105 to 107),
  and the pages were read through a summarizing tool. "Large ViT models" is also off: the ablation is ViT-S (21.4 M
  parameters), the full model ViT-S and ViT-B. "Changes position together with other rules" is INFERRED from the crop
  code; whether its random baseline used the same crop sizes is unknown (`4_literature.md` line 126).
- Corrected wording: "DINOSAR (read from its repository only; the article could not be opened) places crops with a
  content map and several other rules, on ViT-S and ViT-B. Its crop ablation table is frozen only (linear probe 22.84
  vs 19.87). The same page also lists SARDet-100K detection, 55.28 AP for DINOSAR ViT-B vs 54.22 AP for random-crop
  DINO; we could not tell whether that backbone was frozen or which backbone the random-crop entry used." Replace
  "frozen-only papers" with "papers whose crop ablation is frozen only".
- Add to section 6 as a free step before any writing: get the DINOSAR article through the library and read it. Review A
  rates this MAJOR (issue 7); every novelty sentence ("position changed alone") rests on it.

### A2. "We know why fine-tuning hides it" is stronger than the evidence, and detection contradicts it

- Where: section 1 ("Short version: we know why fine-tuning hides it"); section 4, first line of the table (status
  "measured"); Story 1, "Why" ("Fine-tuning relearns what placement gave").
- What is wrong: the curves are measured for SSL on SARDet-100K on the ATRNet-STAR test under one fine-tune recipe. The
  cause is inferred (review A, section 2, line 12 of its table; review C, section 11, items 15, 16, 28). Left out:
  1. Detection shows the opposite trend. SSL on SARDet-100K, brightness rule vs random crops: 18.0 vs 17.6, 23.3 vs
     22.8, 30.3 vs 29.3 mAP (3/3 each), so the gain is largest at 10 % labels (review C, section 3, item 2; `3_why.md`
     lines 412 to 414).
  2. "Catch-up" predicts equal scores, but at 10 % labels placement is lower in 18 of 18 repeats with SSL on FAIR-CSAR
     or ATRNet-STAR (review C, section 3, item 1).
  3. "Too few labels to catch up": label amount and number of weight updates were never varied separately (30 epochs
     everywhere), and the 1 % runs already reach 99.5 to 99.9 % training accuracy (review B, m3; review C, A6).
  4. "+0.02 at 10 %" carries no information: the fine-tuned scores there differ by less than the repeat noise (review B, M8).
- Corrected wording: "On the ATRNet-STAR test, with SSL on SARDet-100K, the placed model starts ahead and the
  random-crop model catches up (measured curves). That labeled training re-learns the same thing is our reading, not a
  test. With SSL on FAIR-CSAR the early lead is small (29.4 vs 27.2 after epoch 1 at 10 % labels). Detection shows the
  opposite trend (30.3 vs 29.3 at 10 % labels, 3/3), which we cannot explain. Label amount and training length were not
  separated." Status: "measured curves on one test and one recipe; cause inferred; contradicted by detection".

### A3. "No gain on the chip tests" depends on the metric, and the report never says so

- Where: section 0 item 2; section 1, second question; section 2 table ("The two chip tests ... null").
- What is wrong: true for the frozen test and for mean per-class accuracy. Fine-tuned, FAIR-CSAR chip test, SSL on
  SARDet-100K, overall accuracy, brightness rule vs random crops: 46.1 vs 44.5 (2/3), 53.5 vs 51.1 (3/3), 62.2 vs 60.9
  (3/3); mean per-class accuracy on the same runs: 27.1 vs 26.9, 32.7 vs 32.6, 42.4 vs 42.3 (2/3 each). ATRNet-STAR is
  scored with overall accuracy, the chip tests with mean per-class accuracy. Sources: review B, M10; review C,
  section 3, item 3; `3_why.md` lines 68 to 75; audit entry A:N9. All three reviewers asked for this to be disclosed.
- Corrected wording (section 1): "No frozen gain on either chip test. Fine-tuned there is none in mean per-class
  accuracy (our score for those tests); in overall accuracy the FAIR-CSAR chip test shows one (53.5 vs 51.1 and 62.2 vs
  60.9, 3/3). Treat that as a hint, and note that the tests use different scores."

### A4. "Survives with few labels (1 % and 3 %)" and "solid, small" overstate the fine-tuned result

- Where: section 0 item 2; section 2 table, "Placement helps fine-tuned at 1 % labels ... solid, small"; section 8,
  "small ones are not claimed".
- What is wrong: at 3 % labels with SSL on FAIR-CSAR it is 47.8 vs 47.4 with per-repeat margins 0.66, 0.45, 0.09; the
  ledger files it under noise (`1_ledger.md` noise list; review C, section 2). In the ledger only 26.1 vs 23.3 is
  "solid"; 25.9 vs 24.1 is "likely" (`1_ledger.md` lines 390 to 393). The report's own table quotes 47.8 vs 47.4 (3/3)
  and detection "3/3 each" with a 0.06 margin, so "small ones are not claimed" is not true of the report itself.
- Corrected wording: "After fine-tuning it survives at 1 % labels from both scene datasets (26.1 vs 23.3, solid; 25.9
  vs 24.1, likely) and at 3 % only with SSL on SARDet-100K (48.7 vs 46.6, likely). 47.8 vs 47.4 is 3/3 with margins
  under 0.7 points and counts as noise. The fine-tune seed was 0 in every run, so fine-tune run-to-run noise is unknown."

### A5. "So it is not a finder failure" repeats a sentence review C told the story to remove

- Where: section 4, second line of the table.
- What is wrong: review C (section 2, last lines; section 11, item 19) and `3_why.md` lines 284 to 286: only 53.9 % of the
  brightness spots on ATRNet-STAR chips lie on the vehicle, "bright, no labeled object" small crops rise from 1.4 % to
  6.1 %, and the placed model's strongest response is on the vehicle less often (79.7 vs 90.8 %, 0/3). Also "no gain" is
  not exact: fine-tuned at 1 % labels it is 35.7 vs 34.7 (3/3).
- Corrected wording: "The rule finds a spot on 92.5 % of chips, but only 53.9 % of its spots are on the vehicle. Little
  to fix, a noisier finder on these chips, and same-dataset SSL cannot be told apart. Frozen there is no gain;
  fine-tuned at 1 % labels there is a small one (35.7 vs 34.7, 3/3)."

### A6. The "one test dataset" answer leans on a count review A called oversold

- Where: section 8, "One test dataset" ("Two independent scene datasets ... 3/3 in 25 of 26 and 23 of 26 condition groups").
- What is wrong: the 26 groups share the same three model pairs, so this is not 25 pieces of evidence; it is
  fine-tuned at 1 % labels, not the frozen headline (no frozen per-picture predictions exist); the pool with "no gain"
  (SSL on ATRNet-STAR) scores 19 of 26 on the same count; at 10 % labels with SSL on FAIR-CSAR the rule is lower in all
  repeats in 14 of 26 groups (review A, section 5 item 2 and issue 14). "Independent" is not checked: SARDet-100K
  contains Gaofen-3 sources and FAIR-CSAR is Gaofen-3 (`5_history.md` section e, point 5, marked speculation).
- Corrected wording: "Two scene datasets both give it. Inside ATRNet-STAR the fine-tuned 1 % gain is spread over bands,
  angles and backgrounds, but those groups reuse the same three model pairs and are not extra evidence. Beyond
  ATRNet-STAR: no defense until experiment 1."

### A7. Story 1 still says "archives", against the report's own section 3 item 7

- Where: Story 1 title ("on SAR archives"); "Where it applies" ("pretrained on scene archives"); "Problem" ("wide scenes
  where objects are small and rare").
- What is wrong: section 3 item 7 says this overstates SARDet-100K. 0 of 94,034 pictures lack a labeled object; 46.5 % of
  random small crops and 86.2 % of large crops there contain a labeled object or part of one (review A, section 4 row 8,
  section 5 item 3). No raw archive was tested.
- Corrected wording: title "Where DINO's crops land on two SAR detection datasets: a position-only test on a compact
  model"; "Where it applies: a model with SSL on SARDet-100K or FAIR-CSAR, used frozen or with 1 % labels, on the
  ATRNet-STAR test. A raw archive and a second vehicle set were not tested."

### A8. "The cheap rule equal to the published map" and "the free rule is enough" contradict Story 3

- Where: Story 1, "New / old / addition" and "Why it matters"; section 0 item 3 ("ties").
- What is wrong: Story 3 in the same report says the rule is not new, not better and not cheaper. With SSL on
  SARDet-100K the DINOSAR map is ahead in 9 of 9 pairs (19.3 vs 19.9, 28.6 vs 29.3, 39.1 vs 39.6); three repeats cannot
  show equality (review C, section 2). The report never says that "DINOSAR map" means our port of its content map under
  our own 5-spot rule, not DINOSAR's crop sampler (all three reviewers; `4_literature.md` lines 254 to 255). "Free" hides
  small measured costs (item B9).
- Corrected wording: "Two hand-written, label-free filters of equal cost (51 and 54 seconds) give the same gain within
  about 0.7 points; our port of the DINOSAR content map, used under our spot rule, is never behind with SSL on
  SARDet-100K. Do not list this as a main novelty."

### A9. Story 2: "answers the original thesis questions and what the sponsors asked"

- Where: section 5, Story 2, "Strength".
- What is wrong: `5_history.md` section c: question 1 (which SSL method) has a clean answer only inside DINO; LeJEPA and
  SparK are older-recipe only. Question 3 is partial (no segmentation, detection on one dataset). Question 4 (compact
  vs large, CPU cost) is open. Section b: of about 14 sponsor asks the clean runs answer 4 fully; the combined pool, a
  second architecture and held-out conditions were never run.
- Corrected wording: "Answers thesis question 2 (SSL beats the ImageNet start) and one sponsor ask (SSL on SARDet-100K,
  then test on ATRNet-STAR: 23.3 vs 20.7 at 1 % labels, far below SSL on ATRNet-STAR itself at 34.7). Questions 1 and 4
  and most other sponsor asks stay open."

### A10. Venue conditions are lighter than what the reviewers wrote

- Where: section 0 item 5; Story 1 "Venue"; section 6 bullets.
- What is wrong:
  1. Today: reviews B and C both say IEEE GRSL would bring "major revision or reject", review A "borderline to reject".
     "Not yet enough ... with confidence" is softer than that.
  2. GRSL conditions: review C also needs experiment 3 to leave the gap intact plus about 9 GPU-hours of fine-tune
     recipe checks; review B needs last-epoch scores, both metrics, two extra fine-tune seeds, a baseline recipe sweep
     (15 to 25 GPU-hours) and one public large SAR model; review A needs the DINOSAR article read. The report names
     experiments 1 and 2 only and says "three checks that need no new SSL training decide".
  3. "A base for JSTARS with the thesis additions" is optimistic. Review A: JSTARS needs the anchor control, a larger
     reference, a second backbone, more seeds and a use that survives fine-tuning. Review B: "TGRS stays unlikely".
     Story 2's "JSTARS / TGRS only with ..." has the same problem.
  4. The three stories in section 5 are not the three that were reviewed (A "problem and fix", B "study", C "when and
     why"). Story 1 is a new blend and Story 3 is one sub-claim of A. The report gives "fatal" only to Story 3. Review A
     rated the whole "problem and fix" lens fatal, and review C rated the single target test "FATAL ... above conference
     level". Story 1 keeps a problem, fix, "why it matters to a practitioner" outline.
- Corrected wording (section 0 item 5): "Today: an IGARSS or workshop paper, framed as a controlled study (all three
  reviewers). An IEEE GRSL letter today would likely get major revision or rejection. GRSL becomes a fair target only
  if the second vehicle set is positive, the gain is on the vehicle, the frozen gap survives the nearest-neighbor and
  recomputed-statistics checks, the DINOSAR article has been read, and a few GPU-hours of fine-tune checks (extra
  seeds, baseline recipe sweep) are done. JSTARS needs much more; TGRS is unlikely because the effect is small after
  fine-tuning."
- Add to section 5: "Story 1 is my blend of reviewed stories A and C. No reviewer saw it in this form."

### A11. Left out: the IGARSS 2027 deadline

- All three stories and `4_literature.md` line 414 carry it: submission around 10 or 11 January 2027 (third-party
  listing, not checked on the official site). Today is 2026-12-07. The report recommends IGARSS and never gives the date.
- Add to section 6: "IGARSS 2027 submissions are listed for about 10 or 11 January 2027 (third-party site; check the
  official page). That leaves about five weeks for experiments 1 to 3 and the writing."

### A12. Left out: who would use this when SSL on the target's own chips is far better

- Where it belongs: Story 1 "Where it applies" and "Weak points"; section 8, second answer.
- What is missing: anyone with 1 % labeled ATRNet-STAR chips normally has the unlabeled rest; SSL on them with random
  crops gives 34.7 against 26.1 for the brightness rule from SARDet-100K (fine-tuned, 1 % labels). The scenario "target
  chips are not available for SSL" is never stated or tested, and the mixed pool the sponsors asked for on 2026-11-13
  was never run (review A, issue 5 and sentence 24; review C, section 8 point 2). The section 8 answer lists shared
  backbones, retrieval and nearest-neighbor use as if they defend the result; no such number exists, a frozen
  MobileNetV2 scores 39.1 where the same model fine-tuned in 7.5 minutes scores 73.9, and the fade after fine-tuning is
  a known pattern (review A, section 8; review B, M7).
- Corrected wording (section 8): "Weak today. It stays at 1 % labels (26.1 vs 23.3), but a user with unlabeled target
  chips should run SSL on them instead (34.7). The frozen uses are untested. The honest answer is that this is a
  measurement of what SSL put into the features, plus a warning about crop ablations that are frozen only."

### A13. Section 2 opening sentence misdescribes the 16 / 16 / 148 count

- Where: section 2, first sentence.
- What is wrong: `1_ledger.md` lines 57 to 63: "solid" = 3/3 and the smallest paired difference at least 2 pooled standard
  deviations; that noise is 0.50 to 0.57 only for the frozen ATRNet-STAR test, 0.84 to 0.96 fine-tuned, up to 2.48 on
  the chip tests. The counts cover all three finders and both directions: of the 16 solid, 15 favor placement and 1 is
  against; of the 16 likely, 10 favor it and 6 are against. A reader will take "16 solid" as 16 wins for the
  brightness rule (it has 7).
- Corrected wording: "Of 180 comparisons (three finders vs random crops), 16 are solid (15 for placement, 1 against),
  16 likely (10 for, 6 against), 148 noise. 'Solid' means 3/3 with the smallest margin at least twice the repeat noise
  of that test (about 0.5 points frozen on ATRNet-STAR, 0.8 to 1.0 fine-tuned, up to 2.5 on the chip tests)."

---

## B. SHOULD FIX

1. **Section 3 item 4, the phrase to use for predictions.** "Predictions written in advance ...: 5 held, 3 failed"
   contradicts the same paragraph (P4 and P5 were not strictly in advance). Also missing: P1 and P1b exclude each
   other; P1 and P2 pass with a near-zero effect; the last one passes as "not worse" (89.0 vs 88.7 %, 2/3); the
   predictions were written after the scene results were known and those results suggested the idea (review B, m2;
   review C, section 6; the prediction file lists them). Use: "Eight predictions were written before their results were
   collected. The informative ones: two held (detection, response inside boxes) and three failed. The frozen headline
   was not predicted." Same fix in section 0 item 4 and Story 1 "Other aspects tested".
2. **Section 3 item 5, "rises with placement in every pair".** True for the brightness rule and the DINOSAR map (27 of
   27 each), not SARMAE (13 of 27; with SSL on FAIR-CSAR it falls, 24.0 vs 24.9 %, while the frozen score rises, 37.7
   vs 36.2). Add that the ImageNet start has 25.7 % against 24.4 % for plain DINO on SARDet-100K with a far lower frozen
   score (19.2 vs 33.7) (review A, point E; review B, M9).
3. **Section 4, SARMAE line.** The reason is selective: on FAIR-CSAR 4.3 % of SARMAE spots vs 7.5 % of brightness spots
   lie on a labeled object, which explains nothing; the 5-spot rule was built for intensity maps (review A, claim 9;
   review C, section 11 item 20); SARMAE's own training set contains SARDet-100K (`5_history.md` e7). Use: "SARMAE
   attention passed through our spot rule leaves 27.3 % and 29.7 % of small crops on plain background (brightness rule
   7.3 % and 16.4 %). This is one way of using that model." Status: "measured counts, inferred reason".
4. **Section 2, detection line.** "Under 1 point" is wrong at 10 % labels (30.3 vs 29.3). Add: one of the three margins
   at 1 % labels is 0.06 mAP; with SSL on FAIR-CSAR it is 17.3 vs 17.2 (1/3), 22.4 vs 22.7 (0/3), 30.2 vs 30.0 (3/3);
   SARMAE gains as much at 1 % labels (18.2 vs 17.6, 3/3), so there is no "more empty crops removed, more gain" pattern
   in detection (review C, section 3 item 2).
5. **Section 2, "Which SSL images matter most: the test dataset's own chips ... solid", and Story 2.** Holds on the
   ATRNet-STAR test only. After fine-tuning, SSL on the test's own dataset does not clearly lead on the SARDet-100K
   chip test (82.8 vs 80.7 at 1 % labels, but higher in only 1 of 3 repeats), the FAIR-CSAR chip test (28.2 vs 29.3,
   1/3) or detection at 10 % labels (29.3 vs 30.0, 0/3) (review B, M5). Add "on the ATRNet-STAR test".
6. **Left out, in the report's favor.** Review B section 2: on the 663 test chips with no near-copy the own-chip lead
   holds (34.0 vs 23.8 at 1 % labels, 3/3), so the near-copy worry is closed. The frozen gain repeats on the validation
   set (35.6 vs 31.2 at 10 % labels, 3/3) and in mean per-class accuracy (`3_why.md` section 6).
7. **Left out, against.** Same 663 chips at 10 % labels, brightness rule vs random crops: 70.2 vs 72.2, 70.6 vs 72.7,
   74.4 vs 76.3 (0/3 each; review B calls it a warning). Frozen chip tests: placed lower in 5 of 6 model pairs (review
   C, section 3 item 4). A backbone meant for several tasks is slightly worse outside the one test.
8. **Story 2, "rank models the same at 1 % labels and differently at 10 %".** Inside the scene datasets the fine-tuned
   scores at 10 % differ by less than noise, so there is nothing to rank; over all 13 models agreement is +0.85 at 10 %
   (review B, M8).
9. **Missing weak points in Story 1.** One fine-tune recipe (one learning rate, 30 epochs, about 99.5 % training
   accuracy at 1 % labels); the no-SSL baseline untuned (review B, M2); fine-tune seed 0 everywhere; all ten crops share
   one anchor; statistics stored during SSL untested; the frozen headline chosen after the fine-tuned result looked
   small, and the direction chosen on this test set since October (`5_history.md` e1, e3).
10. **Section 4, "fewer empty crops" line.** Add two facts: after placement SARDet-100K has fewer plain-background small
    crops (7.3 %) than ATRNet-STAR chips with random crops (12.3 %), yet frozen 39.1 vs 56.5 (review A, point A); the
    same rank statistic reads +0.80 for the fine-tuned 10 % scores, where there is no effect (review C, A3).
11. **Crop-content figures (Story 1, "What we saw").** Say small crops only, give the range (34.1 to 45.6 % on
    SARDet-100K by bright-cluster size; one seed, first epoch), and that on FAIR-CSAR only 7.5 % of brightness spots lie
    on a labeled object, so "bright structure", not "objects", for that dataset (review C, section 3 item 6).
12. **Section 0 item 4, the "new" list.** "Position changed alone" is new on SAR as far as we found (ContrastiveCrop did
    it on optical data; the DINOSAR article is unread). Written predictions are not new practice (`4_literature.md` C7).
    For "compact CNN": the note lists a MobileNet SSL paper on SAR chips and an 11 M SAR-SimCLR, both "earlier check"
    only (review B, M12).
13. **Section 7, experiments 7, 8, 9.**
    - 7: "One controlled SSL run" is 3 runs (about 22 GPU-hours per variant, `5_history.md` d7). "A second, larger
      finding" is one agent's inference; no reviewer assessed it; it would be a finding about a non-standard recipe.
      "Then decide on 7" skips what reviews A and C put first among GPU runs, the anchor control (experiment 8).
    - 8: "Would settle it" (section 8) is too strong. A redraw rule needs a brightness test itself; review A prefers
      random anchors (keeps the shared anchor, removes the content); review C adds placement from labeled boxes.
    - 9: `5_history.md` d9 and `4_literature.md` section 5b say frozen and fine-tuned on our label sets, plus about a
      day of code. Frozen only does not make "compact" a result.
14. **Section 7, missing items the reviewers required.** Free: read the DINOSAR article; last-epoch test scores; both
    metrics in every chip table. A few GPU-hours: baseline recipe sweep for no SSL and plain DINO (review B, M2); a
    1 % fine-tune with ten times the epochs, about 3 GPU-hours (review C, section 5). Larger: SSL that includes target
    chips, about 42 to 47 GPU-hours (review A, section 4 row 6; sponsor ask).
15. **Section 7, experiment 1 and the sentence above the table.**
    - MEASURED by me: the 50-class folder on the PC holds 3,671 training and 3,203 test chips of the 10 MSTAR types, as
      the report says, 128 px, with box files. In the test chips the box covers the chip center in 17.0 % and the box is
      a median 4.8 % of the chip, so these chips are not centered. No note says the folder is on the cluster.
    - "All of these run on the cluster" is not required: the reviews say "CPU-level once the backbones are copied".
    - New label draws and a validation set for MSTAR must be fixed before the run; say so next to "predictions first".
    - The held-out condition splits are still ATRNet-STAR; they do not answer "beyond one test dataset".
    - Experiment 6, "published work predicts": `4_literature.md` line 310 marks it speculation. Use "suggests it may".

---

## C. MINOR

1. Sections 2 and 5, "about half a point": the differences are 0.6, 0.7, 0.5. Use "0.5 to 0.7 points".
2. Section 2, SARMAE line: "34.5 vs random 33.7" lacks its count (3/3).
3. Section 3 item 2, "+9.4 points": a bare difference. Give "27.2 vs 17.8".
4. Section 1 table and elsewhere, "48.7 vs 46.6": the raw mean is 46.549; reviews A and B use 46.5. Pick one and say so.
5. Header, "one audited every number": the audit covered the three stories, not this report, and left about 14
   literature and timing items "cannot verify".
6. Section 0 item 3: the quoted sentence is a paraphrase of a repository page, not a quote. Drop the quotation marks.
7. Section 4, "5 spots on almost every picture": 85.9 % (SARDet-100K) and 96.7 % (FAIR-CSAR).
8. Section 4, "Ruled out: ceiling": for the frozen test only. The chip tests are noisier and a gain under about 1 point
   cannot be excluded (`3_why.md` H6).
9. Section 4, "seen in October": the note that reported it is from November, on the October runs; there the fine-tuned
   gap shrank (14, 12, 6 points) but did not vanish.
10. Story 1, "3 repeats with different label draws and SSL seeds": the two change together.
11. Story 1, "four tests": detection was not run for SSL on ATRNet-STAR (audit section 2.3).
12. Story 1, "optical work since 2021": the earliest cited preprint (CAST) is from 2020.
13. Story 1, "7-million-picture mixed pool": the tile count was not on the page the audit fetched and the composition
    is unknown. "(51 seconds ...)": may under-count if a run was resumed (review A, doubts).
14. Section 3 item 1: add "on the ATRNet-STAR test"; on the SARDet-100K chip test SSL on FAIR-CSAR is 80.7 vs no SSL
    81.0 (1/3) (review B, m5).
15. Section 7: experiments 1 and 6 both use the held-out condition splits; say which run does what.
16. Section 4, last line: add the figure, 63.3 % with the vehicle zeroed, and "as read by the literature agent".

---

## D. The seven questions, short answers

1. **Every sentence supported?** No wrong score found. Unsupported or overstated sentences: A1 to A10, A13, B1 to B5, B8.
2. **Flagged errors repeated?** Yes: "frozen only" (A1); peak-in-box wording partly (B2); "3/3" on tiny margins (A4, B4);
   detection against the wash-out explanation (A2); chip result depending on the metric (A3); "scene archive" (A7);
   "equal to the published map" (A8); breadth count (A6); "not a finder failure" (A5). Handled correctly: prediction
   timing for P4 and P5, "exactly as published", placement slightly negative at 10 % labels in section 2.
3. **Omissions that change the decision, ranked:** the January deadline (A11); detection against the explanation (A2);
   the target-chip alternative (A12); the metric-dependent chip result (A3); the unread article and its detection table
   (A1); untuned recipe and single fine-tune seed (B9, B14); small costs elsewhere (B7); the anchor control (B13).
4. **Recommendation vs reviewers:** the direction matches all three (controlled study, IGARSS level, no method claim).
   Too optimistic: the GRSL conditions and "a base for JSTARS" (A10), "we know why" (A2). Too pessimistic: silent on the
   closed near-copy worry and the validation-set repeat (B6).
5. **Experiment table:** costs match `5_history.md` section d (under 10, about 3, about 3 per condition, about 22, about
   24 GPU-hours). Nothing proposed is impossible; the MSTAR chips exist on the PC (checked). Problems in B13 to B15.
6. **Published papers:** DINOSAR is correctly marked "repository only" in section 3 item 3 but stated flat in Story 1
   and section 8 (A1). The background-only preprint, the shift claim (B15) and "optical work since 2021" need their
   marks. The deadline is third-party only (A11).
7. **Style:** no em dashes, no British spelling, none of the banned codes (S2, XA, "arms", "cells"). Violations:
   prediction codes "P1 to P6" used without saying what each predicted (sections 3 and 4); "+9.4" bare (C3); one
   comparison without its count (C2); "mAP", "k-nearest-neighbor", "probe" and "normalization statistics" appear without
   a plain-words gloss (section 2, experiment 3).

## Doubts about this check

- I did not rerun any model or reopen any paper. Literature points come from `4_literature.md` and the audit.
- The MSTAR centering figures are my own quick read of the box files in the 50-class test folder (first box per file).
- I read `1_ledger.md` and `2_where_it_helps.md` only in part.
- The A / B / C ranking is my judgment of what would change a paper decision.

## TL;DR in plain words

- **What we tested and why.** Whether each sentence of the paper-case report is backed by the evidence notes and the
  three hostile reviews, before paper decisions are based on it.
- **What we found.** The scores are fine. The report is honest about most limits, but several flagged mistakes came
  back: it again says the DINOSAR work is "frozen only" (its page also lists detection, 55.28 vs 54.22 AP); it says "we
  know why fine-tuning hides the gain" while detection shows the opposite trend (30.3 vs 29.3 at 10 % labels); it says
  the chip tests show nothing without saying that depends on the score used (53.5 vs 51.1 in overall accuracy); and
  the recommended story still says "archives" and "the free rule is enough". It leaves out the IGARSS date (about 10 or
  11 January 2027, unverified) and the fact that SSL on the target's own chips beats the whole idea (34.7 vs 26.1).
- **How good or bad.** The main advice (write a controlled study, aim at IGARSS, run three cheap checks first) agrees
  with all three reviewers. The path to a GRSL letter is described as easier than the reviewers said.
- **What is next.** Apply the 13 MUST FIX wordings, add the deadline and the "read the DINOSAR article" step, then the
  SHOULD FIX items.
