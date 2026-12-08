# Final check of the reworked parts (2026-12-08)

Checked: `reports/Paper case 2026-12-07.md`, section 0 item 5; the DINOSAR table in section 3 item 3; story
headings and "Venue" lines in section 5; all of section 6; section 7 (experiments 0, 9, order line); section 8
(rows 1, 2 and the MobileNetV2 row); section 9 (last two bullets). Read-only; the report was not edited.

Sources used: `tracker/data/classification.json` (recomputed), `CropPlacement/outputs/frozen_probe/frozen_probe.csv`
(recomputed), `4_literature.md`, `final_audit_numbers.md`, the three reviews,
`research_notes/SAR SSL novelty check/recent_sar_2025_2026.md` and `compact_models_and_teacher_guidance.md`,
torchvision 0.25.0 in the project venv, and two generic web searches on the SMC-IT/SCC conference.

## 1. Numbers: all correct

| Number in the report | Recomputed / source | Verdict |
|---|---|---|
| No SSL, fine-tuned, ATRNet-STAR: 20.7 / 43.2 / 72.0 | 20.700 / 43.207 / 72.000 | exact |
| SSL on SARDet-100K, random crops: 23.3 / 46.5 / 73.5 | 23.257 / 46.550 / 73.487 (`4_literature.md` prints 46.6; rounding only) | exact |
| SSL on ATRNet-STAR, random crops: 34.7 / 56.7 / 77.8 | 34.700 / 56.733 / 77.837 | exact |
| 26.1 vs 23.3 (3/3), 25.9 vs 24.1 (3/3) | 26.117 vs 23.257, 3/3; 25.940 vs 24.103, 3/3 | exact |
| 73.9 vs 73.5 (2/3), 73.9 vs 74.4 (0/3) | 73.903 vs 73.487, 2/3; 73.943 vs 74.437, 0/3 | exact |
| Frozen 39.1 vs 33.7 (3/3), 39.5 vs 36.2 (3/3) | 39.11 vs 33.69, 3/3; 39.53 vs 36.15, 3/3 | exact |
| Frozen 27 of 27 | recomputed from the csv: 27 of 27 at 3/3 | exact |
| Fine-tuned 27 of 33 | `final_audit_numbers.md` row 32 (27 at 3/3, 3 at 2/3, 3 at 1/3, 0 at 0/3; includes 6 detection comparisons) | exact (not recomputed by me) |
| 40.7 / 34.7 / 12.3 % plain-background small crops | `4_literature.md` section 1, from the measure files | exact |
| 51 seconds (54, 16,271) | `final_audit_numbers.md` rows 94 to 96 | exact |
| MobileNetV2 "about 2.3 M parameters" | torchvision: features 2,223,872 + 40-class head 51,240 = 2,275,112 | exact |
| "about nine times smaller" | 21.4 M / 2.275 M = 9.4 (ViT-B: 85.3 M / 2.275 M = 37.5) | exact, but only against DINOSAR's ViT-S |
| ViT-S 21.4 M, ViT-B 85.3 M | `recent_sar_2025_2026.md` item 1 (from the repository) | as recorded |
| April 4 deadlines, 2026 edition in Pasadena in August | web: 2025 call (full papers April 4, 2025; Los Angeles, July 28 to August 1) and 2026 call (April 4, 2026; Pasadena, August 3 to 7) | confirmed |

## 2. Problems

### MUST FIX

**M1. Section 6 item 1: "the smallest with ATRNet-STAR scores has 21.4 M parameters" is contradicted by our own
notes.** `recent_sar_2025_2026.md` item 5: Inkawhich (2025) trained an 11 M SAR-SimCLR and scored it on the
ATRNet-STAR tasks ("the only sub-25M SSL model found on ATRNet-STAR"). The same file also lists a MobileNet trained
with hand-made pretext tasks on the SAMPLE chips (Sensors 26(1):122; `4_literature.md` C6 gives 1,345 chips).
"Nobody has shown" is also stronger than a search can support (the notes say IEEE Xplore was not searched directly).
Corrected item 1:

