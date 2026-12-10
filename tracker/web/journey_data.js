// The research story in order, one or two short sentences per step.
// Every score is copied from a verified source named in "src"; scores are accuracy in percent on the ATRNet-STAR
// test set, mean of 3 repeats, unless the bar group says otherwise.
// strength: solid | narrow | open | known | dropped.   lit.level: ours | partly | known | open | pending
window.JOURNEY = {
  updated: "2026-12-09",
  counters: [
    ["1", "compact network", "MobileNetV2, about 2.3 M parameters, always started from ImageNet weights"],
    ["3", "SAR datasets", "ATRNet-STAR (vehicle chips), SARDet-100K (scenes), FAIR-CSAR (tiles)"],
    ["432", "fine-tuned test scores", "clean runs, every score rebuilt from the raw run folders"],
    ["102", "trainings with labels", "labels versus SSL study, plus one frozen test of every network"],
    ["4", "literature checks", "about 80 papers scanned in November, 138 on labels versus SSL in December, and 60 closest papers per story step on 2026-12-09 (56 opened and read)"]
  ],
  steps: [
    { kind: "Background", title: "Onboard SAR needs small models, and published SAR SSL models are large",
      text: "The smallest SAR SSL models we found in the literature have 11 M and 21.4 M parameters. MobileNetV2 has about 2.3 M.",
      strength: "known", strengthText: "motivation",
      lit: { level: "partly", text: "Small networks in SAR exist (supervised). DINO-style SSL for a network this small on these datasets: not found." },
      src: "Paper case review 2026-12-07, section 6" },

    { kind: "Starting point", title: "What is done today: ImageNet weights, then train on the few SAR labels",
      text: "This is the line every other result is compared with.",
      bars: [{ cap: "Fine-tuned, by share of ATRNet-STAR labels", max: 80, rows: [["1 % labels", 20.7, "base"], ["3 % labels", 43.2, "base"], ["10 % labels", 72.0, "base"]] }],
      strength: "solid", strengthText: "reference line",
      src: "CropPlacement clean runs" },

    { kind: "What we did", title: "SSL on ATRNet-STAR's own unlabeled chips, then the same few labels",
      text: "DINO with its published crop settings. Earlier runs also tried LeJEPA and SparK on the same chips, and all three helped.",
      strength: "solid", strengthText: "done, 3 repeats",
      src: "CropPlacement clean runs; earlier three-method runs" },

    { kind: "What we found", title: "SSL helps a lot, most when labels are few",
      text: "The gain is 14 points with 1 % of the labels and about 6 points with 10 %.",
      bars: [{ cap: "Fine-tuned: no SSL against SSL on own chips", pairs: true, max: 80, rows: [["1 %, no SSL", 20.7, "base"], ["1 %, SSL", 34.7, "ssl"], ["10 %, no SSL", 72.0, "base"], ["10 %, SSL", 77.8, "ssl"]] }],
      strength: "solid", strengthText: "solid",
      lit: { level: "partly", text: "That SSL on a target's own chips helps is known in SAR. The size of the gain for a network this small is our measurement." },
      src: "Paper case review, section 2" },

    { kind: "Next question", title: "What if there are no unlabeled pictures of the target, only other datasets' scenes?",
      text: "Asked by the sponsors on 2026-11-13. We ran SSL on SARDet-100K scenes and on FAIR-CSAR tiles and tested on ATRNet-STAR.",
      strength: "solid", strengthText: "done, 3 repeats",
      src: "CropPlacement clean runs" },

    { kind: "What we found", title: "It still helps, but far less than the target's own chips",
      text: "Which pictures SSL sees matters more than anything else we changed. The lead of own chips also holds on the 663 test chips with no near-copy among the SSL pictures (34.0 against 23.8).",
      bars: [{ cap: "Fine-tuned, 1 % labels, by where the SSL pictures came from", max: 80, rows: [["no SSL", 20.7, "base"], ["SARDet-100K scenes", 23.3, "ssl2"], ["FAIR-CSAR tiles", 24.1, "ssl2"], ["own chips", 34.7, "ssl"]] }],
      strength: "solid", strengthText: "solid, one test set",
      note: "Correction along the way: an older crop setup made scene SSL look worse than no SSL (17.8). We reran everything with the published DINO crop recipe, the effect disappeared, and that claim was withdrawn.",
      lit: { level: "partly", text: "Large SAR models mix all pools together. Pools kept separate, for a compact model: not found." },
      src: "Paper case review, sections 2 and 3" },

    { kind: "Why", title: "On scenes, many of DINO's small crops show only plain background",
      text: "Measured on each dataset. It is one contributor, not the whole reason: fixing it recovers 5.4 of the 22.8 points between SSL on SARDet-100K scenes (33.7) and SSL on own chips (56.5), frozen network.",
      bars: [{ cap: "Share of small crops with plain background", max: 80, unit: " %", rows: [["ATRNet-STAR chips", 12.3, "base"], ["FAIR-CSAR tiles", 34.7, "warn"], ["SARDet-100K scenes", 40.7, "warn"]] },
             { cap: "Same count for each method's own crops, SARDet-100K scenes (measured 2026-12-10, no training)", max: 80, unit: " %", rows: [["DINO small crops (8 of its 10)", 40.7, "warn"], ["DINO large crops", 8.4, "base"], ["LeJEPA (8 large crops)", 11.5, "base"], ["SparK (1 large crop)", 2.7, "base"]] }],
      strength: "narrow", strengthText: "measured; best explanation, not proven",
      note: "Plain-background crops are mostly a DINO small-crop effect. LeJEPA and SparK cut larger crops, so little is wasted at crop level. SparK has its own version: 82.6 % of the patches it must redraw are plain background.",
      src: "Paper case review, section 4; SSLMethods/outputs/measure" },

    { kind: "What we did about it", title: "Moved the crops onto bright spots, and changed nothing else",
      text: "A rule with no labels that takes 51 seconds for all of SARDet-100K. Compared with two other crop finders: the attention of a large SAR model (SARMAE) and the DINOSAR content map.",
      strength: "solid", strengthText: "done, position-only test",
      lit: { level: "known", text: "DINOSAR (2026) already published content-placed DINO crops for SAR, on larger networks. Changing position alone, and one SSL pool at a time, is ours." },
      src: "CropPlacement study" },

    { kind: "What we saw", title: "With a frozen network, placed crops win in every repeat",
      text: "Only when SSL is on scenes and the test is ATRNet-STAR. The 51-second rule does about as well as the DINOSAR content map and clearly better than the attention of a large SAR model.",
      bars: [{ cap: "Frozen network, 10 % labels: random crops against placed crops", pairs: true, max: 80, rows: [["SARDet-100K, random", 33.7, "ssl2"], ["SARDet-100K, placed", 39.1, "placed"], ["FAIR-CSAR, random", 36.2, "ssl2"], ["FAIR-CSAR, placed", 39.5, "placed"]] },
             { cap: "Same test, SSL on SARDet-100K: which crop finder", max: 80, rows: [["random crops", 33.7, "ssl2"], ["SARMAE attention", 34.5, "warn"], ["brightness rule (51 s)", 39.1, "placed"], ["DINOSAR content map", 39.6, "placed"]] }],
      strength: "narrow", strengthText: "solid but narrow: one test set",
      src: "Paper case review, section 1" },

    { kind: "Then what happened", title: "After fine-tuning, the gain stays with 1 % labels and is gone with 10 %",
      text: "No gain either on the two chip test sets, or when SSL is on chips. Detection on SARDet-100K moves a little (29.3 against 30.3 mAP at 10 % labels).",
      bars: [{ cap: "Fine-tuned, SSL on SARDet-100K: random crops against placed crops", pairs: true, max: 80, rows: [["1 %, random", 23.3, "ssl2"], ["1 %, placed", 26.1, "placed"], ["10 %, random", 73.5, "ssl2"], ["10 %, placed", 73.9, "placed"]] }],
      strength: "narrow", strengthText: "small and conditional",
      src: "Paper case review, sections 1 and 2" },

    { kind: "Why", title: "The better network starts ahead, and with enough labels the other one catches up",
      text: "Lesson: a frozen test and a fine-tuned test rank the networks the same way at 1 % labels and differently at 10 %.",
      bars: [{ cap: "Validation accuracy during fine-tuning, 10 % labels: random against placed", pairs: true, max: 80, rows: [["epoch 1, random", 22.1, "ssl2"], ["epoch 1, placed", 28.7, "placed"], ["epoch 30, random", 72.0, "ssl2"], ["epoch 30, placed", 71.5, "placed"]] }],
      strength: "narrow", strengthText: "measured for one case",
      lit: { level: "known", text: "That pretraining matters less with more labels is known in general vision. Being checked in depth." },
      src: "Paper case review, section 4" },

    { kind: "Next question", title: "Is unlabeled data worth more than labeling the same pictures?",
      text: "102 trainings: labels on 1 % to 100 % of the source pictures, used as chips for a classifier or as boxes for a detector, against SSL on all pictures with no labels.",
      strength: "solid", strengthText: "done, checks passed",
      src: "LabelsVsSSL study" },

    { kind: "What we found", title: "Labels used as chips never reach SSL; labels used as boxes come close on one dataset",
      text: "True on both source datasets for chips. The detector trained on every SARDet-100K picture reaches SSL only at the smallest label amount (16.7 against 16.2).",
      bars: [{ cap: "Frozen network, 10 % labels, source pictures from SARDet-100K", max: 80, rows: [["no SSL", 19.2, "base"], ["labels as chips, best share", 27.7, "chips"], ["labels as boxes, all pictures", 31.0, "boxes"], ["SSL, no labels", 33.7, "ssl"]] }],
      strength: "solid", strengthText: "solid for the frozen test; first round",
      lit: { level: "ours", text: "End point known in optical remote sensing (SSL4EO-S12). The full curve, in SAR, and labels used two ways: not found in 32 papers opened." },
      src: "LabelsVsSSL outputs, literature check 2026-12-09" },

    { kind: "Why (open)", title: "More chip labels gave worse transfer, but we cannot yet say labels are the cause",
      text: "More labels also meant more training steps. The run that separates the two has not been done.",
      bars: [{ cap: "Frozen network, 10 % labels, labels as chips on SARDet-100K", max: 80, rows: [["3 % of pictures labeled", 27.7, "chips"], ["100 % labeled", 23.7, "chips"]] }],
      strength: "open", strengthText: "open, needs one control run",
      src: "LabelsVsSSL literature check 2026-12-09" },

    { kind: "Where it stands", title: "A solid controlled study of one compact network; no single headline finding yet",
      text: "Still missing: one large SAR model scored on the same labels, an onboard cost table, a second vehicle test set, and a second network or SSL method.",
      strength: "open", strengthText: "next work",
      src: "Paper case review, section 9" }
  ],
  verdict: {
    strong: ["SSL helps the compact network almost everywhere: it is above the ImageNet start in 27 of 27 frozen comparisons and 27 of 33 fine-tuned ones.",
             "Which pictures SSL sees matters most: own chips 34.7, other datasets' scenes 23.3 and 24.1, no SSL 20.7 (fine-tuned, 1 % labels).",
             "Labels used as chips never reached SSL on the same pictures, at any of 12 labeled shares, on two datasets (frozen test)."],
    narrow: ["Crop placement: clear with a frozen network, small after fine-tuning, and only on the ATRNet-STAR test.",
             "Plain-background crops explain only about a quarter of the gap between scenes and own chips.",
             "Everything about placement and labels rests on one test dataset."],
    open:   ["Why only ATRNet-STAR gains from placed crops, and whether the gain is on the vehicle or on the background.",
             "Whether more chip labels really hurt, or only longer training.",
             "How far the compact network is from a large SAR model, and what it costs to run on board."]
  }
};
