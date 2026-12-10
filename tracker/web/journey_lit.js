// Literature verdicts for the Journey page, from the in-depth review of 2026-12-09
// (reports/Story literature review 2026-12-09.md; full record in research_notes/Story literature review 2026-12-09/review.json).
// Keys of "steps" are the step numbers on the page. level: ours | partly | known | open
window.JOURNEY_LIT = {
  date: "2026-12-09",
  steps: {
    1: { level: "partly", text: "SSL for small networks exists on natural images (DINO on MobileNetV2) and in optical remote sensing (a 3.7 M network). In SAR the smallest SSL networks found have 11 M parameters. DINO-style SSL on a network this small in SAR: not found." },
    2: { level: "known", text: "A baseline, not a finding. The weak ImageNet start with few SAR labels is published for a larger network on MSTAR (59.3 from ImageNet against 90.1 with SSL at about 3 % of the labels)." },
    4: { level: "partly", text: "The direction is published in SAR for networks of 11 M parameters and larger. Ours are the first numbers at this size, with repeats. A new measurement that everyone expects." },
    6: { level: "partly", text: "Known in general vision (own-domain pictures win in 16 of 16 pairings). In SAR it was only shown by adding pools together in a large model. Pools kept separate on one compact network: not found. Our SSL pictures contain no ATRNet-STAR image, while the DINOSAR pool holds 104,249 of them, so ours is the cleaner test." },
    7: { level: "ours", text: "A count of what DINO's crops actually show, per dataset: not found in SAR or remote sensing. As an explanation it is still weak (three datasets, a correlation)." },
    8: { level: "known", text: "The idea belongs to DINOSAR, and bright-spot maps for crop centers appear in two other SAR papers. Changing positions only is known for natural images and new in SAR. The DINOSAR article text is still unread (the site blocks automated reading), so read it before writing any novelty sentence." },
    9: { level: "partly", text: "The frozen gain repeats DINOSAR's direction (22.84 against 19.87 for a larger network). Ours: the finder comparison, and the clean test with no ATRNet-STAR picture in the SSL pool. That a large SAR model's attention is a poor crop finder (34.5 against 33.7 for random crops) is a result we under-used." },
    10: { level: "partly", text: "The map of where the gain appears and where it vanishes is new in SAR; similar boundaries are published for natural images. Under-used: detection keeps the gain as labels grow (29.3 against 30.3 mAP at 10 % labels) while classification loses it, and nobody has explained why." },
    11: { level: "known", text: "Published, also in SAR (frozen 43.2 against 61.6 becomes 75.1 against 74.4 after fine-tuning, large models). Our catch-up curve for one controlled change is a thin new measurement: clear for one dataset, one fine-tune seed." },
    13: { level: "ours", text: "The end point (SSL beats labels on a far target) is known outside SAR. The whole design, a labeled-share sweep next to SSL on the same pictures, with the same labels used as chips and as boxes, was not found in any field in two passes. One medical study reports the opposite outcome (21 labeled CT volumes 90.4 against SSL on 5,050 volumes 89.9), so do not claim a first exchange rate." },
    14: { level: "open", text: "Published neighbors show the curve flattening, never falling. Our own 30, 40 and 50 % shares, which had equal training steps, do not fall (24.6, 25.2, 25.7): first evidence that training length, not label amount, causes the fall." },
    15: { level: "known", text: "No single step is a headline finding. Every mechanism is published somewhere; ours are controlled first measurements in SAR at compact size. Labels versus SSL is the most original part." }
  },
  intro: "Ranked by the seven-agent review. Each uses only what we have: MobileNetV2, the three SAR datasets, the trained networks. None is a guaranteed headline; the first two decide how strong the paper can get.",
  ideas: [
    { idea: "Test the networks we already have on changed conditions and a second vehicle set",
      why: "Everything rests on one test dataset, and that dataset can be partly solved from the background. Four of six reviewers asked for this, and it has been on our list since 2026-12-07. Nobody has published placed against random crops under changed SAR imaging conditions.",
      experiment: "Frozen and fine-tuned tests on the ATRNet-STAR scene, depression and azimuth shift splits, on the 10 MSTAR vehicle classes, and on vehicle-only against background-only chips. Only networks whose SSL never saw ATRNet-STAR.",
      cost: "a few GPU-hours frozen, 10 to 20 with fine-tunes, no SSL training", size: "solid contribution", risk: "the gain may live in the background or vanish on MSTAR" },
    { idea: "Take the labeled side apart: equal training steps, and a detector trained without class names",
      why: "This is the part with a design not found in any field. No controlled study exists of a detector trained on boxes without class names and judged by frozen classification. If it lands near the named detector (31.0) and both stay under SSL (33.7), the message is: where things are matters, what they are called does not, and unlabeled SSL beats both.",
      experiment: "Free part first: frozen tests of all existing networks on targets with seen classes and with new classes. Then chip classifiers at matched training steps, and Faster R-CNN with one merged object class against the 6-class one.",
      cost: "about 40 to 60 GPU-hours", size: "solid contribution, the most original in the project", risk: "the fall with more labels may turn out to be a schedule effect" },
    { idea: "Turn the crop result into a curve, and check whether the gain lasts with longer SSL",
      why: "The background-crop explanation rests on three points and one SSL length. DINOSAR's own numbers suggest the gap shrinks with longer training. A lasting gain supports the accuracy claim; a head start becomes 'same accuracy in fewer SSL steps'.",
      experiment: "Place crops half the time, push crops away from spots, place only the 8 small crops; then frozen accuracy against measured background share. Frozen tests at several points along SSL training.",
      cost: "about 25 to 75 GPU-hours for a first look", size: "solid contribution", risk: "curve may not be monotonic; gain may close with longer SSL" },
    { idea: "Build the onboard table: accuracy against how much of the network is updated, 8-bit weights, CPU time and memory",
      why: "A space-computing venue will judge the paper on this and we have none of it. No curve of accuracy against bytes updated exists for a compact SAR network.",
      experiment: "Head only, plus BatchNorm, plus last block, plus last three blocks, everything; nearest-neighbor scores; 8-bit weights; one-thread CPU latency and peak memory.",
      cost: "from no training to about 20 GPU-hours", size: "required for the venue, not a discovery", risk: "placement gain may vanish once more than the head is trained" },
    { idea: "Measure how many unlabeled pictures a compact SAR model needs",
      why: "Nobody has this curve for SAR targets or a network this small. It settles whether 19,036 FAIR-CSAR tiles matching 94,034 SARDet-100K pictures (36.2 against 33.7) is saturation or better pictures.",
      experiment: "SSL on 1, 3, 10 and 30 % of own chips and on a 19,036-picture subset of SARDet-100K, same training steps; plot next to the label curves.",
      cost: "about 40 to 70 GPU-hours", size: "solid contribution", risk: "DINO may break on very small pools" },
    { idea: "Make 'compact' a tested claim: SSL from random weights, and a width sweep",
      why: "The literature is split on whether small networks need a large teacher for SSL, and all of it starts from random weights on natural images. Nobody tested ImageNet-then-SSL against random-then-SSL for a compact network in a new sensor.",
      experiment: "Same DINO on the same chips from a random start; MobileNetV2 widths 0.5, 1.0 and 1.4.",
      cost: "about 60 GPU-hours", size: "solid if the random start fails, small otherwise", risk: "a random start may do just as well" },
    { idea: "Does the own-chip advantage survive when the unlabeled chips do not cover the deployment conditions?",
      why: "This is the real onboard case and nobody reports it.",
      experiment: "SSL only on the training chips of the scene-shift and depression-shift splits, tested on the held-out condition, against SSL on scenes.",
      cost: "about 16 to 48 GPU-hours", size: "solid contribution", risk: "own chips probably still win" }
  ],
  walked: [
    "A large SAR model's attention is a poor crop finder: 34.5 against 33.7 for random crops, while the 51-second rule gives 39.1. We barely say so.",
    "Unlabeled SSL on another dataset's pictures beats every use of that dataset's labels, including all of them: 33.7 against 31.0 for the detector with all 94,034 pictures labeled. This is the plainest sentence in the labels study.",
    "Detection keeps the placement gain as labels grow, while classification fine-tuning loses it. Unexplained and unreported.",
    "40.7 % of small crops but only 8.4 % of large crops show plain background on SARDet-100K. Placing only the small crops was never tried.",
    "On ATRNet-STAR chips only 53.9 % of the brightness spots lie on the vehicle, so 'no gain on chips' may be a weak finder there, not 'nothing to fix'.",
    "Nearest-neighbor scores were never computed, although every SAR model paper reports them and they need no training.",
    "Our SSL pools contain no ATRNet-STAR picture; the DINOSAR pool does. That makes our test the cleaner one, and we never said it."
  ],
  level: "Today: a workshop or IGARSS-level paper and a sound master's thesis. For a space-computing conference the onboard table has to exist first. If the first two experiments come back in our favor: a solid applied conference paper, and a short journal letter becomes realistic. Not a main-track machine learning paper without a second network or SSL method, one large SAR model on the same labels, and the cost table."
};