> **The problem.** Models that run on board have tight limits on size, memory and power. The published SAR SSL
> models with ATRNet-STAR scores are much larger than MobileNetV2 (about 2.3 M parameters): the smallest we found
> are an 11 M SAR-SimCLR baseline (Inkawhich 2025) and DINOSAR's ViT-S (21.4 M). We found no paper that reports what
> DINO-style SSL gives a model of MobileNetV2 size on ATRNet-STAR, SARDet-100K or FAIR-CSAR. The nearest is a
> MobileNet trained with hand-made pretext tasks on 1,345 SAMPLE chips.

**M2. "Few labels" is claimed as ours in four places, but DINOSAR and the other large-model papers have few-label
tests.** The table's own "Labels" row says DINOSAR uses "a few examples per class" (MSTAR 10-shot), which is fewer
labels than our 1 % (652 chips for 40 classes, about 16 per class). Inkawhich has low-label ATRNet-STAR runs and
SARATR-X-v2 a 10-shot test (`recent_sar_2025_2026.md` items 4, 5). What is ours is the model size, and the crop
comparison under few labels and after fine-tuning. Corrected wording:

- Section 3, sentence under the table: "What DINOSAR's repository does not show is a model below 21.4 M parameters,
  the crop comparison after fine-tuning or at several label amounts (its few-label test is MSTAR with a few examples
  per class, for the full model only), separate pools, and the finding that fine-tuning removes most of the gain."
- Section 6 item 9: "New: all of it at this model size (few-label tests exist for large models only); ..."
- Section 8 row 1: "The paper is about a model about nine times smaller than DINOSAR's smaller one (2.3 M vs 21.4 M
  parameters); ..." (drop "with few labels").
- Section 9: "the small model is what we found in no other paper" (instead of "the small model with few labels is
  what nobody else has").

**M3. Section 6 item 9 lists "separate pools showing which pictures matter" as new without the published
precedent.** `recent_sar_2025_2026.md` (item 5 and the summary under "Finding (B)"): Inkawhich's ViT-B goes from 61.6
to 79.6 average nearest-neighbor accuracy when ATRNet-STAR's unlabeled chips are added to the SSL pool, "the strongest
published hint that in-domain chips in the pool, not scenes, drive ATRNet-STAR accuracy". Corrected: move to Old
"that the target's own unlabeled chips matter most (Inkawhich 2025, ViT-B, 61.6 to 79.6 when ATRNet-STAR chips are
added to the pool)" and keep as New "one pool at a time (scenes only, tiles only, chips only), which no paper we
found does".

### SHOULD FIX

**S1. Section 6 item 8 contradicts item 6.** Item 8 says "not at 10 % labels", but the frozen gain in item 6 is at
10 % labels (39.1 vs 33.7), and detection gains most at 10 % (30.3 vs 29.3). Corrected: "Not on the chip tests, not
with SSL on chips (except 35.7 vs 34.7 fine-tuned at 1 % labels), not after fine-tuning with 10 % labels."

**S2. DINOSAR table, "What changes in the crops: position together with size ranges and other rules".**
`4_literature.md` section 2 says: "whether the random baseline used the same area ranges is not stated in what I
could read". Corrected cell: "position together with other rules (small crops must lie inside a large crop, overlap
limit, coverage score); whether the random-crop baseline used the same size ranges is not stated in the repository".

**S3. DINOSAR table, other cells that go beyond what was read.**
- Model: "no CNN, no small model" -> "nothing smaller than ViT-S and no CNN in the repository".
- Tests: add "and other chip sets (FUSAR-Ship, SAR-ACD)" (`4_literature.md` section 5b item 4).
- SSL images: add "(a 1-million control pool is also used; whether ATRNet-STAR chips are inside the 7 million was
  not established)". The two notes disagree on whether the composition was seen.
- Where it fails: "not reported" -> "where crop placement does not help: not reported in the repository" (the
  repository does report the full model losing on MSTAR 10-shot, 90.7 vs SARATR-X 95.6).
- "one detection number for the full model" is supported (54.22 vs 55.28 AP). Give both scores in the cell.

**S4. Section 0 item 5: "Pittsburgh, summer 2027" has no source.** Section 6 itself says no 2027 call was found, and
my search found none either. Corrected: "IEEE SMC-IT/SCC 2027 (space computing; place and dates as you told me,
no 2027 call found yet)".

**S5. Section 6 timing paragraph: "Page limit and topic list were not found either" can be replaced by facts from
the earlier calls.** Corrected: "No 2027 call was found on 2026-12-08. The 2025 and 2026 editions both had a
full-paper deadline of April 4 (2026: Pasadena, August 3 to 7). The 2025 call allowed full papers of up to 10 pages
without references, reviewed in one pass. The 2026 call listed four topic areas, among them 'Intelligent &
Autonomous Space Systems' and 'Resilient, High-Performance Computing for Extreme Environments', and an optional
abstract for feedback due January 3. Early April 2027 is a guess from that pattern; if the pattern holds, an
optional abstract could be due in early January 2027."

**S6. Sections 0 and 9 still present the crop result as the only solid finding, while the lead story is now built
on a different solid finding.** Section 0 item 1: "We have one solid positive result" and section 9: "One finding is
solid and narrow". Section 2 rates "plain DINO beats the ImageNet start" as solid too. Corrected section 9 bullet:
"Two findings are solid. SSL beats the ImageNet start for the compact model (frozen 27 of 27 comparisons, fine-tuned
27 of 33; for example 34.7 vs 20.7 with SSL on ATRNet-STAR's own chips at 1 % labels). And placing DINO's crops
helps ... when SSL is on scenes and the test is ATRNet-STAR." Section 0 item 1: start with "The crop-placement
result is solid and real:" and add a line for the SSL-vs-ImageNet result.

**S7. Section 9, "Enough for a conference paper as a careful controlled study."** The agents judged this for IGARSS
or a workshop only. Corrected: "Enough for a remote-sensing conference paper (IGARSS level) as a careful controlled
study. Nobody assessed SMC-IT/SCC; for that venue the cost table and the large-model reference are still missing."

**S8. Section 6 item 3, "The help is large with few labels and small at 10 %"** fits own chips only partly and
scenes not at all. Own chips vs no SSL: 34.7 vs 20.7, 56.7 vs 43.2, 77.8 vs 72.0. SARDet-100K scenes vs no SSL:
23.3 vs 20.7, 46.5 vs 43.2, 73.5 vs 72.0 (largest at 3 %). Corrected: "With own chips the help shrinks as labels
grow (34.7 vs 20.7 at 1 %, 77.8 vs 72.0 at 10 %); with another dataset's scenes it is small at every label amount
(23.3 vs 20.7, 46.5 vs 43.2, 73.5 vs 72.0)." Also add "fine-tuned" to items 2 and 3.

**S9. Section 6 item 9, "a simple rule about as good as the published map"** -> "a simple rule about as good as our
port of the published content map (within 0.7 points, never ahead with SSL on SARDet-100K)". The port is not the
DINOSAR crop sampler (`4_literature.md` C3).

**S10. Experiment 0 as written is feasible but incomplete.** Verified on the PC: torch 2.10.0 and torchvision 0.25.0
are installed (CUDA build, 32 logical cores). torchvision has `vit_b_16` but no ViT-S; a ViT-S/16 can be built from
`torchvision.models.vision_transformer.VisionTransformer` (hidden 384, 6 heads, MLP 1536, 12 layers: 21.7 M
parameters at 224 px), so no new package is needed for timing, and random weights are enough. Missing: `psutil` is
not installed, so "peak memory" needs one small package or another defined method; `timm` is not installed.
Reviewers at this venue (and `4_literature.md` section 5b item 1) will also ask for operation counts. Corrected row:
"CPU time per picture (fixed thread counts, batch 1, 224 px, warm-up, repeats), peak memory (method stated), file
size, parameter and operation counts of MobileNetV2 against ViT-S/16 and ViT-B/16, complete model with head |
... | no training; about a day on the PC (ViT-S built by hand from torchvision; one small package for memory). The
PC is a desktop CPU, not flight hardware; say so."

**S11. Experiment 9 lacks its risk and its provenance caveat.** (a) "Helps if / hurts if" gives no "hurts if": the
large model may be far ahead (DINOSAR's repository reports ViT-S 98.8 fine-tuned with full labels and 67.1 frozen
nearest-neighbor; ours is 77.8 fine-tuned at 10 % labels, not comparable but a warning). (b) What is inside the 7
million SSL samples was not established, so test pictures may be in its pool: call it a reference, not a controlled
comparison. (c) "weights are released" rests on one unmarked line in `4_literature.md`; confirm the download and
license. (d) A SARMAE ViT-B checkpoint is already on the PC and the cluster (`models/SARMAE`, used as crop finder),
so a large-model loader exists; it is a cheaper first reference. Add to the row: "hurts if the gap is so large that
the size saving does not justify it; pool overlap with our test sets unknown".

### MINOR

- Section 6 item 6 and Story 1: "39.1 vs 33.7 and 39.5 vs 36.2" does not say what is compared. Add "brightness rule
  vs random crops, ATRNet-STAR test, SSL on SARDet-100K and on FAIR-CSAR".
- Section 6 item 11: "a free change" -> "a change that costs under a minute of computing"; add "on ATRNet-STAR,
  frozen or with 1 % labels".
- Section 6 item 1: "must be small" has no source; see M1 wording.
- Section 7 order line leaves out experiments 6 and 10. Add "6 and 10 last".
- Section 5, Story 3 "Use. One section inside Story 1": Story 1 is now itself inside Story 2. Say "inside the
  crop-placement part".
- Three different 2026 works are called DINOSAR in the notes (Tang et al., a SPIE paper, XuanJian-DINOSAR). Write
  "DINOSAR (Tang et al., International Journal of Digital Earth, 2026)" once in section 3.
- "about 2.3 M" includes the 40-class head (backbone alone 2.22 M); DINOSAR's 21.4 M is as listed in its repository.

## 3. Consistency and style: what passed

- Experiment numbers referenced in the text all match the table: section 3 (8), section 6 (0, 1, 2, 3, 9),
  section 8 (0, 1, 2, 4, 5 or 6, 7, 9), section 9.
- Sections 0, 5, 6, 7, 8, 9 agree that Story 2 leads, Story 1 is inside it, and experiments 0 and 9 come first.
- No sentence still names IGARSS as the target; IGARSS appears only as the agents' venue judgment.
- Venue judgments attributed to the agents match the reviews (B and C: "major revision or reject" for GRSL;
  A: "borderline to reject").
- No em dashes, no British spelling, no bare "+x" in the changed parts, no internal code names.

## 4. TL;DR

- **What we tested and why.** Whether the parts of the report rewritten for SMC-IT/SCC are accurate, before the
  paper plan is built on them.
- **What we found.** Every number is right. Three claims of newness are too strong: "smallest model with
  ATRNet-STAR scores is 21.4 M" (an 11 M SAR-SimCLR exists), "few labels" as ours (large-model papers have few-label
  tests), and "which pictures matter" as new (Inkawhich shows it for a ViT-B). Several DINOSAR table cells say a
  little more than the repository showed.
- **How good or bad.** The plan itself holds. What is safely ours is the model size (2.3 M against 11 M and 21.4 M),
  the one-pool-at-a-time design, position changed alone, and frozen plus fine-tuned on the same models.
- **What is next.** Apply the wording fixes; confirm the 2027 place and dates; add memory method, operation counts
  and the hardware caveat to experiment 0; add the overlap caveat and the risk to experiment 9.
