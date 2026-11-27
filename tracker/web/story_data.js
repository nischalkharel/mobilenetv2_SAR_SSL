const STORY = {
 "meta": {
  "title": "What we learned, from the beginning",
  "subtitle": "Can a phone-sized network (MobileNetV2) teach itself from unlabeled radar pictures? A guided tour of every experiment, in the order that makes sense: the baselines on every dataset first, then the fix, then its tests and limits.",
  "date": "2026-11-27",
  "intro": "<p>This page tells the story of one research project the way a good explainer video would: nothing is assumed, every idea gets a picture before it gets a number, and every result is shown three ways: what we expected, what we saw, and what it means. Every chapter ends on the question the next one answers. Every finding carries a color that says whether other research groups got there first, and a card you can open for the exact datasets, comparisons and numbers behind it.</p>",
  "reading_time_minutes": 45,
  "numbers_collected": "2026-11-27 12:43",
  "rounding_rule": "Every average printed here is the one in our result tables: the three repetitions are averaged and rounded to one decimal. Differences are computed repetition by repetition before rounding, so a difference can sit 0.1 away from subtracting two printed averages. Per-repetition values quoted in chart notes are read from the result tables, which keep more decimals than our data files, so a dot can differ from the quoted value by 0.1."
 },
 "legend": {
  "order": [
   "red",
   "yellow",
   "green",
   "grey"
  ],
  "colours": {
   "red": {
    "label": "Already shown by others",
    "meaning": "Other research groups showed this before. We repeated it with our small network and use it as a foundation for the rest.",
    "css": "#c0392b"
   },
   "yellow": {
    "label": "Others got part of the way",
    "meaning": "Our version adds something they did not have; the detail panel says exactly what.",
    "css": "#d4a017"
   },
   "green": {
    "label": "New",
    "meaning": "A new result that, as far as we know, no published paper reports.",
    "css": "#2e8b57"
   },
   "grey": {
    "label": "No claim",
    "meaning": "A check or a dead end. No claim of novelty.",
    "css": "#8a8f98"
   }
  },
  "badge_note": "A finding whose title bundles a known part and a new part gets a yellow dot and colored badges on its sub-claims.",
  "three_colour_fallback": "If the page keeps three colors, gray findings render red with the words 'no claim'."
 },
 "tests": [
  {
   "id": "atrnet_acc",
   "label": "ATRNet-STAR chip test: accuracy on the official test set (40 types, %)",
   "short": "ATRNet-STAR chip test",
   "dataset": "ATRNet-STAR",
   "metric": "accuracy over 40 vehicle types, %",
   "data_file": "classification",
   "value_field": "acc",
   "scale_factor": 1,
   "alt_field": "mean_class_acc",
   "unit": "%",
   "n_classes": 40,
   "start_method_id": "a0",
   "colour": "#1f77b4",
   "never_mix_note": "A point on this scale is not a point on any other."
  },
  {
   "id": "sardet_map",
   "label": "SARDet-100K detection test: mAP in points (6 classes, official test set)",
   "short": "SARDet-100K detection test",
   "dataset": "SARDet-100K",
   "metric": "mAP, the standard detection score, in points from 0 to 100: a found box counts when it overlaps the true box enough, and the score averages over lenient and strict overlap requirements",
   "data_file": "detection",
   "value_field": "map",
   "scale_factor": 100,
   "alt_field": "map50",
   "unit": "points",
   "n_classes": 6,
   "start_method_id": "d_base",
   "colour": "#9467bd",
   "never_mix_note": "A point on this scale is not a point on any other."
  },
  {
   "id": "sardet_chip_mpc",
   "label": "SARDet-100K chip test: mean per-class accuracy on 24,000 clean chips cut from SARDet-100K's own boxes (6 classes, %)",
   "short": "SARDet-100K chip test",
   "dataset": "SARDet-100K chips",
   "metric": "mean per-class accuracy, %",
   "data_file": "chips",
   "value_field": "acc",
   "scale_factor": 1,
   "alt_field": "overall",
   "unit": "%",
   "n_classes": 6,
   "start_method_id": "c_base",
   "colour": "#8c564b",
   "never_mix_note": "A point on this scale is not a point on any other."
  },
  {
   "id": "fair_chip_mpc",
   "label": "FAIR-CSAR chip test: mean per-class accuracy on the clean FAIR-CSAR test chips (22 classes, %)",
   "short": "FAIR-CSAR chip test",
   "dataset": "FAIR-CSAR chips",
   "metric": "mean per-class accuracy, %",
   "data_file": "fair_chips",
   "value_field": "acc",
   "scale_factor": 1,
   "alt_field": "overall",
   "unit": "%",
   "n_classes": 22,
   "start_method_id": "f_base",
   "colour": "#e377c2",
   "never_mix_note": "A point on this scale is not a point on any other."
  }
 ],
 "chapters": [
  {
   "id": "ch00-question",
   "number": 0,
   "title": "One picture, one question",
   "eyebrow": "Start here",
   "question": null,
   "closing_question": "What is a radar picture actually showing you?",
   "colour": null,
   "finding_id": null,
   "date": null,
   "blocks": [
    {
     "type": "figure",
     "src": "story/img/atrnet_chips.jpg",
     "alt": "Eight radar chips of vehicles, one per vehicle type, each a bright cluster on dark speckled ground; the last one is a 17-meter semi-trailer truck.",
     "caption": "What the classification task looks at: eight ATRNet-STAR radar chips. A 'chip' is a small square picture cut around one object; each of these is 128 by 128 pixels at about 0.15 meters per pixel (roughly 19 meters across) and holds one vehicle, seen from above by an airborne radar. The task is to name the vehicle type among 40 types. Small vehicles are a few bright specks; a 17-meter truck fills most of the chip. All eight are from the official training part of the dataset.",
     "width_hint": "full",
     "reveal": "zoom-out",
     "focus": {
      "x": 0.754,
      "y": 0.532,
      "w": 0.23,
      "h": 0.361
     },
     "bytes": 178450,
     "datasets": "Pictures from: ATRNet-STAR (the vehicle-chip dataset; the test set for the chip-transfer results)"
    },
    {
     "type": "text",
     "html": "<p>Look at this picture. It is not a photograph. A radar flying overhead sent out pulses and listened for what came back, and this is the map of those echoes. The bright cluster in the middle is a truck, seventeen meters long. Everything else is ground. A computer program can learn to tell this truck from thirty-nine other kinds of vehicle, but only after someone has typed the right answer under thousands of pictures like it. That is the expensive part. Radar pictures arrive by the hundred thousand; people who can label them do not.</p><p>So here is the one question this whole story turns on. <b>Can a small program, small enough to run on an ordinary computer with no graphics card, teach itself something useful from radar pictures that nobody has labeled, so that a handful of labeled examples is enough afterwards?</b></p>"
    },
    {
     "type": "text",
     "html": "<p>Here is the moment that turned the project into a puzzle. We let the small program practice on 94,000 unlabeled radar scenes (this kind of practice on unlabeled pictures is called self-supervised training) with one of the strongest label-free recipes in the field (we will call it plain DINO; chapter 3 explains it), then taught it the vehicles with 1 % of the labels. It recognized 17.8 % of the test vehicles. The same program with no practice at all, started from a version trained on ordinary photographs (we will call this the ImageNet start), recognized 20.7 %. Three points worse, on every one of three repetitions (we ran everything three times with different random choices; chapter 4 explains). More pictures, worse answers.</p>"
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "atrnet_acc",
     "title": "ATRNet-STAR chip test: share of test vehicles named correctly with 1 % of the labels (40 types, %)",
     "metric_label": "accuracy on the official test set, %",
     "budgets": [
      "1pct"
     ],
     "rows": [
      {
       "label": "the ImageNet start: no self-supervised training",
       "method_id": "a0",
       "colour_role": "start",
       "values": [
        20.7,
        null,
        null
       ]
      },
      {
       "label": "the same network after label-free practice on 94,000 unlabeled scenes (SARDet-100K of chapter 2; the recipe is explained in chapter 3)",
       "method_id": "xa_dino",
       "colour_role": "plain",
       "values": [
        17.8,
        null,
        null
       ]
      }
     ],
     "reference": {
      "label": "no self-supervised training",
      "method_id": "a0"
     },
     "show_split_dots": true,
     "animate": "grow",
     "note": "The practiced network is below the start on all three repetitions (by 3.6, 2.8 and 2.6 points; repetition values 20.7 / 20.8 / 20.7 against 17.1 / 18.0 / 18.1). The method is explained in chapter 3; this chart only shows the puzzle. In the key below, 'plain DINO' means that recipe run the standard way."
    },
    {
     "type": "text",
     "html": "<p>Over four weeks we ran about 130 self-supervised training runs and more than 760 fine-tuning runs (the short follow-up trainings with labels that turn a practiced network into a vehicle classifier or a detector), roughly 930 hours of graphics-card time, on three public radar datasets, to find out why, what fixes it, and which of our own explanations survive. You need no background. Every idea arrives the moment the story needs it, and every claim arrives with the comparison that supports it.</p>"
    },
    {
     "type": "callout",
     "tone": "numbers",
     "items": [
      {
       "value": "129",
       "label": "completed self-supervised training runs"
      },
      {
       "value": "762",
       "label": "completed fine-tuning runs"
      },
      {
       "value": "about 930",
       "label": "graphics-card hours"
      }
     ],
     "footnote": "counted from the run records on disk on 2026-11-27, quick test runs excluded"
    },
    {
     "type": "text",
     "html": "<p>Before the first result, you need to know what a radar picture is actually showing you.</p>"
    },
    {
     "type": "recap",
     "text": "one question (can a small network teach itself from unlabeled radar pictures?) and one puzzle (94,000 scenes made it worse)"
    }
   ]
  },
  {
   "id": "ch01-radar",
   "number": 1,
   "title": "What a radar picture shows, and the two sizes it comes in",
   "eyebrow": "Primer 1 of 5",
   "question": "What is a radar picture actually showing you?",
   "closing_question": "Which pictures did we use, and what did we use them for?",
   "colour": null,
   "finding_id": null,
   "date": null,
   "blocks": [
    {
     "type": "text",
     "html": "<p>A radar image is a map of echoes. The imaging technique is called synthetic aperture radar, SAR for short; that is the 'SAR' in dataset names such as SARDet-100K and in this site's name. The sensor sends a microwave pulse at the ground and records how much of it bounces straight back from each spot. Metal corners, vehicle bodies, ship hulls, cranes and walls facing the radar throw the pulse back hard, so they come out bright. Calm water and smooth tarmac deflect it away like a tilted mirror, so they come out nearly black. That is why every dataset in this story looks the same at first glance: bright things on a dark ground. The grain you see even on flat ground is called speckle; it is not a fault of the camera but many tiny reflectors adding up, so one bright pixel means little and a cluster of bright pixels means a lot. Radar does all this at night and through cloud, which is why these archives exist and why there are so many unlabeled pictures.</p>"
    },
    {
     "type": "figure",
     "src": "story/img/sardet_scenes.jpg",
     "alt": "Six radar scenes: a ship on open water, a harbour with ships along piers, an airport apron with parked aircraft, rows of parked vehicles, a near-empty sea with one tiny ship, and a dense city with a bridge.",
     "caption": "Six radar scenes from SARDet-100K, SARDet-100K we trained on, each from a different one of its nine source collections: a ship on open water, a harbour with ships along piers, an airport apron with parked aircraft, rows of parked vehicles, a near-empty sea with one tiny ship, and a dense city with a bridge. Bright means a strong echo; water is dark. Under each: what it shows, the collection it came from, its pixel count, meters per pixel and the sensor. Keep an eye on the near-empty sea: there is almost nothing to learn from it, and chapter 22 comes back to it.",
     "width_hint": "full",
     "bytes": 231805,
     "focus": {
      "x": 0.342,
      "y": 0.523,
      "w": 0.316,
      "h": 0.378
     },
     "_focus_note": "the near-empty sea panel (row 2, column 2); the renderer may highlight it on hover with the label 'almost nothing to learn from here; chapter 22 comes back to this'",
     "reveal": "zoom-out",
     "datasets": "Pictures from: SARDet-100K (the scene archive used for self-supervised training)"
    },
    {
     "type": "text",
     "html": "<p>Hold on to the phrase <b>bright things on a dark ground</b>: later, a very simple rule, find the compact bright clusters, will be able to point at candidate objects without anyone labeling anything.</p><p>Now the detail that decides everything. The pictures come in two kinds. A <b>chip</b> is a small square, here 128 pixels across, cut around one vehicle, with the vehicle filling much of it. A <b>scene</b> is a big frame, 512 pixels or more, in which the objects are small boxes of twenty to eighty pixels (the 'boxes' are rectangles the dataset's makers drew around each object by hand; we call them the annotations, and no training step ever sees them: on this page they are drawn for you, to check what the network did) and background dominates. Put the two side by side at the same scale and the scene is sixteen times the area of the chip, yet the truck in the chip is bigger, in pixels, than an airliner in the scene.</p>"
    },
    {
     "type": "figure",
     "src": "story/img/chip_vs_scene.jpg",
     "alt": "A small 128-pixel vehicle chip with a yellow box around a truck, next to a large 512-pixel airport scene with yellow boxes around six parked aircraft, drawn at the same pixel scale.",
     "caption": "The size mismatch at the heart of the study, drawn at one pixel scale. Left, small: one 128-pixel vehicle chip with a yellow box around the truck (about 0.15 meters per pixel). Right, large: one 512-pixel airport scene at about 1 m per pixel with yellow boxes around the annotated aircraft. The scene is sixteen times the chip's area; in pixels the 17-meter truck is the bigger object. The yellow boxes are drawn for you only; no training step ever sees them.",
     "width_hint": "full",
     "reveal": "pan",
     "bytes": 170648,
     "datasets": "Pictures from: ATRNet-STAR (the chip) and SARDet-100K (the scene)"
    },
    {
     "type": "text",
     "html": "<p>Training on scenes teaches <i>which scene is this</i>; training on chips teaches <i>which object is this</i>. Keep that pair of sentences; the whole story turns on it. Next: the three collections of pictures we used, and the small network that looks at them.</p>"
    },
    {
     "type": "callout",
     "tone": "note",
     "html": "<p><b>More about radar, for the curious.</b> Objects cast a radar shadow: a dark stripe on the side away from the sensor, because nothing behind a tall thing can echo. That is why we only ever flip pictures left-right during training, never upside down: the shadow must stay on the physically correct side. It is also why one standard trick of the DINO recipe, inverting the brightness of a picture, was switched off: it would invert exactly the bright points that identify vehicles.</p><p><b>The recording conditions.</b> A radar also has a band (the wavelength it uses; our ATRNet-STAR chips come in two), a polarization (the orientation of the wave it sends and listens for; four here), a look-down angle (how steeply it looked at the ground) and a viewing direction (from which side it saw the vehicle). The same vehicle looks different under each, which is why chapter 23 can treat them as 'recording conditions'.</p><p><b>Sizes for the curious.</b> A vehicle box is about 44 pixels long in a 128-pixel chip (12 to 18 % of the chip). Scene objects run from 5 pixels (storage tanks, bridges) to 190 pixels (harbours); the typical (median) longer side is: storage tank 21, bridge 17, ship 37, aircraft 79, harbour 80 pixels. 61 % of scene boxes are under 32 by 32 pixels, and annotated boxes cover 3.4 % of a scene on average. One word of warning: 'tank' in these archives means a storage tank in a port or refinery, not a military tank.</p>"
    },
    {
     "type": "recap",
     "text": "bright means a strong echo; chips hold one object, scenes hold mostly background"
    }
   ]
  },
  {
   "id": "ch02-data",
   "number": 2,
   "title": "Three collections of pictures, one small network, four rulers",
   "eyebrow": "Primer 2 of 5",
   "question": "Which pictures did we use, and what did we use them for?",
   "closing_question": "How do you teach a program anything from pictures that come with no labels at all?",
   "colour": null,
   "finding_id": null,
   "date": null,
   "blocks": [
    {
     "type": "text",
     "html": "<p>Three public collections. Remember a nickname and a job for each.</p><p><b>The ATRNet-STAR chips (ATRNet-STAR).</b> About 97,000 chips of 40 vehicle types, from small cars to coaches and semi-trailers, recorded from an aircraft. Its official training part gives us an unlabeled pile of 65,387 chips and three small labeled sets; its official test set of 29,284 chips is scored once and never touched otherwise. This is the test we care about most: naming the vehicle type among 40 choices.</p>"
    },
    {
     "type": "figure",
     "src": "story/img/atrnet_chips.jpg",
     "alt": "Eight radar chips of vehicles from the ATRNet-STAR dataset.",
     "caption": "The ATRNet-STAR chips again, small: eight of the 40 vehicle types.",
     "width_hint": "thumb",
     "bytes": 178450,
     "datasets": "Pictures from: ATRNet-STAR (the vehicle-chip dataset; the test set for the chip-transfer results)"
    },
    {
     "type": "text",
     "html": "<p><b>SARDet-100K.</b> Nine older detection collections stitched together: ships, aircraft, cars, storage tanks, bridges and harbours, from nine sensors at anything from 0.1 to 25 meters per pixel. Three quarters of its pictures are small 256-pixel images that we stretch to 512 before anything is cut from them. Its 94,034 training scenes are our main unlabeled pile; it also gives two tests of its own, finding and boxing objects in its scenes, and classifying chips cut from its own boxes.</p>"
    },
    {
     "type": "figure",
     "src": "story/img/sardet_scenes.jpg",
     "alt": "Six radar scenes from SARDet-100K.",
     "caption": "SARDet-100K again, small: six of its nine kinds of scene.",
     "width_hint": "thumb",
     "bytes": 231805,
     "datasets": "Pictures from: SARDet-100K (the scene archive used for self-supervised training)"
    },
    {
     "type": "text",
     "html": "<p><b>FAIR-CSAR.</b> Airports, ports and cities from a single satellite at one meter per pixel, with 22 fine object types (the technical word is classes; the page uses both): twelve aircraft classes (eleven named types and an other-aircraft class), seven ship classes, bridges, storage tanks and tower cranes. We cut it into 19,036 tiles for a second unlabeled pile, and use its chips as a hard fourth test.</p>"
    },
    {
     "type": "figure",
     "src": "story/img/fair_tiles.jpg",
     "alt": "Four 512-pixel radar tiles at one meter per pixel: an airport with airliners parked in rows, a port with ships along piers, a bridge across a river, and dense city blocks.",
     "caption": "The second unlabeled pile: FAIR-CSAR, one satellite (Gaofen-3), one resolution (1 m), large scenes cut into 512-pixel tiles (about 19,000 tiles). Almost every tile is full of structure: buildings, ships, roads. The same training recipes behave differently on this pile than on SARDet-100K, which becomes one of the story's main findings.",
     "width_hint": "full",
     "bytes": 238408,
     "datasets": "Pictures from: FAIR-CSAR (the second scene archive, and the source of the harder chip test)"
    },
    {
     "type": "text",
     "html": "<p>The program is a neural network: a long chain of arithmetic with millions of adjustable numbers that turns a picture into a short description. Ours is deliberately small, a design made for phones (its published name is MobileNetV2), with 2.2 million adjustable numbers in the part that reads the image; the large radar model you will meet in chapter 20 has about 86 million. Small is the point: the sponsors want something that runs on an ordinary processor. Every run starts from the same place, the network's numbers as learned on 1.3 million ordinary photos (a public photo collection called ImageNet). We call this <b>the ImageNet start</b>, or just 'the start'; our pictures label it 'ImageNet start'. From there you can fine-tune directly, that is, continue training the network for a short while on the few labeled examples so that it learns the actual task, or first insert a label-free stage on radar pictures and then fine-tune. The difference between those two paths is what the whole project measures.</p><p>'A handful of labels' is made precise: 1 %, 3 % or 10 % of the labeled training set, drawn once and nested, so the 1 % set sits inside the 3 % set. On the ATRNet-STAR chips that is 652, 1,961 or 6,542 labeled chips for 40 types, about 16, 49 or 164 examples per type.</p>"
    },
    {
     "type": "animation",
     "kind": "budget",
     "params": {
      "total_label": "unlabeled ATRNet-STAR chips",
      "total": 65387,
      "counts": [
       652,
       1961,
       6542
      ],
      "budget_labels": [
       "1 %",
       "3 %",
       "10 %"
      ],
      "nested": true
     },
     "caption": "The three label budgets on the ATRNet-STAR chips: out of 65,387 unlabeled chips, 652, then 1,961, then 6,542 get their label back for the fine-tuning step. The sets nest: every chip in the 1 % set is also in the 3 % set."
    },
    {
     "type": "text",
     "html": "<p>Finally, four tests, four rulers. The ATRNet-STAR chip test scores accuracy over 40 types. The SARDet-100K detection test scores how well boxes are drawn around objects in scenes, in mAP points (the standard detection score: it rewards finding every object and placing its box well). Two chip tests score mean per-class accuracy, so that rare classes count as much as common ones: the easy one over 6 classes, the hard one over 22. These four rulers never share an axis on this page, because 70 on one of them means nothing on another. Here they are side by side, each with the score of the ImageNet start before any self-supervised training.</p>"
    },
    {
     "type": "chart",
     "kind": "diagnostic",
     "test": "diagnostic",
     "title": "Four rulers side by side: where the ImageNet start lands on each test before any self-supervised training",
     "metric_label": "four different scales",
     "source": "SARDet_to_ATR/outputs/compare/cross_dataset.md; SARDet/compare/outputs/20261122-181618/summary.md; SARDet_chips/outputs/compare/chips.md; FAIR_chips/outputs/compare/chips.md",
     "rows": [],
     "reference": null,
     "panels": [
      {
       "title": "ATRNet-STAR chip test: accuracy over 40 types, %",
       "metric_label": "%",
       "x_labels": [
        "1 % labels",
        "3 % labels",
        "10 % labels"
       ],
       "rows": [
        {
         "label": "no self-supervised training (the ImageNet start)",
         "method_id": "diag-start-atrnet",
         "colour_role": "start",
         "values": [
          20.7,
          43.4,
          71.7
         ]
        }
       ]
      },
      {
       "title": "SARDet-100K detection test: mAP points, 6 classes",
       "metric_label": "points",
       "x_labels": [
        "1 % labels",
        "3 % labels",
        "10 % labels"
       ],
       "rows": [
        {
         "label": "no self-supervised training (the ImageNet start)",
         "method_id": "diag-start-det",
         "colour_role": "start",
         "values": [
          15.7,
          21.3,
          28.5
         ]
        }
       ]
      },
      {
       "title": "SARDet-100K chip test: mean per-class accuracy over 6 classes, %",
       "metric_label": "%",
       "x_labels": [
        "1 % labels",
        "3 % labels",
        "10 % labels"
       ],
       "rows": [
        {
         "label": "no self-supervised training (the ImageNet start)",
         "method_id": "diag-start-easy",
         "colour_role": "start",
         "values": [
          81.0,
          91.4,
          96.5
         ]
        }
       ]
      },
      {
       "title": "FAIR-CSAR chip test: mean per-class accuracy over 22 classes, %",
       "metric_label": "%",
       "x_labels": [
        "1 % labels",
        "3 % labels",
        "10 % labels"
       ],
       "rows": [
        {
         "label": "no self-supervised training (the ImageNet start)",
         "method_id": "diag-start-hard",
         "colour_role": "start",
         "values": [
          24.9,
          29.2,
          39.6
         ]
        }
       ]
      }
     ],
     "note": "These are the lines every later bar is measured against. Guessing at random among 40 types would score 2.5 %. A point on one ruler is not a point on another.",
     "title_as_is": true,
     "scale_note": "Four separate scales, one per panel; a point on one is not a point on another. These are the starting lines every later bar is measured against."
    },
    {
     "type": "table",
     "caption": "Sizes at a glance (counts, not accuracies)",
     "columns": [
      "",
      "the ATRNet-STAR chips (ATRNet-STAR)",
      "SARDet-100K",
      "FAIR-CSAR"
     ],
     "rows": [
      [
       "unlabeled pile",
       "65,387 chips of 128 pixels",
       "94,034 scenes, scaled to 512 pixels across",
       "19,036 tiles of 512 pixels at 1 m"
      ],
      [
       "labeled sets at 1 / 3 / 10 %",
       "652 / 1,961 / 6,542 chips",
       "962 / 2,841 / 9,460 scenes for detection; about 2,200 / 6,000 / 20,000 chips for the SARDet-100K chip test (2,197 / 5,984 / 20,080 on repetition 1)",
       "270 to 313 / 570 to 580 / 1,911 to 1,916 chips"
      ],
      [
       "official test",
       "29,284 chips",
       "11,613 scenes; 24,000 test chips (cleaned: chips holding two kinds of object removed)",
       "4,486 test chips (cleaned the same way)"
      ],
      [
       "what is scored",
       "accuracy over 40 vehicle types",
       "boxes found and placed (mAP points); chips over 6 classes (mean per-class accuracy)",
       "chips over 22 classes (mean per-class accuracy)"
      ]
     ],
     "note": "Repetition 1 counts; repetitions 2 and 3 differ by a chip or two."
    },
    {
     "type": "text",
     "html": "<p>Now the hard part: learning without labels.</p>"
    },
    {
     "type": "callout",
     "tone": "note",
     "html": "<p><b>Where the labels are kept away.</b> Near-copies of every validation chip (same vehicle, angle and scene, different polarization or a second flight over the same place; 1,904 chips) were removed from the vehicle pile and used nowhere. Scenes sharing content with validation or test images were removed from SARDet-100K's pile (459 images). FAIR-CSAR's test scenes are separate recordings and never enter its pile. Known limit of the vehicle benchmark: its official division into training and test chips was made per image, so the test set contains near-copies of training chips; this inflates every method equally and is stated.</p><p><b>The fine-tune recipe in one paragraph.</b> 30 passes over the labeled set, the whole network trained, the best pass picked on a small validation set (a few labeled pictures kept aside only for choosing which pass to keep; never the test set, and never the pictures the network trains on: 800 chips on the ATRNet-STAR chips, a fixed 2,000-image slice on detection, 1,950 held-out objects on the FAIR-CSAR chips), scored once on the official test. For detection we add a standard box-drawing add-on to the same network (a 'detector head'; its published name is Faster R-CNN) and train it for 60 / 40 / 24 passes at 1 / 3 / 10 % of the labels.</p><p><b>Why mean per-class accuracy where classes are unequal.</b> 10,741 ships against 399 harbours in the easy test; thousands of storage tanks against 50 airfreighter annotations in the hard test. Averaging the per-class accuracies stops the big classes from hiding the small ones.</p>"
    },
    {
     "type": "recap",
     "text": "three collections (ATRNet-STAR chips = the test we care about; a SARDet-100K like SARDet-100K and a FAIR-CSAR = the unlabeled piles), one phone-sized network starting from photo weights, 1 / 3 / 10 % of the labels, four rulers that never share an axis"
    }
   ]
  },
  {
   "id": "ch03-learn",
   "number": 3,
   "title": "How a network learns without labels",
   "eyebrow": "Primer 3 of 5",
   "question": "How do you teach a program from pictures with no labels at all?",
   "closing_question": "How do we know a number means something and is not luck?",
   "colour": null,
   "finding_id": null,
   "date": null,
   "blocks": [
    {
     "type": "text",
     "html": "<p>Ordinary training needs an answer for every picture. Self-supervised training invents its own exercise from the pictures alone. Look at the panel below. From one vehicle chip the recipe cuts ten <b>views</b>: two wide windows and eight small ones, at random places and zooms, flipped and brightness-shifted at random. The network is then asked to give the same short description for every view of the same chip. To succeed it has to learn what stays the same across the views, which is the object, not the exact pixels. No label is used; the picture is its own teacher. Learning this way, from the pictures alone, is called self-supervised learning, SSL for short; the labels printed on some of our pictures say 'no SSL' for the ImageNet start. This is <b>plain DINO</b> (DINO is the published recipe: a student copy of the network must describe every view the way a slower-moving teacher copy describes the wide ones), and it is the reference method everywhere on this page.</p>"
    },
    {
     "type": "figure",
     "src": "/file/Experiments/mobileNetv2_DINO/outputs/ssl/20261028-170414_A1_dino_ssl_mobilenetv2_split2_seed0/view_preview.png",
     "alt": "Six ATRNet-STAR chips, one per row, each followed by the ten practice views cut from it: two wide views and eight small ones, zoomed, flipped and brightness-shifted.",
     "caption": "What self-supervised training practices on. Six ATRNet-STAR chips (one per row, vehicle name at the left) followed by the ten views plain DINO cuts from each: two wide views and eight small ones, at random places and zooms, flipped, brightness-shifted and sometimes blurred. On ATRNet-STAR chips most views still contain some of the vehicle, which is why this recipe works on chips.",
     "key": "The title printed on the image says 'DINO views used in training'.",
     "width_hint": "medium",
     "click_to_open": true,
     "bytes": 1588367,
     "datasets": "SSL on: ATRNet-STAR chips (the views DINO cuts) · no fine-tuning or test shown"
    },
    {
     "type": "text",
     "html": "<p>We also ran two other label-free exercises, because a story that rests on one method is fragile. <b>LeJEPA</b> uses one network and eight wide views that must agree, with a rule that keeps the descriptions well spread out so it cannot cheat by giving every picture the same answer. <b>SparK</b> is a jigsaw: hide sixty percent of the picture in patches and rebuild what is missing.</p>"
    },
    {
     "type": "figure",
     "src": "/file/Experiments/mobileNetv2_LeJEPA/outputs/view_check/view_preview.png",
     "alt": "Six ATRNet-STAR chips, each followed by eight wide views only.",
     "caption": "LeJEPA practices on eight wide views of each chip and uses a different rule to keep the descriptions well spread. Same chips as the first panel.",
     "key": "The title printed on the image says 'LeJEPA views used in training'.",
     "width_hint": "thumb",
     "click_to_open": true,
     "bytes": 1349741,
     "datasets": "SSL on: ATRNet-STAR chips (the views LeJEPA cuts) · no fine-tuning or test shown"
    },
    {
     "type": "figure",
     "src": "/file/Experiments/mobileNetv2_SparK/outputs/view_check/view_preview.png",
     "alt": "Three columns: a vehicle chip, one view of it, and the same view with 29 of its 49 patches blacked out; six rows.",
     "caption": "SparK hides most of the picture (the black squares, 29 of 49 patches) and asks the network to fill the missing patches back in: a jigsaw instead of a comparison game.",
     "key": "The title printed on the image says 'SparK view and mask used in training'.",
     "width_hint": "thumb",
     "click_to_open": true,
     "bytes": 515624,
     "datasets": "SSL on: ATRNet-STAR chips (the view and mask SparK uses) · no fine-tuning or test shown"
    },
    {
     "type": "text",
     "html": "<p>One more word: a <b>pass</b> (the technical word is an epoch) is one trip through every picture in the pile. Inside a pass the network's numbers are adjusted once per batch of 64 pictures; each adjustment is a 'step', so 100 passes over SARDet-100K are 146,900 steps. When we say two runs have 'matched steps', they made the same number of adjustments even if they saw their pictures a different number of times. Every plain run used the same optimizer (the rule that decides how much to adjust the network's numbers after each batch) and the same view recipe. Within one pile every run makes the same number of steps: 100 passes over SARDet-100K (146,900 steps), 500 over the FAIR-CSAR tiles (chapter 17 says why), 165 to 254 over the archive parts of chapter 22. Our own variants change only where the views are cut. What the network keeps is only its picture-reading part; a fresh decision layer is added for each test.</p><p>Every experiment is the same pipeline, drawn below. An unlabeled pile goes through one of the exercises. The result is fine-tuned with labels on 1, 3 or 10 % of a training set. It is scored once on the official test set. The only difference between the two lanes is the label-free stage.</p>"
    },
    {
     "type": "animation",
     "kind": "pipeline",
     "params": {
      "lanes": [
       {
        "label": "with self-supervised training",
        "boxes": [
         "unlabeled pile (no labels read)",
         "self-supervised training",
         "fine-tune with 1 / 3 / 10 % of the labels",
         "score once on the official test set"
        ]
       },
       {
        "label": "the ImageNet start",
        "boxes": [
         "ImageNet start",
         "fine-tune with 1 / 3 / 10 % of the labels",
         "score once on the official test set"
        ]
       }
      ],
      "converge_label": "compare on the same repetition",
      "repeat": 3
     },
     "caption": "The one pipeline every experiment uses. The only difference between the two lanes is the label-free stage. The lanes are run three times (three repetitions) and the two results of a repetition are compared with each other."
    },
    {
     "type": "text",
     "html": "<p>Before the first result, three habits that let you tell a real difference from luck.</p>"
    },
    {
     "type": "callout",
     "tone": "note",
     "html": "<p><b>The mechanics, for the curious.</b> Plain DINO keeps two copies of the network: a student that is trained, and a teacher that is a slowly updated average of the student. The teacher sees only the two wide views; the student sees all ten and must match the teacher's description of the other wide view. A 'centering' trick, subtracting a running mean of the teacher's outputs, stops every picture from getting the same description. On the ATRNet-STAR chips the wide views cover 40 to 100 % of a chip and the small views 15 to 40 %; on scenes the views are two 224-pixel and eight 96-pixel windows with a random zoom of 0.75 to 1.33. LeJEPA costs about 1.9 times the compute of the first. SparK needs no teacher copy, because there is nothing to collapse: the hidden patches are the target. 100 passes over SARDet-100K are 146,900 steps (one per batch of 64 pictures). The network exported is always the one after the final pass, never a chosen one.</p>"
    },
    {
     "type": "recap",
     "text": "a network learns without labels by matching random views of the same picture (or by filling in hidden patches); plain DINO is the reference method"
    }
   ]
  },
  {
   "id": "ch04-habits",
   "number": 4,
   "title": "How we know a number means something",
   "eyebrow": "Primer 4 of 5",
   "question": "How do we tell a real difference from luck?",
   "closing_question": "Where does all of this happen, and what connects to what?",
   "colour": null,
   "finding_id": null,
   "date": null,
   "blocks": [
    {
     "type": "text",
     "html": "<p>Three habits that every chart on this page follows.</p><p><b>Repetitions.</b> Every experiment is run three times. Each repetition draws its own small labeled set and uses its own random seed for the label-free stage (a seed is the number that fixes all of a run's random choices, such as where the views are cut; a different seed gives a differently trained network). One number is luck; three agreeing numbers are a pattern. The repetition-to-repetition spread is about one point of accuracy on the ATRNet-STAR chips, more on the two chip tests. How numbers are written on this page: three numbers separated by slashes, such as 20.7 / 43.4 / 71.7, are always the results at 1, 3 and 10 % of the labels, in that order, unless the text says 'repetition values' or 'repetitions', in which case they are repetitions 1, 2 and 3.</p><p><b>Comparisons within a repetition.</b> We never compare two methods by their raw averages. We subtract within the same repetition and the same label budget (method minus reference, repetition 1 at 1 %, and so on) and then average the nine differences. When a panel says 'on every repetition at every budget', the method beat its reference nine times out of nine: the strongest thing three repetitions can say. When the differences change sign (switch between plus and minus) from one repetition to the next, no difference was detected. With three repetitions, a difference of about two points or more is detectable; finer ones are not, and we say so. Between two differently trained networks the floor is about two points, because even three control networks that differ only in their window sizes land 2.5 points apart.</p><p><b>Controls.</b> A control keeps everything about a method except the one ingredient being tested. If the control gains as much as the method, the ingredient did nothing. Our most important control appears in chapter 11: windows of exactly the same sizes as the method's, placed at random instead of on bright blobs. If that control matches the method, 'where the windows sit' did not matter; if it falls short, placement did.</p>"
    },
    {
     "type": "text",
     "html": "<p>Here is how to read every chart that follows, on two real methods so that nothing is invented. The bars are the averages; the dashed line is the method everything is compared with. Press 'show repetitions' and three small dots appear on every bar, one per repetition (on later charts they stay hidden until you press it, so the bars stay readable). Press 'show differences' and the bars dissolve into three dots per budget on a zero line: one dot per repetition, green when the method is ahead. All nine above zero is the strongest statement three repetitions can make.</p>"
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "atrnet_acc",
     "title": "ATRNet-STAR chip test: accuracy on the official test set (40 types, %), a reading lesson on two real methods",
     "metric_label": "accuracy on the official test set, %",
     "rows": [
      {
       "label": "no self-supervised training",
       "method_id": "a0",
       "colour_role": "start",
       "values": [
        20.7,
        43.4,
        71.7
       ]
      },
      {
       "label": "plain DINO on the ATRNet-STAR chips",
       "method_id": "a1",
       "colour_role": "plain",
       "values": [
        35.1,
        55.9,
        77.6
       ]
      }
     ],
     "reference": {
      "label": "no self-supervised training",
      "method_id": "a0"
     },
     "pairs": [
      {
       "a": "a1",
       "b": "a0",
       "label": "plain DINO on the chips minus no self-supervised training",
       "expected_sign": "positive",
       "note": "ahead on every repetition at every budget: nine comparisons = three repetitions times three budgets; the three budgets of one repetition share one self-supervised run, so these are comparisons, not independent trials"
      }
     ],
     "show_split_dots": true,
     "animate": "dots",
     "note": "The paired differences average +14.4 / +12.5 / +5.9 points at 1 / 3 / 10 % labels, and every one of the nine is above zero. Repetition values at 1 %: 20.7 / 20.8 / 20.7 against 35.1 / 34.7 / 35.6."
    },
    {
     "type": "text",
     "html": "<p>That is all the statistics you need. Here is the map of everything that follows.</p>"
    },
    {
     "type": "callout",
     "tone": "note",
     "html": "<p><b>Why no formal statistical tests (significance tests)?</b> With three repetitions a formal test would say little more than the sign count does, so we report the sign count and the size of the difference, and we call anything under about two points 'no difference detected', which is not proof of equality. <b>Hardware noise.</b> The same run on a different graphics card can differ by about a point, so runs on the university's shared graphics cards (the cluster) are compared only with other cluster runs. <b>What is fixed.</b> The fine-tune seed is fixed, so for a given repetition the decision layer's starting values and the data order are identical across networks; only the practiced network differs.</p>"
    },
    {
     "type": "recap",
     "text": "three repetitions, comparisons made inside each repetition ('on every repetition at every budget' is the strongest statement), and a control for every ingredient"
    }
   ]
  },
  {
   "id": "ch05-map",
   "number": 5,
   "title": "The map: what connects to what",
   "eyebrow": "Primer 5 of 5",
   "question": "Where does all of this happen, and what connects to what?",
   "closing_question": "Does self-supervised training help this small network at all, and does the answer depend on which pictures it practices on?",
   "colour": null,
   "finding_id": null,
   "date": null,
   "blocks": [
    {
     "type": "text",
     "html": "<p>Here is the whole study on one picture, so that you always know where you are. On the left, the three unlabeled piles. In the middle, what we did to the network: nothing, one of the three plain exercises, or one of our own variants, which change only where the practice views are cut and who decides where (any label-free rule that proposes where the objects might be, we call a 'finder'; chapters 11, 20 and 21 try three of them). On the right, the four tests, each with its own ruler.</p><p>Seven routes run from piles to tests (an eighth, drawn faint, is a check that showed nothing; chapter 19), and each chapter travels one of them. The first route is the simplest honest test: chips in, chips out. The second is the realistic one, and the one the puzzle came from: a big archive of scenes in, another dataset's ATRNet-STAR chips out. The others are the same networks scored on the archive's own jobs, and a second archive used both ways. Same dataset in and out is 'same-dataset'; different datasets in and out is 'cross-dataset'. The puzzle is a cross-dataset puzzle. Carrying what a network learned on one dataset over to another is called transfer; when the practice leaves the network worse than no practice at all, researchers call that negative transfer.</p>"
    },
    {
     "type": "map",
     "show_legend": true,
     "pools": [
      {
       "id": "pool_atr",
       "label": "the ATRNet-STAR chips (65,387 unlabeled 128-pixel chips)",
       "thumb": "story/img/atrnet_chips.jpg"
      },
      {
       "id": "pool_sardet",
       "label": "SARDet-100K (94,034 scenes, nine collections, 0.1 to 25 m per pixel, 78 % of them 256-pixel pictures stretched to 512)",
       "thumb": "story/img/sardet_scenes.jpg"
      },
      {
       "id": "pool_fair",
       "label": "FAIR-CSAR (19,036 tiles, one satellite, 1 m per pixel)",
       "thumb": "story/img/fair_tiles.jpg"
      }
     ],
     "techniques": [
      {
       "id": "t_none",
       "label": "no self-supervised training (the ImageNet start)",
       "chapter_ids": [
        "ch06-own-chips",
        "ch08-archive-loss",
        "ch14-detection",
        "ch17-easy-chips",
        "ch18-hard-chips",
        "ch20-second-archive"
       ]
      },
      {
       "id": "t_dino",
       "label": "plain DINO",
       "chapter_ids": [
        "ch06-own-chips",
        "ch08-archive-loss",
        "ch13-chip-pool",
        "ch14-detection",
        "ch17-easy-chips",
        "ch18-hard-chips",
        "ch19-repeats",
        "ch20-second-archive",
        "ch22-reselect"
       ]
      },
      {
       "id": "t_lejepa",
       "label": "LeJEPA",
       "chapter_ids": [
        "ch06-own-chips",
        "ch08-archive-loss",
        "ch14-detection",
        "ch17-easy-chips"
       ]
      },
      {
       "id": "t_spark",
       "label": "SparK",
       "chapter_ids": [
        "ch06-own-chips",
        "ch08-archive-loss",
        "ch10-exception",
        "ch14-detection",
        "ch17-easy-chips"
       ]
      },
      {
       "id": "t_meta",
       "label": "the variant steered by the sensor's own recording notes (its metadata; ATRNet-STAR chips only)",
       "chapter_ids": [
        "ch07-metadata"
       ]
      },
      {
       "id": "t_object",
       "label": "object-window training and its random-place control",
       "chapter_ids": [
        "ch11-object-windows",
        "ch13-chip-pool",
        "ch14-detection",
        "ch17-easy-chips",
        "ch18-hard-chips",
        "ch19-repeats",
        "ch20-second-archive",
        "ch21-content-map"
       ]
      },
      {
       "id": "t_scene_object",
       "label": "whole-scene views plus object windows and its control",
       "chapter_ids": [
        "ch12-scene-views",
        "ch13-chip-pool",
        "ch14-detection",
        "ch17-easy-chips"
       ]
      },
      {
       "id": "t_fixed",
       "label": "fixed-size windows (32 to 512 pixels)",
       "chapter_ids": [
        "ch15-size"
       ]
      },
      {
       "id": "t_bigmodel",
       "label": "the SARMAE finder and its control",
       "chapter_ids": [
        "ch16-big-model",
        "ch18-hard-chips",
        "ch20-second-archive"
       ]
      },
      {
       "id": "t_contentmap",
       "label": "the DINOSAR content-map finder and its control",
       "chapter_ids": [
        "ch21-content-map"
       ]
      },
      {
       "id": "t_parts",
       "label": "plain DINO on five parts of SARDet-100K",
       "chapter_ids": [
        "ch22-reselect"
       ]
      }
     ],
     "tests": [
      {
       "id": "test_atrnet",
       "test_id": "atrnet_acc",
       "label": "ATRNet-STAR chip test (ATRNet-STAR, 40 types, accuracy %)"
      },
      {
       "id": "test_det",
       "test_id": "sardet_map",
       "label": "SARDet-100K detection test (SARDet-100K, mAP points)"
      },
      {
       "id": "test_schips",
       "test_id": "sardet_chip_mpc",
       "label": "SARDet-100K chip test (SARDet-100K chips, 6 classes, mean per-class accuracy %)"
      },
      {
       "id": "test_fchips",
       "test_id": "fair_chip_mpc",
       "label": "FAIR-CSAR chip test (FAIR-CSAR chips, 22 classes, mean per-class accuracy %)"
      }
     ],
     "routes": [
      {
       "from": "pool_atr",
       "to": "test_atrnet",
       "chapter_numbers": [
        6,
        7,
        13
       ],
       "label": "chips in, chips out"
      },
      {
       "from": "pool_sardet",
       "to": "test_atrnet",
       "chapter_numbers": [
        8,
        9,
        10,
        11,
        12,
        15,
        16,
        21,
        22
       ],
       "label": "scenes in, another dataset's chips out: the puzzle's route"
      },
      {
       "from": "pool_sardet",
       "to": "test_det",
       "chapter_numbers": [
        10,
        14,
        15,
        16
       ],
       "label": "the archive's own detection job"
      },
      {
       "from": "pool_sardet",
       "to": "test_schips",
       "chapter_numbers": [
        17
       ],
       "label": "the archive's own chips (also mentioned in chapters 20, 19, 21)"
      },
      {
       "from": "pool_sardet",
       "to": "test_fchips",
       "chapter_numbers": [
        19
       ],
       "label": "scenes in, the FAIR-CSAR chips out"
      },
      {
       "from": "pool_fair",
       "to": "test_fchips",
       "chapter_numbers": [
        18,
        21
       ],
       "label": "the second archive on its own chips"
      },
      {
       "from": "pool_fair",
       "to": "test_atrnet",
       "chapter_numbers": [
        20,
        21
       ],
       "label": "the second archive on the ATRNet-STAR chips"
      },
      {
       "from": "pool_fair",
       "to": "test_schips",
       "chapter_numbers": [
        20
       ],
       "label": "no difference found; mentioned only",
       "faint": true
      }
     ],
     "rules": [
      "one test per chart",
      "every comparison is between two things that differ in exactly one way, on the same test and the same repetition",
      "a control is compared with its own method",
      "a new method is compared with plain DINO on the same pile and the same test",
      "every self-supervised network with the ImageNet start on the same test",
      "every comparison on the same repetition first, then averaged"
     ],
     "diagnostics_note": "Measurements that explain but do not score: where the network looks (chapter 9); what a random training window contains (chapters 19, 22); finder statistics on 300 labeled pictures (chapters 20, 21); the window-size curve (chapter 13)."
    },
    {
     "type": "text",
     "html": "<p>And every finding carries a color. <span class='dot red'></span> Red: others showed this before; we repeat it as the floor we stand on. <span class='dot yellow'></span> Yellow: others got part of the way; the panel says exactly what we add. <span class='dot green'></span> Green: nobody has published this. <span class='dot gray'></span> Gray: a check or a dead end, no claim at all. Click any dot later to see where others got to and what is ours.</p>"
    },
    {
     "type": "callout",
     "tone": "legend"
    },
    {
     "type": "text",
     "html": "<p>We start where everyone should start: the simplest honest test.</p>"
    },
    {
     "type": "callout",
     "tone": "note",
     "html": "<p><b>The seven experiment settings in one list.</b> Same dataset, chips in and out (the ATRNet-STAR chips); SARDet-100K scenes to the ATRNet-STAR chips; SARDet-100K scenes to the archive's own SARDet-100K detection test; SARDet-100K scenes to the archive's own chips; FAIR-CSAR tiles or SARDet-100K scenes to the FAIR-CSAR chips; FAIR-CSAR tiles to the ATRNet-STAR chips; FAIR-CSAR tiles to the SARDet-100K chips.</p><p><b>The three datasets in numbers.</b> ATRNet-STAR: 68,091 official training chips and 29,284 test chips, 40 vehicle types, two radar bands, four polarizations, four look-down angles, five scene types. SARDet-100K: official training 94,493, validation 10,492 and test 11,613 scenes, nine source collections from airborne radar at 0.1 m to satellites at 25 m per pixel. FAIR-CSAR: 105 training scenes cut into 11,959 overlapping slices and 26 test scenes in 2,706 slices; 85,285 annotations that are 25,703 physical objects in 22 fine classes; a published detector reaches only 39 mAP points on it even when a box only has to overlap the true box by half to count, so there is room for methods to differ.</p>"
    },
    {
     "type": "recap",
     "text": "three piles, eleven techniques, four tests that never share an axis, seven routes that carry results (and one check that showed nothing), four colors"
    }
   ]
  },
  {
   "id": "ch-overview",
   "number": 6,
   "title": "The quick look: the three standard recipes on every test we have",
   "eyebrow": "Overview, results from 2026-10-28 to 2026-11-25",
   "question": "Does self-supervised training help this small network at all, and does the answer depend on which pictures it practices on?",
   "closing_question": "Start with the simplest case, the chips teaching themselves. How much does it help, and where does the network look afterwards?",
   "colour": null,
   "finding_id": null,
   "date": "2026-10-28 to 2026-11-25",
   "blocks": [
    {
     "type": "text",
     "html": "<p>Before the story, the whole board at a glance. Three published label-free recipes, <b>DINO</b> (plain view matching), <b>LeJEPA</b> (a second view-matching recipe) and <b>SparK</b> (fill in the hidden patches), each let MobileNetV2 practice on one unlabeled pile, then fine-tuned with 1 %, 3 % or 10 % of the labels and scored on one test. The same experiment was repeated on every pile-and-test pair we have. The five charts below are those pairs, one ruler each; the dashed line in every chart is the ImageNet start, the network fine-tuned with no self-supervised practice at all.</p>"
    },
    {
     "type": "callout",
     "html": "<b>How to read these five charts.</b> Compare bars only inside one chart: each test has its own scale, and a point on one is not a point on another. A bar above the dashed line means the label-free practice helped; below means it hurt. Every bar is the mean of three repetitions (three different labeled subsets); click <i>show repetitions</i> to see the spread. The key under each chart says what the network practiced on, what it was fine-tuned on, what it was tested on and how many repetitions there were.",
     "tone": "note"
    },
    {
     "type": "text",
     "beat": "expected",
     "html": "<p>The textbook expectation: self-supervised practice helps most where labels are scarcest, and helps more the more pictures there are. If that held, the SARDet-100K archive, with 94,034 scenes against 65,387 chips, should have been the best teacher of all.</p>"
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "atrnet_acc",
     "title": "Test 1 of 5. ATRNet-STAR chip test, unlabeled pile = the ATRNet-STAR chips themselves (same kind of pictures as the test)",
     "metric_label": "accuracy on the official test set, %",
     "rows": [
      {
       "label": "no self-supervised training",
       "method_id": "a0",
       "colour_role": "start",
       "values": [
        20.7,
        43.4,
        71.7
       ]
      },
      {
       "label": "plain DINO on the chips",
       "method_id": "a1",
       "colour_role": "plain",
       "values": [
        35.1,
        55.9,
        77.6
       ]
      },
      {
       "label": "LeJEPA on the chips",
       "method_id": "a2",
       "colour_role": "plain",
       "values": [
        36.2,
        56.6,
        75.5
       ]
      },
      {
       "label": "SparK on the chips",
       "method_id": "a3",
       "colour_role": "plain",
       "values": [
        24.7,
        50.3,
        74.6
       ]
      }
     ],
     "reference": {
      "label": "no self-supervised training",
      "method_id": "a0"
     },
     "animate": "grow",
     "note": "All three recipes help, by 4 to 15 points at 1 % labels. Chapter 7 tells this one in full."
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "atrnet_acc",
     "title": "Test 2 of 5. ATRNet-STAR chip test, unlabeled pile = 94,034 SARDet-100K scenes (a different dataset, whole scenes instead of chips)",
     "metric_label": "accuracy on the official test set, %",
     "rows": [
      {
       "label": "no self-supervised training",
       "method_id": "a0",
       "colour_role": "start",
       "values": [
        20.7,
        43.4,
        71.7
       ]
      },
      {
       "label": "plain DINO on the scenes",
       "method_id": "xa_dino",
       "colour_role": "plain",
       "values": [
        17.8,
        41.8,
        72.3
       ]
      },
      {
       "label": "LeJEPA on the scenes",
       "method_id": "xa_lejepa",
       "colour_role": "plain",
       "values": [
        12.3,
        32.8,
        64.6
       ]
      },
      {
       "label": "SparK on the scenes",
       "method_id": "xa_spark",
       "colour_role": "plain",
       "values": [
        22.7,
        48.0,
        73.9
       ]
      }
     ],
     "reference": {
      "label": "no self-supervised training",
      "method_id": "a0"
     },
     "animate": "grow",
     "note": "The surprise: DINO and LeJEPA land below the ImageNet start at 1 and 3 % labels; SparK is the exception. Chapters 8 to 10."
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "sardet_map",
     "title": "Test 3 of 5. SARDet-100K detection (find and box the objects), unlabeled pile = the archive's own scenes",
     "metric_label": "mAP, points",
     "rows": [
      {
       "label": "no self-supervised training",
       "method_id": "d_base",
       "colour_role": "start",
       "values": [
        15.7,
        21.3,
        28.5
       ]
      },
      {
       "label": "plain DINO",
       "method_id": "d_dino",
       "colour_role": "plain",
       "values": [
        16.0,
        21.6,
        28.3
       ]
      },
      {
       "label": "LeJEPA",
       "method_id": "d_lejepa",
       "colour_role": "plain",
       "values": [
        16.8,
        21.5,
        27.6
       ]
      },
      {
       "label": "SparK",
       "method_id": "d_spark",
       "colour_role": "plain",
       "values": [
        16.4,
        21.9,
        29.2
       ]
      }
     ],
     "reference": {
      "label": "no self-supervised training",
      "method_id": "d_base"
     },
     "animate": "grow",
     "note": "On the archive's own task all three give a small gain, about half a point to one point of mAP. Chapter 15."
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "sardet_chip_mpc",
     "title": "Test 4 of 5. SARDet-100K chip test (chips cut from the archive's own boxes), unlabeled pile = the archive's own scenes",
     "metric_label": "mean per-class accuracy, %",
     "rows": [
      {
       "label": "no self-supervised training",
       "method_id": "c_base",
       "colour_role": "start",
       "values": [
        81.0,
        91.4,
        96.5
       ]
      },
      {
       "label": "plain DINO",
       "method_id": "c_dino",
       "colour_role": "plain",
       "values": [
        82.2,
        92.1,
        97.0
       ]
      },
      {
       "label": "LeJEPA",
       "method_id": "c_lejepa",
       "colour_role": "plain",
       "values": [
        81.3,
        90.9,
        96.5
       ]
      },
      {
       "label": "SparK",
       "method_id": "c_spark",
       "colour_role": "plain",
       "values": [
        82.3,
        90.6,
        96.7
       ]
      }
     ],
     "reference": {
      "label": "no self-supervised training",
      "method_id": "c_base"
     },
     "animate": "grow",
     "note": "Everything within the repetition spread of the start: this test is too easy to tell methods apart. Chapter 16."
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "fair_chip_mpc",
     "title": "Test 5 of 5. FAIR-CSAR chip test (22 classes), unlabeled pile = FAIR-CSAR's own tiles, and SARDet-100K scenes for contrast",
     "metric_label": "mean per-class accuracy, %",
     "rows": [
      {
       "label": "no self-supervised training",
       "method_id": "f_base",
       "colour_role": "start",
       "values": [
        24.9,
        29.2,
        39.6
       ]
      },
      {
       "label": "plain DINO on FAIR-CSAR's own tiles (500 passes)",
       "method_id": "f_dino_t5",
       "colour_role": "plain",
       "values": [
        27.3,
        32.9,
        43.6
       ]
      },
      {
       "label": "plain DINO on SARDet-100K scenes (a different dataset)",
       "method_id": "f_sd_dino",
       "colour_role": "plain",
       "values": [
        22.7,
        27.7,
        36.8
       ]
      }
     ],
     "reference": {
      "label": "no self-supervised training",
      "method_id": "f_base"
     },
     "animate": "grow",
     "note": "Practice on the dataset's own tiles helps once it runs long enough; practice on the SARDet-100K scenes hurts here too. Chapters 17 to 19. Only DINO was run on this pile."
    },
    {
     "type": "text",
     "beat": "saw",
     "html": "<p>Read across the five charts and one pattern appears. When the unlabeled pile is the same kind of pictures as the test (tests 1 and 5), the practice helps, and most where labels are scarcest. When the pile is the SARDet-100K scene archive and the test is another dataset's chips (test 2, and the SARDet-100K bars of test 5), two of the three recipes end up <i>below</i> the ImageNet start. On the archive's own detection task the gains are real but small (test 3), and the archive's own chip test cannot separate anything (test 4). SparK is the one recipe that never falls below the start.</p>"
    },
    {
     "type": "text",
     "beat": "means",
     "html": "<p>So the practical setting, a big unlabeled scene archive and a few labeled chips from elsewhere, is exactly where the standard recipes fail a small network. The rest of this page is the story of that failure: where it comes from (chapters 8 to 10), the one change that turns it into the best result on the board (chapters 11 to 15), the tests that bound it (chapters 16 to 19), whether a smarter way of choosing views helps (chapters 20 and 21), and why one archive hurts while another helps (chapter 22).</p>"
    },
    {
     "type": "recap",
     "text": "the three standard recipes help when the unlabeled pile matches the test, give small gains on the archive's own detection, and leave DINO and LeJEPA below the ImageNet start when the pile is the SARDet-100K scene archive and the test is another dataset's chips; SparK is the exception"
    }
   ]
  },
  {
   "id": "ch06-own-chips",
   "number": 7,
   "title": "Test one: the ATRNet-STAR chips teach themselves",
   "eyebrow": "The first result, 2026-10-28 and 11-01",
   "question": "On the simplest test, the ATRNet-STAR chips teaching themselves, how much does self-supervised practice help?",
   "closing_question": "Nobody has 65,000 unlabeled chips of the exact vehicles they care about. What exists are big archives of whole scenes. Would those work?",
   "colour": "red",
   "finding_id": "ssl-on-own-chips-helps",
   "date": "2026-10-28 and 2026-11-01",
   "blocks": [
    {
     "type": "text",
     "html": "<p>Start where a careful person would: with the test that should work if anything works. Take the 65,387 unlabeled ATRNet-STAR chips, let the small network practice on them with each of the three label-free exercises, then fine-tune with 1 %, 3 % or 10 % of the labels, and compare with the same network fine-tuned straight from the ImageNet start. Same chips, same labeled sets, same recipe; the only difference is the label-free stage.</p>"
    },
    {
     "type": "figure",
     "src": "story/img/atrnet_chips.jpg",
     "alt": "Eight radar chips of vehicles from the ATRNet-STAR dataset.",
     "caption": "The test we care about: name the vehicle type among 40, from chips like these.",
     "width_hint": "small",
     "bytes": 178450,
     "datasets": "Pictures from: ATRNet-STAR (the vehicle-chip dataset; the test set for the chip-transfer results)"
    },
    {
     "type": "text",
     "beat": "expected",
     "html": "<p>A doubt, honestly. Self-supervised training is usually shown on networks ten to forty times bigger; a network with 2.2 million numbers might be too small to profit. If nothing moves here, nothing else in the project is worth doing.</p>"
    },
    {
     "type": "text",
     "beat": "saw",
     "html": "<p>Everything moves. With 1 % of the labels the ImageNet start names 20.7 % of test chips correctly; after plain DINO on the chips, 35.1 %; after LeJEPA, 36.2 %; after SparK, 24.7 %. All three beat the start on every repetition at every budget. The gain is largest where labels are scarcest (+14 points at 1 %) and shrinks to about +6 at 10 %, where the labels begin to carry the same information. Looking inside the network (chapter 9), plain DINO on these chips already responds inside the vehicle on 87 % of test chips (one repetition; a second version of the same recipe, chapter 14, gives 81 to 84 %), against 47 % for the start.</p>"
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "atrnet_acc",
     "title": "ATRNet-STAR chip test: accuracy on the official test set (40 types, %), unlabeled pile = the ATRNet-STAR chips themselves",
     "metric_label": "accuracy on the official test set, %",
     "rows": [
      {
       "label": "no self-supervised training",
       "method_id": "a0",
       "colour_role": "start",
       "values": [
        20.7,
        43.4,
        71.7
       ]
      },
      {
       "label": "plain DINO on the chips",
       "method_id": "a1",
       "colour_role": "plain",
       "values": [
        35.1,
        55.9,
        77.6
       ]
      },
      {
       "label": "LeJEPA on the chips",
       "method_id": "a2",
       "colour_role": "plain",
       "values": [
        36.2,
        56.6,
        75.5
       ]
      },
      {
       "label": "SparK on the chips",
       "method_id": "a3",
       "colour_role": "plain",
       "values": [
        24.7,
        50.3,
        74.6
       ]
      }
     ],
     "reference": {
      "label": "no self-supervised training",
      "method_id": "a0"
     },
     "pairs": [
      {
       "a": "a1",
       "b": "a0",
       "label": "plain DINO minus no self-supervised training",
       "expected_sign": "positive",
       "note": "every repetition at every budget (+14.4 / +12.5 / +5.9)"
      },
      {
       "a": "a2",
       "b": "a0",
       "label": "LeJEPA minus no self-supervised training",
       "expected_sign": "positive",
       "note": "every repetition at every budget (+15.5 / +13.2 / +3.7)"
      },
      {
       "a": "a3",
       "b": "a0",
       "label": "SparK minus no self-supervised training",
       "expected_sign": "positive",
       "note": "every repetition at every budget (+3.9 / +6.9 / +2.8)"
      }
     ],
     "animate": "grow",
     "note": "Repetition values at 1 %: start 20.7 / 20.8 / 20.7; plain DINO 35.1 / 34.7 / 35.6; the second method 36.1 / 36.0 / 36.6; SparK 24.6 / 24.4 / 24.9. The label budgets under the axis are 652, 1,961 and 6,542 labeled chips."
    },
    {
     "type": "figure",
     "src": "/file/SARDet_to_ATR/outputs/compare/response_maps_split1_web.jpg",
     "alt": "Six ATRNet-STAR chips with a white box around the vehicle, each followed by heat maps of where two networks respond most strongly: the ImageNet start and plain DINO trained on the chips.",
     "caption": "Where the network responds most strongly on six test chips (white box = the vehicle), before any fine-tuning. The ImageNet start (left maps) is already roughly on the vehicle; after practicing on the chips (right maps) the hottest spot sits on the vehicle almost every time. Three of the six test chips are shown; open the file for all six.",
     "key": "Labels printed on the image: 'ImageNet start (no SSL)' = the ImageNet start; 'A1 DINO on ATRNet (in-domain, split 1)' = plain DINO trained on the ATRNet-STAR chips, repetition 1; 'box 10 %' = the share of the chip covered by the vehicle box.",
     "width_hint": "full",
     "crop": {
      "x": 0.0,
      "y": 0.0,
      "w": 0.2,
      "h": 0.5
     },
     "click_to_open": true,
     "bytes": 600235,
     "datasets": "SSL on: ATRNet-STAR chips and SARDet-100K scenes · maps drawn on: ATRNet-STAR test chips, before any fine-tuning"
    },
    {
     "type": "text",
     "beat": "means",
     "html": "<p>The small network does learn radar from unlabeled radar, as long as the unlabeled pictures are the same kind of chips as the test. This is not our discovery; it is our baseline, and plain DINO becomes the reference method for the whole page. Nobody has 65,000 unlabeled chips of the exact vehicles they care about, though. What exists are big archives of whole scenes. Would those work as the unlabeled pile?</p>"
    },
    {
     "type": "finding",
     "finding_id": "ssl-on-own-chips-helps"
    },
    {
     "type": "recap",
     "text": "practice on the ATRNet-STAR chips themselves lifts 1 %-label accuracy from 21 % to 35 % (known before us; our baseline); plain DINO is the reference"
    }
   ]
  },
  {
   "id": "ch08-archive-loss",
   "number": 8,
   "title": "The SARDet-100K archive, and a surprise",
   "eyebrow": "The puzzle, 2026-11-17",
   "question": "Would a big archive of whole scenes work as the unlabeled pile?",
   "closing_question": "Why would more data make the network worse? We looked inside.",
   "colour": "green",
   "finding_id": "scene-archive-training-hurts-on-sardet",
   "date": "2026-11-17",
   "blocks": [
    {
     "type": "text",
     "html": "<p>Here is the archive. SARDet-100K: 94,034 training scenes stitched from nine older collections. A ship alone on open water. A harbour with ships along piers. An airport apron with parked aircraft. Rows of cars. A near-empty sea with one tiny ship. A dense city with a bridge. Nine sensors, from airborne radar at 0.1 meters per pixel to satellites at 25 meters, and three quarters of the pictures are small 256-pixel images that our pipeline stretches to 512 before anything is cut from them. Our sponsors asked the natural question: would these richer, bigger scenes give a better starting network than the little chips?</p>"
    },
    {
     "type": "figure",
     "src": "story/img/sardet_scenes.jpg",
     "alt": "Six radar scenes from SARDet-100K, from a ship on open water to a dense city.",
     "caption": "SARDet-100K again: nine collections, 0.1 to 25 m per pixel, near-empty sea to dense city. This mix matters later: a random window cut from the near-empty sea scene contains nothing to learn from.",
     "width_hint": "medium",
     "bytes": 231805,
     "datasets": "Pictures from: SARDet-100K (the scene archive used for self-supervised training)"
    },
    {
     "type": "text",
     "beat": "expected",
     "html": "<p>The sponsors' hope, and ours: bigger, richer scenes should give a better starting network. At worst, we thought, the gain would be smaller.</p>"
    },
    {
     "type": "text",
     "beat": "saw",
     "html": "<p>Two of the three methods made the network worse than doing nothing. Plain DINO on the scenes: 17.8 / 41.8 / 72.3 at 1 / 3 / 10 % labels, against 20.7 / 43.4 / 71.7 for the ImageNet start, below it on every repetition at 1 and 3 %, barely level at 10 %. LeJEPA collapses to 12.3 / 32.8 / 64.6, below the start everywhere. Only SparK rises, to 22.7 / 48.0 / 73.9, above on every repetition at every budget. Set against the same methods trained on the chips themselves (35.1, 36.2, 24.7 at 1 %), the loss is enormous: DINO on scenes is 17 points behind DINO on chips, from a change of pictures and of the view geometry that comes with scenes (chapter 14 shows the recipe difference alone is worth about a point).</p>"
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "atrnet_acc",
     "title": "ATRNet-STAR chip test: accuracy on the official test set (40 types, %), unlabeled pile = SARDet-100K's scenes, with the chip-trained twins for contrast",
     "metric_label": "accuracy on the official test set, %",
     "group_by_pool": true,
     "rows": [
      {
       "label": "no self-supervised training",
       "method_id": "a0",
       "colour_role": "start",
       "pool": "no pile",
       "values": [
        20.7,
        43.4,
        71.7
       ]
      },
      {
       "label": "plain DINO on the scenes",
       "method_id": "xa_dino",
       "colour_role": "plain",
       "pool": "SARDet-100K",
       "values": [
        17.8,
        41.8,
        72.3
       ]
      },
      {
       "label": "LeJEPA on the scenes",
       "method_id": "xa_lejepa",
       "colour_role": "plain",
       "pool": "SARDet-100K",
       "values": [
        12.3,
        32.8,
        64.6
       ]
      },
      {
       "label": "SparK on the scenes",
       "method_id": "xa_spark",
       "colour_role": "plain",
       "pool": "SARDet-100K",
       "values": [
        22.7,
        48.0,
        73.9
       ]
      },
      {
       "label": "plain DINO on the ATRNet-STAR chips (chapter 7)",
       "method_id": "a1",
       "colour_role": "contrast",
       "pool": "ATRNet-STAR chips",
       "faded": true,
       "values": [
        35.1,
        55.9,
        77.6
       ]
      },
      {
       "label": "LeJEPA on the ATRNet-STAR chips (chapter 7)",
       "method_id": "a2",
       "colour_role": "contrast",
       "pool": "ATRNet-STAR chips",
       "faded": true,
       "values": [
        36.2,
        56.6,
        75.5
       ]
      },
      {
       "label": "SparK on the ATRNet-STAR chips (chapter 7)",
       "method_id": "a3",
       "colour_role": "contrast",
       "pool": "ATRNet-STAR chips",
       "faded": true,
       "values": [
        24.7,
        50.3,
        74.6
       ]
      }
     ],
     "reference": {
      "label": "no self-supervised training",
      "method_id": "a0"
     },
     "pairs": [
      {
       "a": "xa_dino",
       "b": "a0",
       "label": "plain DINO on the scenes minus no self-supervised training",
       "expected_sign": "negative",
       "note": "below on every repetition at 1 and 3 %, barely above at 10 % (1 %: -3.6 / -2.8 / -2.6; 3 %: -1.4 / -1.1 / -2.2; 10 %: +0.1 / +1.2 / +0.4; means -3.0 / -1.6 / +0.5)"
      },
      {
       "a": "xa_lejepa",
       "b": "a0",
       "label": "LeJEPA on the scenes minus no self-supervised training",
       "expected_sign": "negative",
       "note": "below on every repetition at every budget (-8.5 / -10.6 / -7.2)"
      },
      {
       "a": "xa_spark",
       "b": "a0",
       "label": "SparK on the scenes minus no self-supervised training",
       "expected_sign": "positive",
       "note": "above on every repetition at every budget (1 %: +0.7 / +2.5 / +2.5; 3 %: +4.6 / +5.6 / +3.7; 10 %: +2.8 / +2.3 / +1.6)"
      },
      {
       "a": "xa_dino",
       "b": "a1",
       "label": "plain DINO on the scenes minus plain DINO on the chips",
       "expected_sign": "negative",
       "note": "below on every repetition at every budget (-17.4 / -14.1 / -5.4)"
      }
     ],
     "animate": "grow",
     "note": "Faded bars: the same three recipes practiced on the ATRNet-STAR chips (chapter 7), same test and same scale. Repetition values of plain DINO on the scenes: 1 %: 17.1 / 18.0 / 18.1; 3 %: 41.4 / 41.8 / 42.3; 10 %: 71.3 / 72.8 / 72.7."
    },
    {
     "type": "figure",
     "src": "/file/SARDet_to_ATR/outputs/compare/scene_maps_split1_web.jpg",
     "alt": "Six radar scenes with white annotation boxes, each followed by heat maps for four networks: the ImageNet start, plain DINO on the scenes, LeJEPA and SparK.",
     "caption": "Where each network responds most strongly in a whole scene before any fine-tuning (white boxes = the annotated objects, drawn for you). The ImageNet start already lights up on ships and aircraft; after plain DINO on these scenes the response spreads over water and edges. Chapter 9 measures this.",
     "key": "Labels printed on the image: 'ImageNet start (no SSL)' = the ImageNet start; 'DINO on SARDet' = plain DINO on SARDet-100K; 'LeJEPA on SARDet' = LeJEPA; 'SparK on SARDet' = SparK; 'boxes 1 %' = the share of the scene covered by annotated boxes.",
     "width_hint": "full",
     "crop": {
      "x": 0.0,
      "y": 0.0,
      "w": 0.556,
      "h": 1.0
     },
     "click_to_open": true,
     "bytes": 734289,
     "datasets": "SSL on: SARDet-100K scenes · maps drawn on: SARDet-100K scenes, before any fine-tuning"
    },
    {
     "type": "text",
     "beat": "means",
     "html": "<p>Practicing on these scenes taught the network the scenes, the wrong lesson when the job is small ATRNet-STAR chips from another dataset. A suspicion forms: a chip is 128 pixels of mostly vehicle, a scene is 512 pixels of mostly background, and random crops of such scenes may teach 'which stretch of water is this' instead of 'what is this object'. That is a hypothesis, not yet evidence. Ninety-four thousand radar pictures, and the network got worse at recognising a truck than if it had seen none of them. Why would more data do that? To find out, we looked inside.</p>"
    },
    {
     "type": "callout",
     "tone": "scope",
     "html": "<p><span class='dot green'></span> the loss holds for this archive; chapter 19 shows a second archive where it does not happen; the cause is still open (chapter 22).</p>"
    },
    {
     "type": "finding",
     "finding_id": "scene-archive-training-hurts-on-sardet"
    },
    {
     "type": "recap",
     "text": "same recipes, scenes instead of chips: two of three land below no practice (17.8 against 20.7 at 1 %); suspicion: whole-scene views teach the background"
    }
   ]
  },
  {
   "id": "ch09-looks",
   "number": 9,
   "title": "Where the network looks",
   "eyebrow": "Looking inside, 2026-11-19",
   "question": "Why did scene training make the network worse?",
   "closing_question": "SparK kept its eye on the objects. Was that why it survived?",
   "colour": "yellow",
   "finding_id": "where-the-network-looks",
   "date": "2026-11-19",
   "blocks": [
    {
     "type": "text",
     "html": "<p>Accuracy tells you which training worked. It does not tell you why. So we used a cheap trick: take each trained network exactly as it is, before it has seen a single label, push a test picture through it, and mark where it responds most strongly. If that peak falls inside the box drawn around the object, the network is looking at the object. We did this on 2,000 ATRNet-STAR chips and 1,500 whole scenes, using the datasets' boxes only to score the maps.</p>"
    },
    {
     "type": "text",
     "beat": "expected",
     "html": "<p>After chapter 8 we expected the DINO and LeJEPA networks trained on scenes to be looking at backgrounds, and any fix to pull the hot spot back onto the object.</p>"
    },
    {
     "type": "text",
     "beat": "saw",
     "html": "<p>On the chips, the ImageNet start, which has never seen radar, already peaks inside the vehicle box on 47 % of chips. Plain DINO trained on the chips themselves: 87 % for the chapter-7 network (one repetition; our own training program's version of the same recipe, chapter 14, 81 to 84 %). Trained on the scenes: 17 to 19 %. The practice taught the network to look at the surroundings, and on a chip the surroundings are ground speckle. LeJEPA sits at 21 to 31 %, SparK at 14 to 16 %. Whole scenes show the same. The start peaks on an annotated object in 36 % of scenes; plain DINO trained on those very scenes in 8 to 11 %. A ship at sea has become 'sea'.</p>"
    },
    {
     "type": "figure",
     "src": "/file/SARDet_to_ATR/outputs/compare/response_maps_split1_web.jpg",
     "alt": "Six ATRNet-STAR chips with a white box around the vehicle, followed by heat maps of where four networks respond most strongly: the ImageNet start, plain DINO trained on the chips, plain DINO trained on the scenes, and LeJEPA trained on the scenes.",
     "caption": "Where each network 'looks' on a vehicle chip before fine-tuning. The white box is the vehicle. Training on the chips themselves centers the response on the vehicle; plain self-supervised training on scenes with the same recipe looks everywhere but the vehicle. This matches the accuracy numbers. Three of the six test chips are shown; open the file for all six.",
     "key": "Labels printed on the image: 'ImageNet start (no SSL)' = the ImageNet start; 'A1 DINO on ATRNet (in-domain, split 1)' = plain DINO trained on the ATRNet-STAR chips; 'XA DINO on SARDet' = plain DINO trained on SARDet-100K's scenes; 'XA LeJEPA on SARDet' = LeJEPA trained on the scenes.",
     "width_hint": "full",
     "crop": {
      "x": 0.0,
      "y": 0.0,
      "w": 0.333,
      "h": 0.5
     },
     "click_to_open": true,
     "bytes": 600235,
     "datasets": "SSL on: ATRNet-STAR chips and SARDet-100K scenes · maps drawn on: ATRNet-STAR test chips, before any fine-tuning"
    },
    {
     "type": "figure",
     "src": "/file/SARDet_to_ATR/outputs/compare/scene_maps_split1_web.jpg",
     "alt": "Six whole radar scenes with white annotation boxes, followed by heat maps for the ImageNet start, plain DINO on the scenes, LeJEPA and SparK.",
     "caption": "The same measurement on whole scenes. Hot colors mark the strongest response; white boxes are the annotations, drawn for you only. The start already lights up on the objects; after plain self-supervised training on these scenes the response spreads over the background. Three of the six test scenes are shown; open the file for all six.",
     "key": "Labels printed on the image: 'ImageNet start (no SSL)' = the ImageNet start; 'DINO on SARDet' = plain DINO on SARDet-100K; 'LeJEPA on SARDet' = LeJEPA; 'SparK on SARDet' = SparK.",
     "width_hint": "full",
     "crop": {
      "x": 0.0,
      "y": 0.0,
      "w": 0.556,
      "h": 0.5
     },
     "click_to_open": true,
     "bytes": 734289,
     "datasets": "SSL on: SARDet-100K scenes · maps drawn on: SARDet-100K scenes, before any fine-tuning"
    },
    {
     "type": "chart",
     "kind": "diagnostic",
     "test": "diagnostic",
     "title": "A diagnostic, not a score: share of pictures whose strongest response lies inside an annotated box (%)",
     "metric_label": "peak inside the box, % of pictures",
     "source": "tracker/data/maps.json",
     "rows": [],
     "reference": null,
     "panels": [
      {
       "title": "Vehicle chips (2,000 test chips; a vehicle box covers 17.2 % of a chip, so a network that looked at random would land inside the box about 17 % of the time)",
       "metric_label": "%",
       "reference": {
        "label": "ImageNet start",
        "value": 47.4
       },
       "x_labels": [
        "repetition 1",
        "repetition 2",
        "repetition 3"
       ],
       "rows": [
        {
         "label": "plain DINO on the chips",
         "method_id": "diag-a1",
         "colour_role": "contrast",
         "values": [
          87.4,
          null,
          null
         ],
         "note": "the chapter-7 network, repetition 1; our own training program (the object-window engine of chapter 11) running the same recipe gives 83.7 / 83.2 / 81.0"
        },
        {
         "label": "plain DINO on the scenes",
         "method_id": "diag-xa_dino",
         "colour_role": "plain",
         "values": [
          17.8,
          17.2,
          19.4
         ]
        },
        {
         "label": "LeJEPA on the scenes",
         "method_id": "diag-xa_lejepa",
         "colour_role": "plain",
         "values": [
          28.6,
          21.1,
          31.4
         ]
        },
        {
         "label": "SparK on the scenes",
         "method_id": "diag-xa_spark",
         "colour_role": "plain",
         "values": [
          16.0,
          13.9,
          15.2
         ]
        }
       ]
      },
      {
       "title": "Whole scenes (1,500 test scenes; the boxes cover 3.4 % of a scene, so random looking would score about 3 %)",
       "metric_label": "%",
       "reference": {
        "label": "ImageNet start",
        "value": 36.4
       },
       "x_labels": [
        "repetition 1",
        "repetition 2",
        "repetition 3"
       ],
       "rows": [
        {
         "label": "plain DINO on the scenes",
         "method_id": "diag-s-xa_dino",
         "colour_role": "plain",
         "values": [
          7.6,
          11.1,
          10.6
         ]
        },
        {
         "label": "LeJEPA on the scenes",
         "method_id": "diag-s-xa_lejepa",
         "colour_role": "plain",
         "values": [
          8.5,
          7.8,
          7.5
         ]
        },
        {
         "label": "SparK on the scenes",
         "method_id": "diag-s-xa_spark",
         "colour_role": "plain",
         "values": [
          26.8,
          32.7,
          33.4
         ]
        }
       ]
      }
     ],
     "note": "Read inside one method family only; across families the map is not a score. The object-window networks' values are held back until chapter 11."
    },
    {
     "type": "animation",
     "kind": "slider",
     "params": {
      "before_src": "/file/SARDet_to_ATR/outputs/compare/response_maps_split1_web.jpg",
      "after_src": "/file/SARDet_to_ATR/outputs/compare/response_maps_split1_web.jpg",
      "before_label": "ImageNet start",
      "after_label": "plain DINO on the scenes",
      "before_crop": {
       "x": 0.0667,
       "y": 0.0,
       "w": 0.0667,
       "h": 1.0
      },
      "after_crop": {
       "x": 0.2,
       "y": 0.0,
       "w": 0.0667,
       "h": 1.0
      },
      "second": {
       "before_src": "/file/SARDet_to_ATR/outputs/compare/scene_maps_split1_web.jpg",
       "after_src": "/file/SARDet_to_ATR/outputs/compare/scene_maps_split1_web.jpg",
       "before_label": "ImageNet start",
       "after_label": "plain DINO on the scenes",
       "before_crop": {
        "x": 0.111,
        "y": 0.0,
        "w": 0.111,
        "h": 1.0
       },
       "after_crop": {
        "x": 0.222,
        "y": 0.0,
        "w": 0.111,
        "h": 1.0
       }
      }
     },
     "caption": "Drag from the ImageNet start to plain DINO on the scenes and watch the hot spot leave the vehicle (left, six chips) and leave the ships and aircraft (right, six scenes)."
    },
    {
     "type": "text",
     "beat": "means",
     "html": "<p>This picture is consistent with the loss being a background habit, and it is also where we must be careful. Inside one family of methods (one recipe and its variants, which differ only in how their training views are cut), a sharper map and a higher accuracy go together. Across different families they do not: SparK has one of the weakest chip maps and the second-best scene-trained accuracy. So the maps explain; they do not score. One method did keep its eye on the objects in the scenes. Was that why it survived?</p>"
    },
    {
     "type": "finding",
     "finding_id": "where-the-network-looks"
    },
    {
     "type": "recap",
     "text": "the maps suggest why: before any labels, the scene-practiced network looks at the ground, not the vehicle (18 % of chips against 47 % for the start); the maps explain, they do not score"
    }
   ]
  },
  {
   "id": "ch10-exception",
   "number": 10,
   "title": "The one method that survived",
   "eyebrow": "The exception, 2026-11-17",
   "question": "Why did SparK survive scene training when the other two did not?",
   "closing_question": "If the views were cut around the things in each scene, would DINO carry over too? And what counts as a 'thing' when nothing is labeled?",
   "colour": "yellow",
   "finding_id": "masked-image-method-is-the-exception",
   "date": "2026-11-17",
   "blocks": [
    {
     "type": "text",
     "html": "<p>A story that explains the two failing methods must also explain the one that did not fail. SparK was the weakest of the three on the chip pile, 24.7 against 35.1. Yet after training on the scenes it is the only plain method above the ImageNet start on the ATRNet-STAR chips, and, as chapter 15 shows, the best plain method on the archive's own SARDet-100K detection test too.</p>"
    },
    {
     "type": "text",
     "beat": "expected",
     "html": "<p>If 'scene training teaches the scene' were the whole story, all three methods should fall together.</p>"
    },
    {
     "type": "text",
     "beat": "saw",
     "html": "<p>On the ATRNet-STAR chips, SparK from scenes scores 22.7 / 48.0 / 73.9, above the start on every repetition at every budget (+1.9 / +4.6 / +2.2), though still about two points below its own chip-trained version at 1 and 3 % and 0.6 below at 10 %, on every repetition. On the SARDet-100K detection test it gains +0.7 / +0.6 / +0.7 mAP points, again on every repetition. And on whole scenes its strongest response still lands on an annotated object 27 to 33 % of the time, three times as often as plain DINO's 8 to 11 %. It did not learn 'which scene is this'.</p>"
    },
    {
     "type": "figure",
     "src": "/file/SARDet_to_ATR/outputs/compare/scene_maps_split1_web.jpg",
     "alt": "Six whole radar scenes followed by heat maps; the plain DINO maps spread over water and edges while the SparK maps keep lighting up on the ships and aircraft.",
     "caption": "Two networks trained on the same scenes. Plain DINO (second map column) spreads its response over water and edges; SparK (fourth map column) keeps lighting up on the ships and aircraft.",
     "key": "Labels printed on the image: 'DINO on SARDet' = plain DINO on SARDet-100K; 'SparK on SARDet' = SparK; 'LeJEPA on SARDet' = LeJEPA; 'ImageNet start (no SSL)' = the ImageNet start.",
     "width_hint": "full",
     "crop": {
      "x": 0.0,
      "y": 0.0,
      "w": 0.556,
      "h": 1.0
     },
     "click_to_open": true,
     "bytes": 734289,
     "datasets": "SSL on: SARDet-100K scenes · maps drawn on: SARDet-100K scenes, before any fine-tuning"
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "atrnet_acc",
     "title": "ATRNet-STAR chip test: accuracy on the official test set (40 types, %), SparK from the scenes and from the chips",
     "metric_label": "accuracy on the official test set, %",
     "group_by_pool": true,
     "rows": [
      {
       "label": "no self-supervised training",
       "method_id": "a0",
       "colour_role": "start",
       "pool": "no pile",
       "values": [
        20.7,
        43.4,
        71.7
       ]
      },
      {
       "label": "SparK on the scenes",
       "method_id": "xa_spark",
       "colour_role": "plain",
       "pool": "SARDet-100K",
       "values": [
        22.7,
        48.0,
        73.9
       ]
      },
      {
       "label": "SparK on the chips (chapter 7)",
       "method_id": "a3",
       "colour_role": "contrast",
       "pool": "ATRNet-STAR chips",
       "faded": true,
       "values": [
        24.7,
        50.3,
        74.6
       ]
      },
      {
       "label": "plain DINO on the scenes, for contrast",
       "method_id": "xa_dino",
       "colour_role": "plain",
       "pool": "SARDet-100K",
       "faded": true,
       "values": [
        17.8,
        41.8,
        72.3
       ]
      }
     ],
     "reference": {
      "label": "no self-supervised training",
      "method_id": "a0"
     },
     "pairs": [
      {
       "a": "xa_spark",
       "b": "a0",
       "label": "SparK on the scenes minus no self-supervised training",
       "expected_sign": "positive",
       "note": "every repetition at every budget (1 %: +0.7 / +2.5 / +2.5; 3 %: +4.6 / +5.6 / +3.7; 10 %: +2.8 / +2.3 / +1.6)"
      },
      {
       "a": "xa_spark",
       "b": "a3",
       "label": "SparK on the scenes minus SparK on the chips",
       "expected_sign": "negative",
       "note": "below on every repetition (-2.0 / -2.3 / -0.6)"
      }
     ],
     "animate": "dots"
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "sardet_map",
     "title": "SARDet-100K detection test: mAP in points (6 classes, official test set)",
     "metric_label": "mAP on the official test set, points",
     "rows": [
      {
       "label": "no self-supervised training",
       "method_id": "d_base",
       "colour_role": "start",
       "values": [
        15.7,
        21.3,
        28.5
       ]
      },
      {
       "label": "SparK",
       "method_id": "d_spark",
       "colour_role": "plain",
       "values": [
        16.4,
        21.9,
        29.2
       ]
      },
      {
       "label": "plain DINO",
       "method_id": "d_dino",
       "colour_role": "plain",
       "values": [
        16.0,
        21.6,
        28.3
       ]
      }
     ],
     "reference": {
      "label": "no self-supervised training",
      "method_id": "d_base"
     },
     "pairs": [
      {
       "a": "d_spark",
       "b": "d_base",
       "label": "SparK minus no self-supervised training",
       "expected_sign": "positive",
       "note": "every repetition at every budget (1 %: +0.6 / +0.6 / +1.0; 3 %: +0.6 / +0.4 / +0.7; 10 %: +0.9 / +0.4 / +0.7)"
      },
      {
       "a": "d_dino",
       "b": "d_base",
       "label": "plain DINO minus no self-supervised training",
       "expected_sign": "none",
       "note": "+0.3 / +0.3 / -0.2; ahead on seven of nine comparisons (one of them +0.04, effectively zero)"
      }
     ],
     "animate": "dots",
     "note": "A different ruler: detection points. On this test a single point is a large gain."
    },
    {
     "type": "chart",
     "kind": "diagnostic",
     "test": "diagnostic",
     "title": "A diagnostic, not a score: share of scenes whose strongest response lies on an annotated object (%)",
     "metric_label": "peak on an annotated object, % of 1,500 test scenes",
     "source": "tracker/data/maps.json",
     "rows": [],
     "reference": null,
     "panels": [
      {
       "title": "Whole scenes, three repetitions per method",
       "metric_label": "%",
       "reference": {
        "label": "ImageNet start",
        "value": 36.4
       },
       "x_labels": [
        "repetition 1",
        "repetition 2",
        "repetition 3"
       ],
       "rows": [
        {
         "label": "plain DINO on the scenes",
         "method_id": "diag-s10-xa_dino",
         "colour_role": "plain",
         "values": [
          7.6,
          11.1,
          10.6
         ]
        },
        {
         "label": "LeJEPA",
         "method_id": "diag-s10-xa_lejepa",
         "colour_role": "plain",
         "values": [
          8.5,
          7.8,
          7.5
         ]
        },
        {
         "label": "SparK",
         "method_id": "diag-s10-xa_spark",
         "colour_role": "plain",
         "values": [
          26.8,
          32.7,
          33.4
         ]
        }
       ]
      }
     ],
     "note": "SparK keeps its strongest response on objects three times as often as DINO and LeJEPA."
    },
    {
     "type": "figure",
     "src": "/file/Experiments/mobileNetv2_SparK/outputs/ssl/20261027-153237_A3_spark_ssl_mobilenetv2_seed0/charts/reconstruction_epoch100.png",
     "alt": "Six ATRNet-STAR chips in three columns: the whole view, the same view with hidden patches blacked out, and the view with the hidden patches filled in by the network as smooth gray blurs.",
     "caption": "What SparK produces when asked to fill in hidden patches (right column): smooth, speckle-free guesses of where the bright structure continues. Left: the view; middle: what the network was allowed to see.",
     "width_hint": "small",
     "collapsed": true,
     "collapse_title": "What the SparK network actually draws (after 100 passes)",
     "click_to_open": true,
     "bytes": 394393,
     "datasets": "SSL on: ATRNet-STAR chips (SparK reconstructions) · no fine-tuning or test shown"
    },
    {
     "type": "text",
     "beat": "means",
     "html": "<p>Scene training is not doomed; it depends on what the exercise learns from a scene. We do not know for certain why SparK behaves this way; a plausible reading, not a measured one, is that filling in local patches rewards local structure rather than whole-image identity. It is also the most expensive of the three (about 19 graphics-card hours per run). Our suspicion at this point was that DINO and LeJEPA learned the scene because their views are random windows of the scene. Chapter 11 tests where the views sit; chapter 22 later shows that the share of empty, background-only views is not what makes this archive hurt. The question writes itself: if DINO's practice views were cut around the things in each scene instead of anywhere in it, would it carry over too? But what counts as a 'thing' when nobody has labeled anything?</p>"
    },
    {
     "type": "finding",
     "finding_id": "masked-image-method-is-the-exception"
    },
    {
     "type": "recap",
     "text": "the one plain method that survived scene practice is the one that fills in hidden patches, and on scenes it keeps looking at objects; the views are the suspect"
    }
   ]
  },
  {
   "id": "ch11-object-windows",
   "number": 11,
   "title": "Cut the views around the bright things",
   "eyebrow": "The fix, 2026-11-18",
   "question": "Can views cut around label-free 'things' repair scene training?",
   "closing_question": "We threw the whole-scene views away on purpose. Did we have to?",
   "colour": "yellow",
   "finding_id": "object-window-training-fixes-transfer",
   "date": "2026-11-18",
   "blocks": [
    {
     "type": "text",
     "html": "<p>Radar gives us a gift here. Targets are bright. So we wrote a rule with no learning in it: split each scene into small patches of similar brightness, keep the patches clearly brighter than the scene's own median, join fragments that lie within five pixels of each other so an aircraft or a row of cars becomes one blob, drop anything tiny, and draw a box around what is left. About sixty blobs per scene, most of them ten pixels across. It is not a detector: it grabs bright coastline and roads too, and only six percent of its boxes are centered on an annotated object. Remember that. It matters later.</p>"
    },
    {
     "type": "figure",
     "src": "story/img/windows_vs_regions.jpg",
     "alt": "One airport radar scene shown twice: on the left six random square windows, two large orange and four small blue, several over empty tarmac; on the right green boxes around the bright blobs found by the brightness rule.",
     "caption": "The one idea behind the method, on one airport scene. Left: the six windows plain DINO would cut at random (two wide in orange, four small in blue); several hold nothing but tarmac. Right: green boxes around the bright blobs found by the brightness rule (the parked aircraft and a few bright ground features), with no labels involved at any step; the rule found 47 blobs here, 22 of them at least 12 pixels across, and the 20 largest are drawn. Object-window training cuts its views around boxes like these and uses no whole-scene view at all.",
     "width_hint": "full",
     "bytes": 115786,
     "datasets": "Picture from: SARDet-100K (one airport scene)"
    },
    {
     "type": "callout",
     "tone": "note",
     "html": "<p><b>How the green boxes were made</b> (the same rule in every object-window run). The scene is scaled to 512 pixels across. It is split into small patches of similar brightness (a classic pixel-grouping method, Felzenszwalb segmentation, with scale 60, smoothing 1.0 and a minimum patch of 12 pixels; settings listed so the run can be repeated). Patches whose mean brightness is more than 0.12 (on a 0 to 1 scale) above the scene's median brightness are kept and touching ones are merged. Bright fragments within 5 pixels of each other are joined so an aircraft or a row of cars becomes one blob. Blobs under 12 pixels are dropped. Each blob's bounding box is a region. Training only uses regions at least 12 pixels wide or high and cuts a window around each: the region plus a margin for the wide views, a part of it for the small views. No labels are involved at any step. Three words, used consistently from here on: a blob is the bright patch the rule found; its box (the rectangle around it, also called a region in our files) is what a finder hands to training; a window is the view cut around that box, wider for the teacher side and tighter for the student side.</p>"
    },
    {
     "type": "text",
     "html": "<p>Then we changed DINO in one way. Instead of two wide and eight small views cut anywhere in the scene, every view is cut around one of those blobs and sized from it: a wider window with some surroundings for the teacher side, a tighter window for the student side, eighteen views per scene, and no whole-scene view at all. We call this <b>object-window training</b>. We wrote our own training program for this; on this page it is 'the object-window engine'. It can also run ordinary plain DINO, which is how chapter 14 checks it against chapter 7.</p>"
    },
    {
     "type": "animation",
     "kind": "windows",
     "params": {
      "scene_src": "story/img/windows_vs_regions.jpg",
      "mode": "random-vs-regions",
      "n_wide": 2,
      "n_small": 4,
      "regions_label": "bright blobs found by the brightness rule",
      "counter_label": "windows holding bright structure",
      "caption_left": "plain DINO: windows at random",
      "caption_right": "object-window training: windows on the brightness rule's blobs",
      "left_crop": {
       "x": 0.015,
       "y": 0.072,
       "w": 0.478,
       "h": 0.774
      },
      "right_crop": {
       "x": 0.507,
       "y": 0.072,
       "w": 0.478,
       "h": 0.774
      }
     },
     "caption": "Left: six random windows slide into place one by one. Right: the green blobs fade in, then a wider and a tighter window are cut around each. Same scene, same window sizes; only the places differ, and the counter checks whether each window is centered on something bright."
    },
    {
     "type": "text",
     "beat": "expected",
     "html": "<p>A trap and a hope. The trap: small windows might help simply by being small. So we ran the identical recipe with windows of exactly the same sizes dropped at random places, <b>the random-place control</b>. The hope: that placement, not size, would carry the gain.</p>"
    },
    {
     "type": "text",
     "beat": "saw",
     "html": "<p>Object-window training reaches 27.2 / 49.0 / 73.7 on the ATRNet-STAR chips: 9.4 / 7.1 / 1.4 points above plain DINO on the same scenes, and 6.4 / 5.5 / 2.0 above the ImageNet start, on every repetition at every budget. The random-place control gets 20.9 / 45.4 / 72.7, about a third of the gain at 1 %. Object windows beat their own control by 6.3 / 3.6 / 1.0 on every repetition. And the network's peak is back inside the vehicle box on about 60 % of chips, three times plain DINO's 18 %.</p>"
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "atrnet_acc",
     "title": "ATRNet-STAR chip test: accuracy on the official test set (40 types, %), unlabeled pile = SARDet-100K's scenes",
     "metric_label": "accuracy on the official test set, %",
     "rows": [
      {
       "label": "no self-supervised training",
       "method_id": "a0",
       "colour_role": "start",
       "values": [
        20.7,
        43.4,
        71.7
       ]
      },
      {
       "label": "plain DINO on the scenes",
       "method_id": "xa_dino",
       "colour_role": "plain",
       "values": [
        17.8,
        41.8,
        72.3
       ]
      },
      {
       "label": "random-place control (same sizes, random spots)",
       "method_id": "xa_ror",
       "colour_role": "control",
       "values": [
        20.9,
        45.4,
        72.7
       ]
      },
      {
       "label": "object-window training",
       "method_id": "xa_ro",
       "colour_role": "method",
       "values": [
        27.2,
        49.0,
        73.7
       ]
      }
     ],
     "reference": {
      "label": "no self-supervised training",
      "method_id": "a0"
     },
     "second_reference": {
      "label": "plain DINO on the scenes",
      "method_id": "xa_dino",
      "style": "dotted"
     },
     "pairs": [
      {
       "a": "xa_ro",
       "b": "xa_dino",
       "label": "object windows minus plain DINO",
       "expected_sign": "positive",
       "note": "every repetition at every budget (1 %: +10.5 / +9.3 / +8.5; 3 %: +7.3 / +7.5 / +6.5; 10 %: +2.1 / +1.0 / +1.1)"
      },
      {
       "a": "xa_ror",
       "b": "xa_dino",
       "label": "random-place control minus plain DINO",
       "expected_sign": "positive",
       "note": "1 %: +3.2 / +3.2 / +3.1; 3 %: +4.1 / +4.4 / +2.3; 10 %: +1.2 / +0.2 / -0.0 (eight of nine; the ninth is a hair below zero, -0.05 at 10 %, which the result table prints as -0.0)"
      },
      {
       "a": "xa_ro",
       "b": "xa_ror",
       "label": "object windows minus their control (placement alone)",
       "expected_sign": "positive",
       "note": "every repetition at every budget (1 %: +7.3 / +6.0 / +5.4; 3 %: +3.3 / +3.1 / +4.2; 10 %: +0.9 / +0.8 / +1.2)"
      },
      {
       "a": "xa_ro",
       "b": "a0",
       "label": "object windows minus no self-supervised training",
       "expected_sign": "positive",
       "note": "every repetition at every budget (1 %: +6.9 / +6.5 / +5.9; 3 %: +6.0 / +6.3 / +4.3; 10 %: +2.3 / +2.2 / +1.5)"
      }
     ],
     "animate": "grow-then-dots",
     "note": "The control recovers about a third of the gain at 1 %; the other two thirds come from where the windows sit. Repetition values at 1 %: object windows 27.6 / 27.3 / 26.6; control 20.3 / 21.3 / 21.2."
    },
    {
     "type": "chart",
     "kind": "diagnostic",
     "test": "diagnostic",
     "title": "A diagnostic, not a score: share of test chips whose strongest response lies inside the vehicle box (%)",
     "metric_label": "peak inside the vehicle box, % of 2,000 test chips",
     "source": "tracker/data/maps.json",
     "rows": [],
     "reference": null,
     "panels": [
      {
       "title": "Vehicle chips, three repetitions per method",
       "metric_label": "%",
       "reference": {
        "label": "ImageNet start",
        "value": 47.4
       },
       "x_labels": [
        "repetition 1",
        "repetition 2",
        "repetition 3"
       ],
       "rows": [
        {
         "label": "object-window training",
         "method_id": "diag-xa_ro",
         "colour_role": "method",
         "values": [
          62.1,
          56.2,
          59.2
         ]
        },
        {
         "label": "plain DINO on the scenes",
         "method_id": "diag-xa_dino-11",
         "colour_role": "plain",
         "values": [
          17.8,
          17.2,
          19.4
         ]
        },
        {
         "label": "random-place control",
         "method_id": "diag-xa_ror",
         "colour_role": "control",
         "values": [
          13.1,
          13.8,
          19.1
         ]
        }
       ]
      }
     ],
     "note": "Chapter 9's measurement again, with the new networks: object windows put the hottest response back on the vehicle; the random-place control does not."
    },
    {
     "type": "figure",
     "src": "/file/RegionSSL/outputs/segment_lab/felz_grouped.png",
     "alt": "Twelve radar scenes, one per row: the scene, the blobs found by the brightness rule tinted in colors, and the same blobs with the dataset's annotation boxes drawn in green.",
     "caption": "The brightness rule in action on very different scenes (the first rows of a tall strip; scroll or open the file for all twelve). Colored blobs are what the rule found with no labels at all; the green boxes are the dataset's own annotations, drawn only so we could check how often a blob lands on an object (about 4 in 5 here). The rule is not a detector: it also grabs bright coastline and roads, and that turned out not to matter.",
     "key": "The panel titles printed on the image use the rule's file name, 'felz_grouped', and count 'hit' and 'touched' boxes ('hit' = an annotation box well covered by a blob; 'touched' = one that a blob at least overlaps).",
     "width_hint": "full",
     "crop": {
      "x": 0.0,
      "y": 0.0,
      "w": 1.0,
      "h": 0.34
     },
     "max_height_px": 720,
     "click_to_open": true,
     "bytes": 1737982,
     "datasets": "Pictures from: SARDet-100K scenes (the brightness rule's regions)"
    },
    {
     "type": "figure",
     "src": "/file/RegionSSL/outputs/box_zoom/felz_grouped_SADD-SAR-AIRcraft.png",
     "alt": "Pairs of zoomed crops around annotated objects: the crop with its green annotation box, and the same crop with the brightness rule's blob tinted; parked vehicles are covered, aircraft are only partly caught.",
     "caption": "Where the rule succeeds and fails. Vehicles in a car park are bright and compact, so the blob covers them. An aircraft at 1 m per pixel is a loose constellation of specks, so the rule often catches only a wing or the fuselage. Training still worked with these imperfect boxes, one of the surprises of the story.",
     "width_hint": "medium",
     "collapsed": true,
     "collapse_title": "A close look at where the rule succeeds and fails",
     "crop": {
      "x": 0.0,
      "y": 0.0,
      "w": 1.0,
      "h": 0.5
     },
     "max_height_px": 640,
     "click_to_open": true,
     "bytes": 1287093,
     "datasets": "Pictures from: SARDet-100K (its SADD and SAR-AIRcraft sources)"
    },
    {
     "type": "figure",
     "src": "/file/SARDet_to_ATR/outputs/compare/response_maps_split1_web.jpg",
     "alt": "Six ATRNet-STAR chips followed by heat maps for the networks trained on SARDet-100K's scenes: plain DINO, LeJEPA, SparK, whole-scene views plus object windows and its control, object-window training and its random-place control.",
     "caption": "Chapter 9's measurement again, with the new networks: object-window training (second-to-last column) puts the hottest response back on the vehicle; its random-place control (last column) does not. Three of the six test chips are shown; open the file for all six.",
     "key": "Labels printed on the image: 'XA DINO on SARDet' = plain DINO on SARDet-100K; 'RegionDINO object-only' = object-window training; 'RegionDINO object-only, random windows' = its random-place control; 'RegionDINO scene+object' = whole-scene views plus object windows (chapter 12).",
     "width_hint": "full",
     "crop": {
      "x": 0.0,
      "y": 0.0,
      "w": 0.667,
      "h": 0.5
     },
     "click_to_open": true,
     "bytes": 600235,
     "datasets": "SSL on: ATRNet-STAR chips and SARDet-100K scenes · maps drawn on: ATRNet-STAR test chips, before any fine-tuning"
    },
    {
     "type": "text",
     "beat": "means",
     "html": "<p>Where the practice views are cut decides whether scene training helps or hurts this small network on object chips. Part of the effect is small windows instead of whole scenes; two thirds of it is windows on bright structure. No labels and no large helper model are involved. We threw the whole-scene views away on purpose. Did we have to?</p>"
    },
    {
     "type": "finding",
     "finding_id": "object-window-training-fixes-transfer"
    },
    {
     "type": "recap",
     "text": "cut the views around label-free bright blobs and drop the scene views: 27.2 at 1 % against 17.8 for plain DINO and 20.7 for no practice; same-size random windows get a third of that gain, so placement carries two thirds"
    }
   ]
  },
  {
   "id": "ch12-scene-views",
   "number": 12,
   "title": "Do the whole-scene views have to go?",
   "eyebrow": "Second check, 2026-11-19",
   "question": "Did the whole-scene views have to go?",
   "closing_question": "The whole-scene views had to go. One more lever before the boundaries: is the gain just about the size of the window?",
   "colour": "yellow",
   "finding_id": "keeping-scene-views-loses-the-gain",
   "date": "2026-11-19",
   "blocks": [
    {
     "type": "text",
     "html": "<p>It would have been safer to keep the usual whole-scene views and simply add the object windows on top. The network would still see context. So we ran that version too, with its own random-place control, side by side.</p>"
    },
    {
     "type": "text",
     "beat": "expected",
     "html": "<p>Honestly, we thought the mixed version might be as good or better: more views, more context.</p>"
    },
    {
     "type": "text",
     "beat": "saw",
     "html": "<p>Keeping the scene views gives 20.2 / 45.7 / 73.4: above plain DINO by 2.5 / 3.9 / 1.1 on every repetition, but only about a third of what dropping them gives at 1 % labels (about half at 3 %, most of it at 10 %; +9.4 / +7.1 / +1.4), and at 1 % still half a point below the ImageNet start. Its random-place control sits within a point of plain DINO, so the small gain does come from the object placement, diluted. The maps say why: with the scene views present, the network's peak lands in the vehicle box on 12 to 21 % of chips, the same as plain DINO; without them, on about 60 %. As long as the scene views are there, the network keeps learning the scene. This version also costs twice the graphics-card time, because it runs two kinds of view through the network.</p>"
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "atrnet_acc",
     "title": "ATRNet-STAR chip test: accuracy on the official test set (40 types, %), unlabeled pile = SARDet-100K's scenes",
     "metric_label": "accuracy on the official test set, %",
     "rows": [
      {
       "label": "plain DINO on the scenes",
       "method_id": "xa_dino",
       "colour_role": "plain",
       "values": [
        17.8,
        41.8,
        72.3
       ]
      },
      {
       "label": "whole-scene views plus object windows",
       "method_id": "xa_rso",
       "colour_role": "method",
       "values": [
        20.2,
        45.7,
        73.4
       ]
      },
      {
       "label": "its random-place control",
       "method_id": "xa_rsor",
       "colour_role": "control",
       "values": [
        17.1,
        41.5,
        72.0
       ]
      },
      {
       "label": "object-window training (scene views dropped), for contrast",
       "method_id": "xa_ro",
       "colour_role": "method",
       "faded": true,
       "values": [
        27.2,
        49.0,
        73.7
       ]
      },
      {
       "label": "no self-supervised training",
       "method_id": "a0",
       "colour_role": "start",
       "faded": true,
       "values": [
        20.7,
        43.4,
        71.7
       ]
      }
     ],
     "reference": {
      "label": "plain DINO on the scenes",
      "method_id": "xa_dino"
     },
     "second_reference": {
      "label": "no self-supervised training",
      "method_id": "a0",
      "style": "dotted"
     },
     "pairs": [
      {
       "a": "xa_rso",
       "b": "xa_dino",
       "label": "whole-scene views plus object windows minus plain DINO",
       "expected_sign": "positive",
       "note": "every repetition at every budget (1 %: +2.5 / +2.9 / +2.0; 3 %: +4.1 / +4.4 / +3.2; 10 %: +2.1 / +0.4 / +0.9)"
      },
      {
       "a": "xa_rsor",
       "b": "xa_dino",
       "label": "its random-place control minus plain DINO",
       "expected_sign": "none",
       "note": "level: 1 %: -0.2 / -0.6 / -1.1; 3 %: +0.3 / +0.5 / -1.9; 10 %: +1.0 / -0.3 / -1.6 (three of nine)"
      },
      {
       "a": "xa_rso",
       "b": "xa_rsor",
       "label": "whole-scene views plus object windows minus its random-place control (placement, diluted)",
       "expected_sign": "positive",
       "note": "every repetition at every budget (1 %: +2.7 / +3.6 / +3.1; 3 %: +3.7 / +3.9 / +5.1; 10 %: +1.1 / +0.7 / +2.5; means +3.1 / +4.2 / +1.4)"
      },
      {
       "a": "xa_rso",
       "b": "a0",
       "label": "whole-scene views plus object windows minus no self-supervised training",
       "expected_sign": "none",
       "note": "-0.5 / +2.3 / +1.7 (seven of nine); still below the start at 1 % on two of three repetitions"
      },
      {
       "a": "xa_ro",
       "b": "xa_dino",
       "label": "object windows (scene views dropped) minus plain DINO, for contrast",
       "expected_sign": "positive",
       "note": "every repetition at every budget (+9.4 / +7.1 / +1.4)"
      }
     ],
     "animate": "grow",
     "note": "The mixed bar stops at about a third of the object-only bar's height above the plain-DINO line. Repetition values of the mixed version at 1 %: 19.7 / 21.0 / 20.1."
    },
    {
     "type": "figure",
     "src": "/file/SARDet_to_ATR/outputs/compare/response_maps_split1_web.jpg",
     "alt": "Heat maps on six ATRNet-STAR chips for plain DINO on the scenes, LeJEPA, SparK, whole-scene views plus object windows and its control, and object-window training.",
     "caption": "With the whole-scene views kept (fourth map column), the hottest response stays scattered like plain DINO's (first map column); only the object-only version (last column) brings it onto the vehicle. Three of the six test chips are shown; open the file for all six.",
     "key": "Labels printed on the image: 'XA DINO on SARDet' = plain DINO on SARDet-100K; 'RegionDINO scene+object' = whole-scene views plus object windows; 'RegionDINO scene+object, random windows' = its random-place control; 'RegionDINO object-only' = object-window training.",
     "width_hint": "full",
     "crop": {
      "x": 0.2,
      "y": 0.0,
      "w": 0.4,
      "h": 0.5
     },
     "click_to_open": true,
     "bytes": 600235,
     "datasets": "SSL on: ATRNet-STAR chips and SARDet-100K scenes · maps drawn on: ATRNet-STAR test chips, before any fine-tuning"
    },
    {
     "type": "chart",
     "kind": "diagnostic",
     "test": "diagnostic",
     "title": "A diagnostic, not a score: share of pictures whose strongest response lies inside an annotated box (%)",
     "metric_label": "peak inside the box, % of pictures",
     "source": "tracker/data/maps.json",
     "rows": [],
     "reference": null,
     "panels": [
      {
       "title": "Vehicle chips (2,000 test chips)",
       "metric_label": "%",
       "reference": {
        "label": "ImageNet start",
        "value": 47.4
       },
       "x_labels": [
        "repetition 1",
        "repetition 2",
        "repetition 3"
       ],
       "rows": [
        {
         "label": "whole-scene views plus object windows",
         "method_id": "diag-xa_rso",
         "colour_role": "method",
         "values": [
          11.6,
          21.0,
          14.1
         ]
        },
        {
         "label": "its random-place control",
         "method_id": "diag-xa_rsor",
         "colour_role": "control",
         "values": [
          11.0,
          12.7,
          10.2
         ]
        },
        {
         "label": "plain DINO on the scenes",
         "method_id": "diag-xa_dino-12",
         "colour_role": "plain",
         "values": [
          17.8,
          17.2,
          19.4
         ]
        },
        {
         "label": "object-window training (scene views dropped)",
         "method_id": "diag-xa_ro-12",
         "colour_role": "method",
         "values": [
          62.1,
          56.2,
          59.2
         ]
        }
       ]
      },
      {
       "title": "Whole scenes (1,500 test scenes)",
       "metric_label": "%",
       "reference": {
        "label": "ImageNet start",
        "value": 36.4
       },
       "x_labels": [
        "repetition 1",
        "repetition 2",
        "repetition 3"
       ],
       "rows": [
        {
         "label": "whole-scene views plus object windows",
         "method_id": "diag-s-xa_rso",
         "colour_role": "method",
         "values": [
          17.3,
          17.5,
          21.3
         ]
        },
        {
         "label": "plain DINO on the scenes",
         "method_id": "diag-s-xa_dino-12",
         "colour_role": "plain",
         "values": [
          7.6,
          11.1,
          10.6
         ]
        },
        {
         "label": "object-window training (scene views dropped)",
         "method_id": "diag-s-xa_ro-12",
         "colour_role": "method",
         "values": [
          28.7,
          33.3,
          31.3
         ]
        }
       ]
      }
     ],
     "note": "As long as the scene views are present, the network keeps learning the scene."
    },
    {
     "type": "text",
     "beat": "means",
     "html": "<p>Dropping the scene views is what makes the object windows count. Object-window training, scene views removed, is the method; the mixed version stays in the tables as the experiment that shows why. The method works when the unlabeled pictures are scenes. What happens when they are already chips?</p>"
    },
    {
     "type": "finding",
     "finding_id": "keeping-scene-views-loses-the-gain"
    },
    {
     "type": "recap",
     "text": "keep the whole-scene views and you keep only about a third of the gain at 1 % labels (half at 3 %) and all of the background habit; the scene views have to go"
    }
   ]
  },
  {
   "id": "ch15-size",
   "number": 13,
   "title": "Is it just the size of the window?",
   "eyebrow": "Pulling two levers apart, 2026-11-22",
   "question": "Is the object-window gain just about window size?",
   "closing_question": "Window size is one lever, placement another. Now the boundaries: what happens when the unlabeled pictures are already chips?",
   "colour": "yellow",
   "finding_id": "window-size-sweep",
   "date": "2026-11-22",
   "blocks": [
    {
     "type": "text",
     "html": "<p>Two things change at once in object-window training: the windows are small, and they sit on bright blobs. Detection said size is what matters there; the ATRNet-STAR chips said placement carries two thirds. To pull the levers apart we ran the object-window recipe with square windows of one fixed size, dropped at random, and nothing else changed: 32, 64, 128, 256 and 512 pixels, the last being the whole frame. For scale, a storage tank in these scenes is about 21 pixels across, a ship 37, an aircraft 79.</p>"
    },
    {
     "type": "text",
     "beat": "expected",
     "html": "<p>A best size somewhere around the size of a ship or an aircraft, and a curve that might or might not climb all the way to the blob-placed version.</p>"
    },
    {
     "type": "text",
     "beat": "saw",
     "html": "<p>On the ATRNet-STAR chip test, measured as gain over plain DINO at 1 % labels, the curve rises by 0.6, 2.2, 3.7, 4.9 and then 4.3 accuracy points for the whole frame. Tiny windows do almost nothing; windows of 128 to 256 pixels, an aircraft or a ship with its surroundings, help most; even whole-frame windows beat plain DINO by about four points, presumably because this recipe uses eighteen small views and no large one (size and magnification are bundled in this sweep, so this is a reading, not a measurement). But the blob-placed windows sit at 9.4, five points above the best fixed size, on every repetition. On the SARDet-100K detection test, one repetition only, the curve is 0.5, 1.7, 1.9, 2.1, 1.6, and the blob-placed version is simply on the curve, next to its random control (three-repetition means +1.6 and +1.8; on this repetition +1.7 and +1.7).</p>"
    },
    {
     "type": "chart",
     "kind": "curve",
     "test": "atrnet_acc",
     "title": "ATRNet-STAR chip test: gain in accuracy points over plain DINO on SARDet-100K's scenes",
     "metric_label": "gain over plain DINO, accuracy points",
     "x": {
      "label": "window size, pixels (in a 512-pixel frame)",
      "values": [
       32,
       64,
       128,
       256,
       512
      ],
      "ticks": [
       {
        "value": 17,
        "label": "bridge"
       },
       {
        "value": 21,
        "label": "storage tank"
       },
       {
        "value": 37,
        "label": "ship"
       },
       {
        "value": 79,
        "label": "aircraft"
       },
       {
        "value": 80,
        "label": "harbour"
       }
      ]
     },
     "rows": [
      {
       "label": "32-pixel windows",
       "method_id": "xa_vs32",
       "colour_role": "method",
       "values": [
        18.3,
        42.6,
        72.3
       ]
      },
      {
       "label": "64-pixel windows",
       "method_id": "xa_vs64",
       "colour_role": "method",
       "values": [
        20.0,
        44.3,
        72.5
       ]
      },
      {
       "label": "128-pixel windows",
       "method_id": "xa_vs128",
       "colour_role": "method",
       "values": [
        21.4,
        46.8,
        73.2
       ]
      },
      {
       "label": "256-pixel windows",
       "method_id": "xa_vs256",
       "colour_role": "method",
       "values": [
        22.6,
        46.6,
        73.6
       ]
      },
      {
       "label": "512-pixel windows (the whole frame)",
       "method_id": "xa_vs512",
       "colour_role": "method",
       "values": [
        22.0,
        45.6,
        73.2
       ]
      }
     ],
     "reference": {
      "label": "plain DINO on the scenes",
      "method_id": "xa_dino"
     },
     "marks": [
      {
       "label": "object windows on the brightness rule's blobs",
       "method_id": "xa_ro",
       "symbol": "star",
       "colour_role": "method"
      },
      {
       "label": "random-place control",
       "method_id": "xa_ror",
       "symbol": "square",
       "colour_role": "control"
      }
     ],
     "animate": "grow",
     "note": "The small triangles under the axis mark the typical size of each object type in these scenes (a storage tank about 21 pixels across, a ship 37, an aircraft 79), so you can see which window sizes match which objects. Three lines, one per label budget, with the spread over three repetitions shaded. Gains over plain DINO: 1 %: +0.6 / +2.2 / +3.7 / +4.9 / +4.3; 3 %: +0.7 / +2.5 / +4.9 / +4.7 / +3.7; 10 %: 0.0 / +0.2 / +0.9 / +1.3 / +0.9. The star (object windows, +9.4 / +7.1 / +1.4) sits about five points above the best fixed size at 1 % on every repetition; the square (random-place control, +3.2 / +3.6 / +0.5) sits on the lower part of the curve. Absolute values in the tooltips: 18.3 / 20.0 / 21.4 / 22.6 / 22.0 at 1 %; reference 17.8."
    },
    {
     "type": "chart",
     "kind": "curve",
     "test": "sardet_map",
     "title": "SARDet-100K detection test: gain in mAP points over the ImageNet start (one repetition for the fixed sizes)",
     "metric_label": "gain over no self-supervised training, mAP points",
     "splits": [
      1
     ],
     "x": {
      "label": "window size, pixels (in a 512-pixel frame)",
      "values": [
       32,
       64,
       128,
       256,
       512
      ],
      "ticks": [
       {
        "value": 17,
        "label": "bridge"
       },
       {
        "value": 21,
        "label": "storage tank"
       },
       {
        "value": 37,
        "label": "ship"
       },
       {
        "value": 79,
        "label": "aircraft"
       },
       {
        "value": 80,
        "label": "harbour"
       }
      ]
     },
     "rows": [
      {
       "label": "32-pixel windows",
       "method_id": "d_vs32",
       "colour_role": "method",
       "values": [
        15.9,
        21.4,
        28.4
       ]
      },
      {
       "label": "64-pixel windows",
       "method_id": "d_vs64",
       "colour_role": "method",
       "values": [
        17.0,
        21.6,
        28.3
       ]
      },
      {
       "label": "128-pixel windows",
       "method_id": "d_vs128",
       "colour_role": "method",
       "values": [
        17.3,
        22.2,
        29.4
       ]
      },
      {
       "label": "256-pixel windows",
       "method_id": "d_vs256",
       "colour_role": "method",
       "values": [
        17.5,
        22.2,
        29.7
       ]
      },
      {
       "label": "512-pixel windows (the whole frame)",
       "method_id": "d_vs512",
       "colour_role": "method",
       "values": [
        17.0,
        22.1,
        28.7
       ]
      }
     ],
     "reference": {
      "label": "no self-supervised training (repetition 1: 15.3 / 20.7 / 28.4)",
      "method_id": "d_base"
     },
     "marks": [
      {
       "label": "object windows on the brightness rule's blobs",
       "method_id": "d_ro",
       "symbol": "star",
       "colour_role": "method"
      },
      {
       "label": "random-place control",
       "method_id": "d_ror",
       "symbol": "square",
       "colour_role": "control"
      }
     ],
     "animate": "grow",
     "note": "The small triangles under the axis mark the typical size of each object type in these scenes (a storage tank about 21 pixels across, a ship 37, an aircraft 79), so you can see which window sizes match which objects. One repetition, no repeat; a different ruler from the chart above. Gains over the start on this repetition: 1 %: +0.5 / +1.7 / +1.9 / +2.1 / +1.6 (the 32-pixel value is +0.55 in the stored two-decimal numbers, so the chart rounds it to +0.6; the detection summary, which keeps more decimals, prints +0.5); 3 %: +0.7 / +0.9 / +1.4 / +1.4 / +1.3; 10 %: +0.1 / -0.1 / +1.1 / +1.3 / +0.3. The star and the square are drawn from the same repetition (+1.7 and +1.7 at 1 %); their three-repetition means are +1.6 / +1.4 / +1.2 and +1.8 / +1.6 / +1.0. Here the star is simply on the curve."
    },
    {
     "type": "figure",
     "src": "/file/ViewScale/outputs/analysis/curve.png",
     "alt": "A two-panel line chart of gain against window size: the left panel for the ATRNet-STAR chip test with a star far above the curve, the right panel for the SARDet-100K detection test with the star on the curve.",
     "caption": "The original chart from the analysis, offered for the record; the page redraws it above from the same numbers. Does the window size alone explain the gain? Random square windows of one fixed size each, 32 to 512 pixels in the 512-pixel frame. Windows of 128 to 256 pixels (the size of a ship or an aircraft) help most; whole-scene windows help less; tiny windows do nothing. But object-sized windows placed on bright structure (star) beat every fixed size by a wide margin on the ATRNet-STAR chip test. The two panels are two different tests with different units and must not be read as one axis.",
     "key": "Labels printed on the image use the study's internal names; the x axis is the window size in pixels.",
     "width_hint": "medium",
     "collapsed": true,
     "collapse_title": "The original analysis chart (click to open)",
     "click_to_open": true,
     "bytes": 160629,
     "datasets": "SSL on: SARDet-100K scenes · fine-tuned and tested on: ATRNet-STAR chips"
    },
    {
     "type": "text",
     "beat": "means",
     "html": "<p>Size and placement are two separate levers. Size is worth having everywhere the training pictures are scenes; placement is worth about five more points when the test is object chips from another dataset, and nothing for same-archive detection. Two caveats. First, every window is shrunk to the same view size before the network sees it, so a 512-pixel window shows a ship at a quarter of the detail a 128-pixel window does: size and magnification change together in this sweep. Second, the random-place control's windows are mostly small (most blobs are about 10 pixels across), so one might expect it to behave like the 32-pixel setting; it does not (+3.2 against +0.6), which means the control's few larger windows carry part of its gain. Placement matters for the chips, then. Our finder is a crude brightness rule. Would a smarter finder place the windows better?</p>"
    },
    {
     "type": "finding",
     "finding_id": "window-size-sweep"
    },
    {
     "type": "recap",
     "text": "window size is one lever (best at 128 to 256 pixels, about +5 on the ATRNet-STAR chips); placement on bright blobs is a second lever worth about 5 points more there and nothing for detection"
    }
   ]
  },
  {
   "id": "ch13-chip-pool",
   "number": 14,
   "title": "The boundary: when the pictures are already chips",
   "eyebrow": "A boundary, 2026-11-19",
   "question": "Do object windows help when the unlabeled pictures are already chips?",
   "closing_question": "The archive was built for finding and boxing objects in its own scenes. Would the same networks help there?",
   "colour": "green",
   "finding_id": "object-windows-do-not-help-on-chip-pool",
   "date": "2026-11-19",
   "blocks": [
    {
     "type": "text",
     "html": "<p>Here is a test the method could have failed. Chapter 7's result (35.1 % at 1 % labels when practicing on the chips themselves) is still far above the best scene-trained result (27.2 %). If object windows are good, they should also beat plain DINO when both practice on the ATRNet-STAR chips. So we ran the same training program (the object-window engine of chapter 11) on the 65,387 chips: plain DINO, object windows only, and whole-chip views plus object windows, each with its random-place control.</p>"
    },
    {
     "type": "text",
     "beat": "expected",
     "html": "<p>Not much. On a 128-pixel chip the vehicle is already the subject; there is little background to escape from.</p>"
    },
    {
     "type": "text",
     "beat": "saw",
     "html": "<p>First a sanity check: the object-window engine running plain DINO on the chips reproduces chapter 7 within a point (34.0 / 56.2 / 77.3 against 35.1 / 55.9 / 77.6), so the engine itself is sound. Then: object windows alone score 32.0 / 54.5 / 75.7, below plain DINO on every repetition at every budget, by about two points. Whole-chip views plus object windows is level, 33.8 / 55.8 / 77.1. The maps say why: plain DINO on chips already peaks inside the vehicle box on 81 to 84 % of chips; cutting windows inside the chip lowers that to 43 to 55 %. On a 128-pixel chip the brightness blobs are fragments of the vehicle plus clutter (the rule paints part of the vehicle on 99 % of chips but covers the generous annotation box only 36 % of the time), so the windows remove context the chip already had.</p>"
    },
    {
     "type": "figure",
     "src": "/file/RegionSSL/outputs/chip_lab/chips_128.png",
     "alt": "Eight ATRNet-STAR chips, each shown twice: with the white vehicle box, and with the brightness rule's blobs tinted; the blobs often sit on roads and ground clutter rather than on the vehicle.",
     "caption": "The same brightness rule applied to the ATRNet-STAR chips themselves: the chip with the vehicle box in white, and the rule's blobs. On a chip the vehicle is not the only bright thing; the blobs land on roads, tree lines and ground clutter and hit the vehicle box only about one time in three. Windows cut from these are not more vehicle-centered than random ones.",
     "width_hint": "medium",
     "crop": {
      "x": 0.0,
      "y": 0.012,
      "w": 1.0,
      "h": 0.988
     },
     "max_height_px": 640,
     "click_to_open": true,
     "bytes": 1504727,
     "datasets": "Pictures from: ATRNet-STAR chips (the brightness rule applied to chips)"
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "atrnet_acc",
     "title": "ATRNet-STAR chip test: accuracy on the official test set (40 types, %), unlabeled pile = the ATRNet-STAR chips",
     "metric_label": "accuracy on the official test set, %",
     "rows": [
      {
       "label": "plain DINO run by the object-window engine",
       "method_id": "xi_dino",
       "colour_role": "plain",
       "values": [
        34.0,
        56.2,
        77.3
       ]
      },
      {
       "label": "plain DINO of chapter 7 (the reproduction check)",
       "method_id": "a1",
       "colour_role": "plain",
       "faded": true,
       "values": [
        35.1,
        55.9,
        77.6
       ]
      },
      {
       "label": "whole-chip views plus object windows",
       "method_id": "xi_rso",
       "colour_role": "method",
       "values": [
        33.8,
        55.8,
        77.1
       ]
      },
      {
       "label": "its random-place control",
       "method_id": "xi_rsor",
       "colour_role": "control",
       "values": [
        33.9,
        54.8,
        77.1
       ]
      },
      {
       "label": "object-window training",
       "method_id": "xi_ro",
       "colour_role": "method",
       "values": [
        32.0,
        54.5,
        75.7
       ]
      },
      {
       "label": "its random-place control",
       "method_id": "xi_ror",
       "colour_role": "control",
       "values": [
        30.1,
        53.0,
        76.1
       ]
      },
      {
       "label": "no self-supervised training",
       "method_id": "a0",
       "colour_role": "start",
       "faded": true,
       "values": [
        20.7,
        43.4,
        71.7
       ]
      }
     ],
     "reference": {
      "label": "plain DINO run by the object-window engine",
      "method_id": "xi_dino"
     },
     "second_reference": {
      "label": "no self-supervised training",
      "method_id": "a0",
      "style": "faint"
     },
     "pairs": [
      {
       "a": "xi_dino",
       "b": "a1",
       "label": "the engine's plain DINO minus chapter 7's plain DINO",
       "expected_sign": "none",
       "note": "reproduces within a point (-1.1 / +0.3 / -0.3)"
      },
      {
       "a": "xi_ro",
       "b": "xi_dino",
       "label": "object windows minus plain DINO, both on the chips",
       "expected_sign": "negative",
       "note": "below on every repetition at every budget (1 %: -3.6 / -0.7 / -1.8; 3 %: -2.1 / -1.4 / -1.9; 10 %: -1.6 / -1.6 / -1.6)"
      },
      {
       "a": "xi_ro",
       "b": "xi_ror",
       "label": "object windows minus their random-place control, both on the chips",
       "expected_sign": "positive",
       "note": "placement still shows against random windows at 1 and 3 % (1 %: +0.2 / +3.7 / +1.7; 3 %: +0.7 / +1.3 / +2.5; 10 %: -0.4 / -0.4 / -0.3; means +1.9 / +1.5 / -0.4), although both sit below plain DINO"
      },
      {
       "a": "xi_rso",
       "b": "xi_dino",
       "label": "whole-chip views plus object windows minus plain DINO",
       "expected_sign": "none",
       "note": "level: 1 %: -0.5 / -0.4 / +0.2; 3 %: -1.0 / -0.2 / -0.2; 10 %: +0.3 / 0.0 / -1.0"
      },
      {
       "a": "xi_rso",
       "b": "xi_rsor",
       "label": "whole-chip views plus object windows minus its random-place control",
       "expected_sign": "none",
       "note": "a tie (1 %: +0.2 / -0.9 / +0.3; 3 %: -0.2 / +0.1 / +2.9; 10 %: +0.7 / +0.3 / -1.0; means -0.1 / +1.0 / 0.0)"
      },
      {
       "a": "xi_ror",
       "b": "xi_dino",
       "label": "the object-window control minus plain DINO",
       "expected_sign": "negative",
       "note": "-3.9 / -3.3 / -1.2"
      }
     ],
     "animate": "dots",
     "note": "The faint dotted line far below is the ImageNet start: every method here still helps a lot. The dashed line is plain DINO run by the object-window engine, the method every bar in this chart is compared with. Repetition values of object-window training at 1 %: 30.5 / 32.9 / 32.6."
    },
    {
     "type": "chart",
     "kind": "diagnostic",
     "test": "diagnostic",
     "title": "A diagnostic, not a score: share of test chips whose strongest response lies inside the vehicle box (%)",
     "metric_label": "peak inside the vehicle box, % of 2,000 test chips",
     "source": "tracker/data/maps.json",
     "rows": [],
     "reference": null,
     "panels": [
      {
       "title": "Networks practiced on the ATRNet-STAR chips, three repetitions",
       "metric_label": "%",
       "reference": {
        "label": "ImageNet start",
        "value": 47.4
       },
       "x_labels": [
        "repetition 1",
        "repetition 2",
        "repetition 3"
       ],
       "rows": [
        {
         "label": "plain DINO on the chips (the engine's version)",
         "method_id": "diag-xi_dino",
         "colour_role": "plain",
         "values": [
          83.7,
          83.2,
          81.0
         ]
        },
        {
         "label": "object-window training on the chips",
         "method_id": "diag-xi_ro",
         "colour_role": "method",
         "values": [
          42.9,
          42.6,
          54.5
         ]
        }
       ]
      }
     ],
     "note": "Cutting windows inside a chip lowers the share of chips where the network looks at the vehicle."
    },
    {
     "type": "text",
     "beat": "means",
     "html": "<p>There was nothing to fix. The method is for scene archives, not chip collections, and the puzzle is a scene-versus-chip puzzle from start to finish. Nobody had published this case, and it is the result that makes the whole story consistent. The archive we used was built for a different job: finding and boxing objects in its own scenes. Would the same networks help there?</p>"
    },
    {
     "type": "finding",
     "finding_id": "object-windows-do-not-help-on-chip-pool"
    },
    {
     "type": "recap",
     "text": "on a pile that is already chips, object windows do nothing (two points below plain DINO): the fix is for scene archives, which is exactly where the puzzle happened"
    }
   ]
  },
  {
   "id": "ch14-detection",
   "number": 15,
   "title": "Back on the archive's own job: finding objects",
   "eyebrow": "Detection, 2026-11-20",
   "question": "Do the scene-trained networks help the archive's own SARDet-100K detection test?",
   "closing_question": "Maybe the vehicle dataset is simply too different from the archive. Test on chips cut from the archive's own boxes.",
   "colour": "yellow",
   "finding_id": "detection-small-windows-help-placement-does-not",
   "date": "2026-11-20",
   "blocks": [
    {
     "type": "text",
     "html": "<p>Detection is a harder job than naming a chip: the network must find every ship, aircraft, car, storage tank, bridge and harbour in a scene and draw a box around each. We bolted the standard box-drawing add-on of chapter 2 onto each of our networks, taught it with 1, 3 or 10 % of the archive's labeled scenes, and scored it on the official test set with the usual detection measure, shown here in points. Note the ruler change: this chart is on the detection scale and cannot be compared with the chip charts. From the ImageNet start the detector scores 15.7 / 21.3 / 28.5. On this test a single point is a large gain; no plain method had managed more than about one.</p>"
    },
    {
     "type": "text",
     "beat": "expected",
     "html": "<p>We expected object-window training to help here too, and placement to matter as it did for the chips.</p>"
    },
    {
     "type": "text",
     "beat": "saw",
     "html": "<p>Half right. Object-window training is the first method to gain more than a point at every budget: 17.3 / 22.7 / 29.8, up 1.6 / 1.4 / 1.2 on every repetition. Every plain method stays within about a point of the start (SparK the only one above the start at every budget, +0.7; LeJEPA reaches +1.1 at 1 % but falls below the start at 10 %). But watch the control. The random-place control, the same window sizes at random spots, gains 1.8 / 1.6 / 1.0. The same amount.</p>"
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "sardet_map",
     "title": "Detection test on SARDet-100K's own scenes: mAP in points (6 classes, official test set)",
     "metric_label": "mAP on the official test set, points",
     "rows": [
      {
       "label": "no self-supervised training",
       "method_id": "d_base",
       "colour_role": "start",
       "values": [
        15.7,
        21.3,
        28.5
       ]
      },
      {
       "label": "object-window training",
       "method_id": "d_ro",
       "colour_role": "method",
       "values": [
        17.3,
        22.7,
        29.8
       ]
      },
      {
       "label": "its random-place control",
       "method_id": "d_ror",
       "colour_role": "control",
       "values": [
        17.5,
        22.9,
        29.6
       ]
      },
      {
       "label": "whole-scene views plus object windows",
       "method_id": "d_rso",
       "colour_role": "method",
       "values": [
        16.9,
        22.3,
        28.9
       ]
      },
      {
       "label": "its control",
       "method_id": "d_rsor",
       "colour_role": "control",
       "values": [
        16.3,
        22.2,
        29.2
       ]
      },
      {
       "label": "plain DINO",
       "method_id": "d_dino",
       "colour_role": "plain",
       "values": [
        16.0,
        21.6,
        28.3
       ]
      },
      {
       "label": "LeJEPA",
       "method_id": "d_lejepa",
       "colour_role": "plain",
       "values": [
        16.8,
        21.5,
        27.6
       ]
      },
      {
       "label": "SparK",
       "method_id": "d_spark",
       "colour_role": "plain",
       "values": [
        16.4,
        21.9,
        29.2
       ]
      },
      {
       "label": "the metadata-grouped variant",
       "method_id": "d_cond",
       "colour_role": "plain",
       "values": [
        15.9,
        21.6,
        28.3
       ]
      }
     ],
     "reference": {
      "label": "no self-supervised training",
      "method_id": "d_base"
     },
     "pairs": [
      {
       "a": "d_ro",
       "b": "d_base",
       "label": "object-window training minus no self-supervised training",
       "expected_sign": "positive",
       "note": "every repetition at every budget (1 %: +1.7 / +1.5 / +1.7; 3 %: +2.0 / +0.9 / +1.4; 10 %: +1.2 / +1.4 / +1.1)"
      },
      {
       "a": "d_ror",
       "b": "d_base",
       "label": "its random-place control minus no self-supervised training",
       "expected_sign": "positive",
       "note": "every repetition at every budget (1 %: +1.7 / +1.9 / +1.7; 3 %: +1.6 / +1.4 / +1.8; 10 %: +1.0 / +1.0 / +1.1)"
      },
      {
       "a": "d_ror",
       "b": "d_ro",
       "label": "the control minus object-window training",
       "expected_sign": "none",
       "note": "+0.2 / +0.2 / -0.2: the same amount"
      },
      {
       "a": "d_rso",
       "b": "d_base",
       "label": "whole-scene views plus object windows minus no self-supervised training",
       "expected_sign": "positive",
       "note": "+1.2 / +1.0 / +0.3; eight of nine, with one exact tie at 10 % on repetition 1 (0.0 / +0.4 / +0.6)"
      },
      {
       "a": "d_dino",
       "b": "d_base",
       "label": "plain DINO minus no self-supervised training",
       "expected_sign": "none",
       "note": "+0.3 / +0.3 / -0.2; seven of nine (one of them +0.04, effectively zero)"
      },
      {
       "a": "d_lejepa",
       "b": "d_base",
       "label": "LeJEPA minus no self-supervised training",
       "expected_sign": "none",
       "note": "+1.1 / +0.2 / -1.0; six of nine"
      },
      {
       "a": "d_spark",
       "b": "d_base",
       "label": "SparK minus no self-supervised training",
       "expected_sign": "positive",
       "note": "every repetition at every budget (+0.7 / +0.6 / +0.7)"
      }
     ],
     "animate": "grow",
     "note": "The method bar and its control bar rise together and stop at the same height. Repetition values at 1 %: start 15.3 / 15.5 / 16.1; object windows 17.1 / 17.0 / 17.9; control 17.0 / 17.5 / 17.9."
    },
    {
     "type": "figure",
     "src": "/file/SARDet/compare/outputs/20261120-103659/detection_samples_1pct_split1_web.jpg",
     "alt": "Nine radar scenes in rows; columns show the annotated boxes in green and the boxes predicted by detectors trained with 1 % of the labels from four different starts, in red, then two heat-map columns.",
     "caption": "What the detectors actually output after training with only 1 % of the labels. Green boxes are the truth, red boxes the predictions, for four starts: no self-supervised training, plain DINO, object-window training and its random-place control. All four find the obvious ships and aircraft; they differ on faint targets and false alarms, which is where the one-to-two-point gains live. The two right-hand columns show the networks' hot spots, tighter on objects after object-window training.",
     "key": "Column titles printed on the image: 'no SSL' = the ImageNet start; 'DINO' = plain DINO; 'RegionDINO object-only' = object-window training; 'random windows' = its random-place control; 'backbone response' = where the picture-reading part responds most strongly.",
     "width_hint": "full",
     "click_to_open": true,
     "bytes": 1221265,
     "datasets": "SSL on: SARDet-100K scenes · fine-tuned on: SARDet-100K detection labels, 1 % · shown on: SARDet-100K test scenes"
    },
    {
     "type": "text",
     "beat": "means",
     "html": "<p>On the archive's own SARDet-100K detection test the win is 'practice on small object-sized windows instead of whole scenes', and where the windows sit does not matter. That is not a contradiction of chapter 11; it is a separation. Two effects have come apart: window size helps whenever the training pictures are scenes; placement matters when the test is object chips from another dataset. Which raises the obvious question. Is it just the size of the window?</p>"
    },
    {
     "type": "finding",
     "finding_id": "detection-small-windows-help-placement-does-not"
    },
    {
     "type": "recap",
     "text": "on the archive's own SARDet-100K detection test small windows help by about 1.5 points and random windows of the same sizes help as much (within 0.2 points); placement is a chip-transfer effect"
    }
   ]
  },
  {
   "id": "ch17-easy-chips",
   "number": 16,
   "title": "A test that could not tell",
   "eyebrow": "A dead end, 2026-11-20",
   "question": "Is the vehicle result just because the vehicle dataset is different from the archive?",
   "closing_question": "The archive's own chips cannot tell methods apart. We needed a harder test. Where?",
   "colour": "grey",
   "finding_id": "sardet-own-chips-too-easy",
   "date": "2026-11-20",
   "blocks": [
    {
     "type": "text",
     "html": "<p>We cut a chip around every annotated box in the archive, 245,653 of them, in six coarse classes: ship, aircraft, car, storage tank, bridge, harbour. Same sensors, same scenes, no change of dataset. If object-window training wins here too, the vehicle result is not about the datasets being different. This test landed on the same day as the detection result; we tell it here because of where it led.</p>"
    },
    {
     "type": "figure",
     "src": "story/img/chip_vs_scene.jpg",
     "alt": "A 512-pixel airport scene with yellow boxes around six annotated aircraft.",
     "caption": "The chips for this test were cut around boxes like these, from the archive's own scenes: a square of 1.5 times the longer box side (at least 64 pixels), resized to 128 pixels. No figure of the chips themselves exists in the repository; this is the source they came from.",
     "width_hint": "medium",
     "crop": {
      "x": 0.225,
      "y": 0.045,
      "w": 0.757,
      "h": 0.891
     },
     "bytes": 170648,
     "datasets": "Pictures from: ATRNet-STAR (the chip) and SARDet-100K (the scene)"
    },
    {
     "type": "text",
     "beat": "expected",
     "html": "<p>A smaller but visible version of the chip-transfer pattern.</p>"
    },
    {
     "type": "text",
     "beat": "saw",
     "html": "<p>Nothing could be seen. The ImageNet start, tuned on 1 % of the chip labels, already scores 81.0 % mean per-class accuracy (91.7 % overall). Plain DINO scores 82.2; object-window training 82.4; its random-place control 80.5. And the three repetitions disagree with each other by up to seven points at 1 %, more than any difference between methods; almost every difference flips sign from one repetition to the next, and none exceeds the repetition spread. Every later network, the SARMAE finder, the DINOSAR content-map finder, the networks trained on FAIR-CSAR, lands in the same band.</p>"
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "sardet_chip_mpc",
     "title": "SARDet-100K chip test: mean per-class accuracy on 24,000 clean test chips cut from SARDet-100K's own boxes (6 classes, %)",
     "metric_label": "mean per-class accuracy on the clean test chips, %",
     "group_by_pool": true,
     "rows": [
      {
       "label": "no self-supervised training",
       "method_id": "c_base",
       "colour_role": "start",
       "pool": "no pile",
       "values": [
        81.0,
        91.4,
        96.5
       ]
      },
      {
       "label": "plain DINO",
       "method_id": "c_dino",
       "colour_role": "plain",
       "pool": "SARDet-100K",
       "values": [
        82.2,
        92.1,
        97.0
       ]
      },
      {
       "label": "LeJEPA",
       "method_id": "c_lejepa",
       "colour_role": "plain",
       "pool": "SARDet-100K",
       "values": [
        81.3,
        90.9,
        96.5
       ]
      },
      {
       "label": "SparK",
       "method_id": "c_spark",
       "colour_role": "plain",
       "pool": "SARDet-100K",
       "values": [
        82.3,
        90.6,
        96.7
       ]
      },
      {
       "label": "whole-scene views plus object windows",
       "method_id": "c_rso",
       "colour_role": "method",
       "pool": "SARDet-100K",
       "values": [
        82.4,
        91.5,
        97.1
       ]
      },
      {
       "label": "its control",
       "method_id": "c_rsor",
       "colour_role": "control",
       "pool": "SARDet-100K",
       "values": [
        83.6,
        91.3,
        97.2
       ]
      },
      {
       "label": "object-window training",
       "method_id": "c_ro",
       "colour_role": "method",
       "pool": "SARDet-100K",
       "values": [
        82.4,
        91.9,
        96.8
       ]
      },
      {
       "label": "its control",
       "method_id": "c_ror",
       "colour_role": "control",
       "pool": "SARDet-100K",
       "values": [
        80.5,
        92.1,
        97.3
       ]
      },
      {
       "label": "SARMAE finder (chapter 20)",
       "method_id": "c_rot",
       "colour_role": "later",
       "pool": "SARDet-100K",
       "faded": true,
       "values": [
        82.0,
        91.4,
        97.2
       ]
      },
      {
       "label": "DINOSAR content-map finder (chapter 21)",
       "method_id": "c_rog",
       "colour_role": "later",
       "pool": "SARDet-100K",
       "faded": true,
       "values": [
        81.8,
        91.9,
        97.1
       ]
      },
      {
       "label": "plain DINO (chapter 19)",
       "method_id": "c_f_dino",
       "colour_role": "later",
       "pool": "FAIR-CSAR tiles",
       "faded": true,
       "values": [
        81.1,
        92.8,
        97.2
       ]
      },
      {
       "label": "object-window training (chapter 19)",
       "method_id": "c_f_ro",
       "colour_role": "later",
       "pool": "FAIR-CSAR tiles",
       "faded": true,
       "values": [
        82.5,
        90.6,
        96.7
       ]
      },
      {
       "label": "its control (chapter 19)",
       "method_id": "c_f_ror",
       "colour_role": "later",
       "pool": "FAIR-CSAR tiles",
       "faded": true,
       "values": [
        81.9,
        91.6,
        96.7
       ]
      },
      {
       "label": "SARMAE finder (chapter 19)",
       "method_id": "c_f_rot",
       "colour_role": "later",
       "pool": "FAIR-CSAR tiles",
       "faded": true,
       "values": [
        81.0,
        91.0,
        97.0
       ]
      },
      {
       "label": "the big model's control (chapter 19)",
       "method_id": "c_f_rotr",
       "colour_role": "later",
       "pool": "FAIR-CSAR tiles",
       "faded": true,
       "values": [
        81.5,
        91.7,
        96.8
       ]
      }
     ],
     "reference": {
      "label": "no self-supervised training",
      "method_id": "c_base"
     },
     "pairs": [
      {
       "a": "c_dino",
       "b": "c_base",
       "label": "plain DINO minus no self-supervised training",
       "expected_sign": "none",
       "note": "+1.3 / +0.7 / +0.5; seven of nine, all inside the spread (1 %: +3.5 / +1.1 / -0.8; 3 %: +0.3 / +1.8 / 0.0; 10 %: +0.3 / +0.3 / +0.8)"
      },
      {
       "a": "c_ro",
       "b": "c_dino",
       "label": "object-window training minus plain DINO",
       "expected_sign": "none",
       "note": "+0.2 / -0.2 / -0.2; four of nine (1 %: -1.0 / +1.0 / +0.6)"
      },
      {
       "a": "c_ror",
       "b": "c_dino",
       "label": "its control minus plain DINO",
       "expected_sign": "none",
       "note": "-1.7 / 0.0 / +0.3; four of nine"
      }
     ],
     "show_split_dots": true,
     "animate": "dots",
     "note": "The repetition dots are the message: spread at 1 % up to 7.6 points (plain DINO 86.4 / 81.5 / 78.8; the start 82.9 / 80.5 / 79.6); every later network sits in the same band. Overall accuracy of the start: 91.7 / 96.7 / 98.4."
    },
    {
     "type": "text",
     "beat": "means",
     "html": "<p>Six coarse classes, each coming from one to five source collections whose picture style gives the class away: the test is saturated: so easy that every method is already near the ceiling, and the ceiling hides any difference between them. This is a dead end, not evidence. In research language it is a null result, 'a null' for short: no difference was found in either direction. It says nothing for or against the method, and it is marked gray. What it did was send us looking for a harder test: more classes, finer differences, a network that starts out struggling. A second dataset gave us exactly that.</p>"
    },
    {
     "type": "finding",
     "finding_id": "sardet-own-chips-too-easy"
    },
    {
     "type": "recap",
     "text": "chips cut from the archive's own boxes are too easy to separate anything (81 % before any practice, 7 points of noise): a check, no claim; a harder test is needed"
    }
   ]
  },
  {
   "id": "ch18-hard-chips",
   "number": 17,
   "title": "A harder test: FAIR-CSAR chips at one meter",
   "eyebrow": "A second dataset, 2026-11-24 and 11-25",
   "question": "On a FAIR-CSAR chip test, does self-supervised training on a dataset's own scenes help the small network?",
   "closing_question": "Would the loss we saw on the ATRNet-STAR chips show up on this second test too?",
   "colour": "yellow",
   "finding_id": "own-scenes-help-on-fair-csar",
   "date": "2026-11-24 and 2026-11-25",
   "blocks": [
    {
     "type": "text",
     "html": "<p>FAIR-CSAR is one satellite at one meter per pixel: airports, ports and cities, with 22 fine classes, eleven aircraft types and seven ship types among them, told apart by a few meters of length. With no practice the compact network names only 24.9 % of chips correctly per class at 1 % labels; the rarest classes have five training chips. This is a hard test. We cut 19,036 unique 512-pixel tiles from its training scenes as the unlabeled pile, and one chip per physical object for the test.</p>"
    },
    {
     "type": "figure",
     "src": "story/img/fair_tiles.jpg",
     "alt": "Four radar tiles at one meter per pixel: an airport, a port, a bridge and a city, all full of bright structure.",
     "caption": "The second unlabeled pile again: airport, port, bridge and city tiles from FAIR-CSAR, 512 pixels at 1 m per pixel. Almost every tile is full of structure.",
     "width_hint": "medium",
     "bytes": 238408,
     "datasets": "Pictures from: FAIR-CSAR (the second scene archive, and the source of the harder chip test)"
    },
    {
     "type": "text",
     "beat": "expected",
     "html": "<p>A clear same-dataset gain, as in chapter 7, and a placement gain as in chapter 11.</p>"
    },
    {
     "type": "text",
     "beat": "saw",
     "html": "<p>First answer: yes, once the practice is long enough. A pass is one trip through every tile. Our first runs made 100 passes, a fifth of the training steps the SARDet-100K runs had taken, and showed a gain only at 10 % labels; the training error (the 'loss', the number the training keeps pushing down) was still falling fast, the sign of an unfinished run. Matched to the same number of steps, 500 passes, plain DINO on the dataset's own tiles reaches 27.3 / 32.9 / 43.6 against 24.9 / 29.2 / 39.6: two to four points up at every budget, above the start on every repetition at 3 and 10 %. Second answer: here placement adds little. Object windows reach 28.6 / 34.0 / 43.7, within about a point of plain DINO, and beat their random-place control only at 10 % (+2.2). The SARMAE finder, a big radar model used to place the windows (its own chapter is 20), ties the rule here too (28.5 / 33.8 / 43.7).</p>"
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "fair_chip_mpc",
     "title": "FAIR-CSAR chip test: mean per-class accuracy on the clean FAIR-CSAR test chips (22 classes, %), unlabeled pile = the FAIR-CSAR tiles",
     "metric_label": "mean per-class accuracy on the clean test chips, %",
     "rows": [
      {
       "label": "no self-supervised training",
       "method_id": "f_base",
       "colour_role": "start",
       "values": [
        24.9,
        29.2,
        39.6
       ]
      },
      {
       "label": "plain DINO, 100 passes",
       "method_id": "f_dino_t",
       "colour_role": "plain",
       "group": "100 passes",
       "values": [
        26.2,
        30.5,
        43.3
       ]
      },
      {
       "label": "object-window training, 100 passes",
       "method_id": "f_ro_t",
       "colour_role": "method",
       "group": "100 passes",
       "values": [
        27.9,
        33.4,
        42.4
       ]
      },
      {
       "label": "its random-place control, 100 passes",
       "method_id": "f_ror_t",
       "colour_role": "control",
       "group": "100 passes",
       "values": [
        27.5,
        33.8,
        42.2
       ]
      },
      {
       "label": "plain DINO, 500 passes",
       "method_id": "f_dino_t5",
       "colour_role": "plain",
       "group": "500 passes (steps matched to the SARDet-100K runs)",
       "values": [
        27.3,
        32.9,
        43.6
       ]
      },
      {
       "label": "object-window training, 500 passes",
       "method_id": "f_ro_t5",
       "colour_role": "method",
       "group": "500 passes (steps matched to the SARDet-100K runs)",
       "values": [
        28.6,
        34.0,
        43.7
       ]
      },
      {
       "label": "its random-place control, 500 passes",
       "method_id": "f_ror_t5",
       "colour_role": "control",
       "group": "500 passes (steps matched to the SARDet-100K runs)",
       "values": [
        28.8,
        32.9,
        41.5
       ]
      },
      {
       "label": "SARMAE finder, 500 passes",
       "method_id": "f_rot_t5",
       "colour_role": "method",
       "variant": "SARMAE finder",
       "group": "500 passes (steps matched to the SARDet-100K runs)",
       "values": [
        28.5,
        33.8,
        43.7
       ]
      },
      {
       "label": "the SARMAE finder's random-place control, 500 passes",
       "method_id": "f_rotr_t5",
       "colour_role": "control",
       "group": "500 passes (steps matched to the SARDet-100K runs)",
       "values": [
        25.0,
        31.4,
        40.8
       ]
      }
     ],
     "reference": {
      "label": "no self-supervised training",
      "method_id": "f_base"
     },
     "pairs": [
      {
       "a": "f_dino_t5",
       "b": "f_base",
       "label": "plain DINO (500 passes) minus no self-supervised training",
       "expected_sign": "positive",
       "note": "eight of nine; every repetition at 3 and 10 % (1 %: +5.7 / +1.5 / -0.1; 3 %: +3.8 / +5.6 / +1.9; 10 %: +3.6 / +4.1 / +4.4; means +2.4 / +3.8 / +4.0)"
      },
      {
       "a": "f_dino_t",
       "b": "f_base",
       "label": "plain DINO (100 passes) minus no self-supervised training",
       "expected_sign": "positive",
       "note": "+1.3 / +1.4 / +3.7; eight of nine (the one exception is -0.8 at 3 % on repetition 1; 10 %: +2.4 / +2.8 / +5.9)"
      },
      {
       "a": "f_ro_t5",
       "b": "f_dino_t5",
       "label": "object-window training minus plain DINO (500 passes)",
       "expected_sign": "none",
       "note": "+1.3 / +1.1 / +0.1; six of nine, inside noise (1 %: -0.5 / +1.5 / +3.0; 3 %: +0.8 / -0.6 / +3.2; 10 %: -2.0 / +0.9 / +1.3)"
      },
      {
       "a": "f_ro_t5",
       "b": "f_ror_t5",
       "label": "object-window training minus its random-place control (500 passes)",
       "expected_sign": "positive",
       "note": "-0.2 / +1.1 / +2.2: placement shows only at 10 %"
      },
      {
       "a": "f_ro_t",
       "b": "f_ror_t",
       "label": "object-window training minus its random-place control (100 passes)",
       "expected_sign": "none",
       "note": "+0.5 / -0.4 / +0.2: nothing"
      },
      {
       "a": "f_rot_t5",
       "b": "f_ro_t5",
       "label": "SARMAE finder minus brightness-rule windows (500 passes)",
       "expected_sign": "none",
       "note": "-0.1 / -0.2 / 0.0, a tie (1 %: -0.7 / 0.0 / +0.3; 3 %: -0.2 / -0.1 / -0.5; 10 %: +0.4 / -2.4 / +2.0)"
      },
      {
       "a": "f_rot_t5",
       "b": "f_rotr_t5",
       "label": "SARMAE finder minus its own random-place control (500 passes)",
       "expected_sign": "positive",
       "note": "+3.5 / +2.4 / +2.9; eight of nine, the ninth a hair below zero (1 %: +3.7 / +4.0 / +2.7; 3 %: +4.9 / +2.3 / -0.0, the last being -0.02; 10 %: +3.5 / +1.7 / +3.5)"
      }
     ],
     "animate": "two-stage",
     "note": "Same recipe, five times the passes, matched number of steps: the 100-pass bars stop near the start line, the 500-pass bars rise past it. Repetition values at 1 % spread up to 6 points (standard deviation 2 to 3; start 21.9 / 28.0 / 24.8; plain DINO at 500 passes 27.6 / 29.5 / 24.8) and the paired differences spread 5.8, so 1 % differences under about 3 points are noise. Overall accuracy in the tooltips: start 43.3 / 49.5 / 59.2; plain DINO at 500 passes 47.9 / 55.1 / 62.9; object windows 48.3 / 55.5 / 63.6; SARMAE finder 49.4 / 56.4 / 64.5."
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "fair_chip_mpc",
     "title": "FAIR-CSAR chip test (22 classes, mean per-class accuracy, %): the same recipe at 100 and 500 passes crosses the start",
     "metric_label": "mean per-class accuracy on the clean test chips, %",
     "rows": [
      {
       "label": "no self-supervised training",
       "method_id": "f_base",
       "colour_role": "start",
       "values": [
        24.9,
        29.2,
        39.6
       ]
      },
      {
       "label": "plain DINO on the tiles, 100 passes (29,700 steps)",
       "method_id": "f_dino_t",
       "colour_role": "plain",
       "faded": true,
       "values": [
        26.2,
        30.5,
        43.3
       ]
      },
      {
       "label": "plain DINO on the tiles, 500 passes (148,500 steps)",
       "method_id": "f_dino_t5",
       "colour_role": "plain",
       "values": [
        27.3,
        32.9,
        43.6
       ]
      }
     ],
     "reference": {
      "label": "no self-supervised training",
      "method_id": "f_base"
     },
     "animate": "grow",
     "note": "Training length matters: after 100 passes the training error was still 4.6, far above the 0.74 the finished SARDet-100K runs reach (lower is better); after 500 passes it had come down to 2.6, and the gain appears at every budget."
    },
    {
     "type": "figure",
     "src": "/file/TeacherRegions/outputs/regions_cls_fair_tiles/regions_fair_tiles_preview.png",
     "alt": "Twelve city and port tiles with red boxes from the brightness rule and yellow boxes from the SARMAE finder covering most of each tile.",
     "caption": "The brightness rule (red) and the SARMAE finder (yellow) on FAIR-CSAR tiles: boxes everywhere, as with every finder on this dense pile. (3.6 MB; opens in a new tab.)",
     "width_hint": "small",
     "click_to_open": true,
     "inline_preview": false,
     "bytes": 3592949,
     "datasets": "Pictures from: FAIR-CSAR tiles (brightness rule against the SARMAE finder)"
    },
    {
     "type": "text",
     "beat": "means",
     "html": "<p>The small network does learn something useful from a dataset's own unlabeled scenes on a hard test, provided it trains long enough; the short runs had under-sold it. When practice and test share a dataset, the practice itself is the win and the cheap brightness rule is all the placement needs. One caution for later: on this test the random controls of the finders tried so far, and of the third finder that chapter 21 adds, differ among themselves by nearly four points while the finders themselves tie, so how much 'placement' is worth here depends on which control you subtract. The same hard test could also be given to the networks we had already trained on SARDet-100K. Would the loss show up here too?</p>"
    },
    {
     "type": "finding",
     "finding_id": "own-scenes-help-on-fair-csar"
    },
    {
     "type": "recap",
     "text": "on a hard 22-class test, a dataset's own scenes help by 2 to 4 points once trained long enough (direction known; first numbers on this dataset); placement adds little when practice and test share a dataset; the SARMAE finder ties the rule here too"
    }
   ]
  },
  {
   "id": "ch19-repeats",
   "number": 18,
   "title": "The same networks, the hard test: the pattern repeats",
   "eyebrow": "Second chip test, 2026-11-23",
   "question": "Does SARDet-100K's loss, and its repair, repeat on a second chip test?",
   "closing_question": "Is it the archive, or scene training itself? We had a second archive at hand.",
   "colour": "green",
   "finding_id": "sardet-to-fair-repeats-the-pattern",
   "date": "2026-11-23",
   "blocks": [
    {
     "type": "text",
     "html": "<p>No new training. The networks trained on SARDet-100K, plain DINO, object-window training and its random-place control, were fine-tuned and tested on the FAIR-CSAR chips. If the puzzle were a quirk of the vehicle dataset, it should not repeat here.</p>"
    },
    {
     "type": "figure",
     "src": "story/img/sardet_scenes.jpg",
     "alt": "Six radar scenes from SARDet-100K.",
     "caption": "Practiced here: SARDet-100K's scenes (the networks of chapters 8 and 11, unchanged).",
     "width_hint": "thumb",
     "bytes": 231805,
     "datasets": "Pictures from: SARDet-100K (the scene archive used for self-supervised training)"
    },
    {
     "type": "figure",
     "src": "story/img/fair_tiles.jpg",
     "alt": "Four radar tiles from FAIR-CSAR.",
     "caption": "Tested on chips cut from here: FAIR-CSAR's 22-class chips. No new practice: the networks were simply fine-tuned and tested on the second dataset's chips.",
     "width_hint": "thumb",
     "bytes": 238408,
     "datasets": "Pictures from: FAIR-CSAR (the second scene archive, and the source of the harder chip test)"
    },
    {
     "type": "text",
     "beat": "expected",
     "html": "<p>The same pattern, smaller.</p>"
    },
    {
     "type": "text",
     "beat": "saw",
     "html": "<p>The same pattern. Plain DINO from SARDet-100K: 22.7 / 27.7 / 36.8, below the ImageNet start's 24.9 / 29.2 / 39.6 at every budget, and below it on eight of nine comparisons. Object-window training from the same archive: 26.6 / 31.9 / 40.9, above plain DINO by 3.9 / 4.2 / 4.1 on every repetition, and above the start at every budget. The same loss and the same repair, on a second chip test with 22 classes instead of 40. Now the honest part. The random-place control gets 25.8 / 29.2 / 40.7, most of that gain. On this test placement itself is within noise except at 3 %; in overall accuracy (the secondary metric) it is +3.2 / +5.1 / +1.2. And plain DINO on the dataset's own tiles (27.3 / 32.9 / 43.6, chapter 17) sits far above the archive-trained network on this same test.</p>"
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "fair_chip_mpc",
     "title": "FAIR-CSAR chip test: mean per-class accuracy on the clean FAIR-CSAR test chips (22 classes, %), unlabeled pile = SARDet-100K's scenes",
     "metric_label": "mean per-class accuracy on the clean test chips, %",
     "group_by_pool": true,
     "rows": [
      {
       "label": "no self-supervised training",
       "method_id": "f_base",
       "colour_role": "start",
       "pool": "no pile",
       "values": [
        24.9,
        29.2,
        39.6
       ]
      },
      {
       "label": "plain DINO from SARDet-100K",
       "method_id": "f_sd_dino",
       "colour_role": "plain",
       "pool": "SARDet-100K",
       "values": [
        22.7,
        27.7,
        36.8
       ]
      },
      {
       "label": "object-window training from SARDet-100K",
       "method_id": "f_sd_ro",
       "colour_role": "method",
       "pool": "SARDet-100K",
       "values": [
        26.6,
        31.9,
        40.9
       ]
      },
      {
       "label": "its random-place control",
       "method_id": "f_sd_ror",
       "colour_role": "control",
       "pool": "SARDet-100K",
       "values": [
        25.8,
        29.2,
        40.7
       ]
      },
      {
       "label": "plain DINO on the dataset's own tiles, 500 passes (chapter 17), for contrast",
       "method_id": "f_dino_t5",
       "colour_role": "contrast",
       "pool": "FAIR-CSAR tiles (500 passes, steps matched)",
       "faded": true,
       "values": [
        27.3,
        32.9,
        43.6
       ]
      }
     ],
     "reference": {
      "label": "no self-supervised training",
      "method_id": "f_base"
     },
     "pairs": [
      {
       "a": "f_sd_dino",
       "b": "f_base",
       "label": "plain DINO from SARDet-100K minus no self-supervised training",
       "expected_sign": "negative",
       "note": "below on eight of nine (1 %: +0.1 / -4.1 / -2.6; 3 %: -1.6 / -2.4 / -0.4; 10 %: -4.3 / -2.8 / -1.2; means -2.2 / -1.5 / -2.8)"
      },
      {
       "a": "f_sd_ro",
       "b": "f_sd_dino",
       "label": "object-window training minus plain DINO, both from SARDet-100K",
       "expected_sign": "positive",
       "note": "every repetition at every budget (1 %: +3.2 / +4.2 / +4.1; 3 %: +1.7 / +5.5 / +5.4; 10 %: +5.7 / +1.5 / +5.1)"
      },
      {
       "a": "f_sd_ro",
       "b": "f_base",
       "label": "object-window training minus no self-supervised training",
       "expected_sign": "positive",
       "note": "+1.7 / +2.7 / +1.3"
      },
      {
       "a": "f_sd_ror",
       "b": "f_sd_dino",
       "label": "its random-place control minus plain DINO",
       "expected_sign": "positive",
       "note": "eight of nine (1 %: +1.0 / +3.5 / +4.9; 3 %: -1.9 / +2.9 / +3.5; 10 %: +6.2 / +1.4 / +4.1; means +3.1 / +1.5 / +3.9)"
      },
      {
       "a": "f_sd_ro",
       "b": "f_sd_ror",
       "label": "object-window training minus its random-place control",
       "expected_sign": "none",
       "note": "+0.7 / +2.7 / +0.2 in mean per-class accuracy (seven of nine); +3.2 / +5.1 / +1.2 in overall accuracy"
      }
     ],
     "animate": "grow",
     "note": "The plain bar ends below the line, the object-window bar above it, the control bar close behind. Repetition values at 1 %: plain DINO 22.0 / 24.0 / 22.2; object windows 25.2 / 28.2 / 26.3. Overall accuracy in the tooltips: plain 40.7 / 46.9 / 57.4; object windows 46.3 / 53.5 / 62.2; control 43.1 / 48.4 / 61.0. The FAIR-CSAR network had 500 passes and a 2,970-step warm-up; steps are matched to SARDet-100K (148,500 against 146,900), passes per picture and warm-up are not."
    },
    {
     "type": "text",
     "beat": "means",
     "html": "<p>The repair is not a quirk of one archive-and-test combination. The robust part everywhere is training on small object-sized windows at all; the placement adds a clear amount on the ATRNet-STAR chips and a smaller, noisier amount here, and why the two tests differ in that share we have not measured. The archive matters, and that thought produces the twist. Two chip tests, one archive, one pattern. But is it the archive, or scene training itself? We had a second archive at hand.</p>"
    },
    {
     "type": "finding",
     "finding_id": "sardet-to-fair-repeats-the-pattern"
    },
    {
     "type": "recap",
     "text": "second chip test, same story: plain practice on SARDet-100K lands below no practice and object windows repair it by about 4 points; here random windows of the same sizes recover most of that, so the small windows are the robust part"
    }
   ]
  },
  {
   "id": "ch20-second-archive",
   "number": 19,
   "title": "A second archive, FAIR-CSAR, turns the loss into a gain",
   "eyebrow": "The twist, 2026-11-26",
   "question": "Does every scene archive hurt, or only this one?",
   "closing_question": "Two archives, one crude brightness rule for placing the windows. Would a smarter finder place them better?",
   "colour": "green",
   "finding_id": "second-archive-fair-to-atrnet",
   "date": "2026-11-26",
   "blocks": [
    {
     "type": "text",
     "html": "<p>Fifteen networks had already been trained on the FAIR-CSAR 1 m tiles: plain DINO, object-window training, its control, the SARMAE finder and its control, three repetitions each. We fine-tuned all of them on the ATRNet-STAR chips, at no new training cost.</p>"
    },
    {
     "type": "text",
     "beat": "expected",
     "html": "<p>We half-expected the loss to repeat: our working explanation was 'whole-scene views teach the scene'.</p>"
    },
    {
     "type": "text",
     "beat": "saw",
     "html": "<p>The opposite result: a gain instead of a loss. Plain DINO from FAIR-CSAR: 22.6 / 47.5 / 74.2. The ImageNet start: 20.7 / 43.4 / 71.7. Above, on every repetition at every budget, by 1.8 / 4.1 / 2.4. From SARDet-100K the identical recipe had been below the start. Nineteen thousand tiles beat ninety-four thousand scenes, by 4.8 / 5.6 / 1.9 points on every repetition, at the same number of training steps (148,500 against 146,900), though with 500 passes over the tiles against 100 over the scenes and a shorter warm-up. The fix, meanwhile, does not care which archive it is given: object-window training from FAIR-CSAR scores 26.8 / 49.9 / 74.7, above plain DINO and above its random-place control on every repetition, which makes eighteen of eighteen comparisons across the two archives on this test, and it lands within a point of object-window training from SARDet-100K (27.2 / 49.0 / 73.7). The SARMAE finder ties the rule here too (chapter 20 tells its story).</p>"
    },
    {
     "type": "animation",
     "kind": "windows",
     "params": {
      "mode": "random-only",
      "scene_src": "story/img/sardet_scenes.jpg",
      "scene_crop": {
       "x": 0.342,
       "y": 0.523,
       "w": 0.316,
       "h": 0.378
      },
      "second_scene_src": "story/img/fair_tiles.jpg",
      "second_scene_crop": {
       "x": 0.751,
       "y": 0.11,
       "w": 0.236,
       "h": 0.73
      },
      "n_wide": 2,
      "n_small": 4,
      "counter_label": "share of random training windows with no bright structure in them, measured over each whole archive",
      "counter_values": {
       "random": 27.0,
       "placed": 13.4
      },
      "counter_values_by_scene": {
       "mixed archive": {
        "wide_windows_empty_pct": 27.0,
        "small_windows_empty_pct": 42.3
       },
       "one-satellite archive": {
        "wide_windows_empty_pct": 13.4,
        "small_windows_empty_pct": 19.8
       }
      },
      "caption_left": "SARDet-100K: a near-empty sea scene",
      "caption_right": "FAIR-CSAR: a city tile"
     },
     "caption": "What a random practice window sees in each archive. On the near-empty sea scene most windows hold only water; on the FAIR-CSAR tile almost every window holds buildings, ships or roads. Measured over the whole archives: 27 % of wide windows and 42 % of small ones are empty on SARDet-100K, 13 % and 20 % on FAIR-CSAR. (The counter shows these measured shares, not a count from the drawing.)"
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "atrnet_acc",
     "title": "ATRNet-STAR chip test: accuracy on the official test set (40 types, %), two unlabeled piles",
     "metric_label": "accuracy on the official test set, %",
     "group_by_pool": true,
     "rows": [
      {
       "label": "no self-supervised training",
       "method_id": "a0",
       "colour_role": "start",
       "pool": "no pile",
       "values": [
        20.7,
        43.4,
        71.7
       ]
      },
      {
       "label": "plain DINO",
       "method_id": "xf_dino",
       "colour_role": "plain",
       "pool": "FAIR-CSAR tiles (500 passes, steps matched)",
       "values": [
        22.6,
        47.5,
        74.2
       ]
      },
      {
       "label": "object-window training",
       "method_id": "xf_ro",
       "colour_role": "method",
       "pool": "FAIR-CSAR tiles (500 passes, steps matched)",
       "values": [
        26.8,
        49.9,
        74.7
       ]
      },
      {
       "label": "its random-place control",
       "method_id": "xf_ror",
       "colour_role": "control",
       "pool": "FAIR-CSAR tiles (500 passes, steps matched)",
       "values": [
        23.9,
        48.8,
        74.0
       ]
      },
      {
       "label": "SARMAE finder",
       "method_id": "xf_rot",
       "colour_role": "method",
       "variant": "SARMAE finder",
       "pool": "FAIR-CSAR tiles (500 passes, steps matched)",
       "values": [
        26.4,
        49.6,
        74.4
       ]
      },
      {
       "label": "the SARMAE finder's random-place control",
       "method_id": "xf_rotr",
       "colour_role": "control",
       "pool": "FAIR-CSAR tiles (500 passes, steps matched)",
       "values": [
        23.0,
        47.7,
        73.7
       ]
      },
      {
       "label": "plain DINO (chapter 8)",
       "method_id": "xa_dino",
       "colour_role": "contrast",
       "pool": "SARDet-100K",
       "faded": true,
       "values": [
        17.8,
        41.8,
        72.3
       ]
      },
      {
       "label": "object-window training (chapter 11)",
       "method_id": "xa_ro",
       "colour_role": "contrast",
       "pool": "SARDet-100K",
       "faded": true,
       "values": [
        27.2,
        49.0,
        73.7
       ]
      },
      {
       "label": "same-dataset plain DINO on the ATRNet-STAR chips (chapter 14)",
       "method_id": "xi_dino",
       "colour_role": "contrast",
       "pool": "ATRNet-STAR chips",
       "faded": true,
       "values": [
        34.0,
        56.2,
        77.3
       ]
      }
     ],
     "reference": {
      "label": "no self-supervised training",
      "method_id": "a0"
     },
     "pairs": [
      {
       "a": "xf_dino",
       "b": "a0",
       "label": "plain DINO from FAIR-CSAR minus no self-supervised training",
       "expected_sign": "positive",
       "note": "every repetition at every budget (1 %: +1.7 / +1.8 / +1.9; 3 %: +5.2 / +4.7 / +2.3; 10 %: +3.0 / +3.0 / +1.3; means +1.8 / +4.1 / +2.4)"
      },
      {
       "a": "xf_ro",
       "b": "xf_dino",
       "label": "object-window training minus plain DINO, both from FAIR-CSAR",
       "expected_sign": "positive",
       "note": "every repetition at every budget (1 %: +4.2 / +3.4 / +5.0; 3 %: +1.8 / +2.9 / +2.7; 10 %: +0.6 / +0.2 / +0.7)"
      },
      {
       "a": "xf_ro",
       "b": "xf_ror",
       "label": "object-window training minus its random-place control",
       "expected_sign": "positive",
       "note": "every repetition at every budget (1 %: +2.9 / +2.1 / +3.5; 3 %: +1.8 / +0.7 / +0.9; 10 %: +0.9 / +0.8 / +0.3); with chapter 11's nine, 18 of 18 on this test"
      },
      {
       "a": "xf_rot",
       "b": "xf_ro",
       "label": "SARMAE finder minus brightness-rule windows",
       "expected_sign": "none",
       "note": "-0.4 / -0.3 / -0.3: another tie"
      },
      {
       "a": "xf_rot",
       "b": "xf_rotr",
       "label": "SARMAE finder minus its own random-place control",
       "expected_sign": "positive",
       "note": "every repetition at every budget (+3.4 / +1.9 / +0.7)"
      },
      {
       "a": "xf_dino",
       "b": "xa_dino",
       "label": "plain DINO from FAIR-CSAR minus plain DINO from SARDet-100K",
       "expected_sign": "positive",
       "note": "every repetition at every budget (1 %: +5.3 / +4.6 / +4.5; 3 %: +6.6 / +5.8 / +4.5; 10 %: +2.8 / +1.9 / +0.9; means +4.8 / +5.6 / +1.9): 19,036 tiles beat 94,034 scenes at matched steps (passes per picture not matched)"
      },
      {
       "a": "xf_ro",
       "b": "xa_ro",
       "label": "object-window training from FAIR-CSAR minus object-window training from SARDet-100K",
       "expected_sign": "none",
       "note": "-0.4 / +1.0 / +0.9: equal; the method removes the dependence on the archive"
      }
     ],
     "animate": "grow",
     "note": "The two plain-DINO bars tell the twist: from SARDet-100K below the line, from FAIR-CSAR above it. The faint top bar is practice on the target's own chips: the best cross-dataset result is still 7 points short of it. Repetition values of plain DINO from the tiles: 1 %: 22.5 / 22.6 / 22.6; 3 %: 48.0 / 47.6 / 46.8; 10 %: 74.2 / 74.7 / 73.6; object windows from the tiles: 26.7 / 26.1 / 27.6; 49.8 / 50.5 / 49.5; 74.7 / 74.9 / 74.3. The FAIR-CSAR networks had 500 passes and a 2,970-step warm-up; steps are matched to SARDet-100K (148,500 against 146,900), passes per picture and warm-up are not."
    },
    {
     "type": "chart",
     "kind": "diagnostic",
     "test": "diagnostic",
     "title": "A diagnostic, not a score: what a random training window contains",
     "metric_label": "share of windows or pictures, %",
     "source": "RegionSSL/outputs/pool_hit_rate_sardet.json and pool_hit_rate_fair_tiles.json",
     "rows": [],
     "reference": null,
     "panels": [
      {
       "title": "The two archives (every scene or tile, the real window recipe, four windows of each kind per picture)",
       "metric_label": "%",
       "x_labels": [
        "SARDet-100K",
        "FAIR-CSAR"
       ],
       "rows": [
        {
         "label": "wide windows with no bright structure",
         "method_id": "diag-empty-wide",
         "colour_role": "plain",
         "values": [
          27.0,
          13.4
         ]
        },
        {
         "label": "small windows with no bright structure",
         "method_id": "diag-empty-small",
         "colour_role": "plain",
         "values": [
          42.3,
          19.8
         ]
        },
        {
         "label": "near-empty pictures",
         "method_id": "diag-empty-pictures",
         "colour_role": "plain",
         "values": [
          9.5,
          7.3
         ]
        },
        {
         "label": "median share of a picture covered by bright structure",
         "method_id": "diag-bright-median",
         "colour_role": "plain",
         "values": [
          15,
          68
         ]
        },
        {
         "label": "wide windows containing an annotated object",
         "method_id": "diag-object-wide",
         "colour_role": "contrast",
         "values": [
          32,
          9.7
         ]
        }
       ]
      },
      {
       "title": "Inside SARDet-100K, by source collection: windows with no bright structure",
       "metric_label": "%",
       "x_labels": [
        "wide windows",
        "small windows"
       ],
       "rows": [
        {
         "label": "the largest ship collection (called Shipdataset in the archive)",
         "method_id": "diag-src-shipdataset",
         "colour_role": "plain",
         "values": [
          45,
          65
         ]
        },
        {
         "label": "the second ship collection (called HRSID in the archive; 69 % of its scenes are near-empty)",
         "method_id": "diag-src-hrsid",
         "colour_role": "plain",
         "values": [
          65,
          81
         ]
        },
        {
         "label": "two land collections (called OGSOD and SIVED in the archive)",
         "method_id": "diag-src-land",
         "colour_role": "plain",
         "values": [
          1,
          1
         ],
         "value_labels": [
          "about 1",
          "about 1"
         ]
        }
       ]
      }
     ],
     "note": "'Bright structure' = the brightness rule's usable blobs, no labels; a window is 'empty' when less than 1 % of it is covered by such blobs. The archives differ in how often a window holds any bright structure, not in how often it holds an annotated object (SARDet-100K has more of those)."
    },
    {
     "type": "text",
     "html": "<p>On chapter 16's SARDet-100K chip test, which cannot separate methods, the five tile-trained networks land within a point or two of the start (81.0 to 82.5 % at 1 % labels against 81.0), inside that test's noise like every other network.</p>"
    },
    {
     "type": "text",
     "beat": "means",
     "html": "<p>An honest correction and a stronger method in one sentence: the loss of chapter 8 belongs to SARDet-100K, so what the archive contains decides whether plain scene training helps or hurts; object-window training is above the start from both archives and removes that dependence. Why do the archives differ? We measured what a random training window actually contains. In SARDet-100K 27 % of wide windows and 42 % of small ones hold no bright structure at all, driven by the ship-at-sea collections; in FAIR-CSAR, 13 and 20 %. That suggested an explanation, 'too many empty-water views', which we wrote down and then set out to test. Two questions were left, and both were tested the same week. Is our crude brightness rule just a worse version of DINOSAR's published content map? And is SARDet-100K bad because of all that empty water?</p>"
    },
    {
     "type": "callout",
     "tone": "scope",
     "html": "<p><span class='dot gray'></span> The explanation proposed here ('too many empty-water views') is marked gray: chapter 22 tests it directly and does not support it.</p>"
    },
    {
     "type": "finding",
     "finding_id": "second-archive-fair-to-atrnet"
    },
    {
     "type": "recap",
     "text": "from a second archive the same plain recipe helps (+1.8 at 1 %) instead of hurting (-3.0): the archive decides whether plain scene training helps or hurts; object windows are the best result from both archives and beat random placement 18 times out of 18 on the ATRNet-STAR chips"
    }
   ]
  },
  {
   "id": "ch16-big-model",
   "number": 20,
   "title": "Would a smarter finder do better? SARMAE, a big radar model, tries",
   "eyebrow": "The expensive finder, 2026-11-22",
   "question": "Would a smarter region finder beat the brightness rule?",
   "closing_question": "A big radar model did no better than the rule. Is the rule just a worse version of a published content map? And is SARDet-100K bad because of empty water?",
   "colour": "green",
   "finding_id": "foundation-model-finder-ties-the-rule",
   "date": "2026-11-22",
   "blocks": [
    {
     "type": "text",
     "html": "<p>The brightness rule is crude. It finds bright blobs, misses faint targets, keeps bright coastline and roads, and only 6 % of its boxes are centered on an annotated object. The natural upgrade is a bigger brain. A <b>foundation model</b> is a very large network pretrained on a huge picture collection so it can be reused for many tasks; the one we used is a radar foundation model with 86 million adjustable numbers, trained on 1.3 million radar pictures, a 1.3-gigabyte file. We never trained it and never used it at test time. We only asked it where to look: its attention map over each scene (the big model's own picture of which spots it attends to most), the brightest two percent kept, split into blobs, at most twenty per scene. Because its boxes have a different size mix (median 16 against 10 pixels across, about two and a half times the area, but a shorter tail: 95 % below 44 against 70 pixels), it gets its own random-place control with its own sizes.</p>"
    },
    {
     "type": "text",
     "beat": "expected",
     "html": "<p>If better pointing gives a better small network, the method needs the big model; if not, the cheap rule is enough and the method stays teacher-free.</p>"
    },
    {
     "type": "text",
     "beat": "saw",
     "html": "<p>Its boxes are twice as often centered on an annotated object (12 % against 6 %), with the same reach (its boxes find about as many of the annotated objects as the rule's do), and half as many of them. And that buys nothing. On the ATRNet-STAR chips the small network trained on the big model's windows reaches 25.3 / 49.0 / 73.5 against the brightness rule's 27.2 / 49.0 / 73.7: 1.9 points behind at 1 % on all three repetitions, level at 3 and 10 %. Against its own random control (18.4 / 42.5 / 72.5) it wins by 6.9 / 6.6 / 1.0 on every repetition, so placement still matters a great deal; it is the precision of the pointer that does not. On one repetition of the SARDet-100K detection test it lands within 0.2 points of the rule; on the archive's own chips, within noise.</p>"
    },
    {
     "type": "figure",
     "src": "/file/TeacherRegions/outputs/check_300/preview_zoom2_top5.png",
     "alt": "Radar scenes with thin boxes in three colors: white annotation boxes, red brightness-rule boxes on bright blobs, and blue and yellow boxes from the big model's attention, larger and scattered over the scene.",
     "caption": "Can SARMAE, a big pretrained radar model, point to better places than a pixel rule? Four of sixteen scenes (open the file for all): white = the dataset's annotations (for you only), red = the brightness rule, blue and yellow = the two kinds of box taken from the big model's attention (yellow is a variant we dropped). The big model's boxes are larger squares scattered over the scene, often on empty water; the rule sticks to bright blobs. Trained with either, the small network reached the same accuracy.",
     "key": "The key line printed at the top of the image reads 'white = annotation boxes (measure only); red = brightness rule; blue = teacher cls; yellow = teacher norm': 'teacher' is SARMAE, 'cls' and 'norm' are its two kinds of attention map.",
     "width_hint": "full",
     "crop": {
      "x": 0.0,
      "y": 0.02,
      "w": 0.5,
      "h": 0.49
     },
     "click_to_open": true,
     "bytes": 2350321,
     "datasets": "Pictures from: SARDet-100K scenes (where SARMAE's attention points)"
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "atrnet_acc",
     "title": "ATRNet-STAR chip test: accuracy on the official test set (40 types, %), unlabeled pile = SARDet-100K's scenes",
     "metric_label": "accuracy on the official test set, %",
     "rows": [
      {
       "label": "object windows placed by the brightness rule",
       "method_id": "xa_ro",
       "colour_role": "method",
       "values": [
        27.2,
        49.0,
        73.7
       ]
      },
      {
       "label": "object windows placed by the big model",
       "method_id": "xa_rot",
       "colour_role": "method",
       "variant": "SARMAE finder",
       "values": [
        25.3,
        49.0,
        73.5
       ]
      },
      {
       "label": "random windows of the big model's sizes (its control)",
       "method_id": "xa_rotr",
       "colour_role": "control",
       "values": [
        18.4,
        42.5,
        72.5
       ]
      },
      {
       "label": "plain DINO on the scenes",
       "method_id": "xa_dino",
       "colour_role": "plain",
       "values": [
        17.8,
        41.8,
        72.3
       ]
      },
      {
       "label": "no self-supervised training",
       "method_id": "a0",
       "colour_role": "start",
       "faded": true,
       "values": [
        20.7,
        43.4,
        71.7
       ]
      }
     ],
     "reference": {
      "label": "object windows placed by the brightness rule",
      "method_id": "xa_ro"
     },
     "second_reference": {
      "label": "no self-supervised training",
      "method_id": "a0",
      "style": "faint"
     },
     "pairs": [
      {
       "a": "xa_rot",
       "b": "xa_ro",
       "label": "SARMAE windows minus brightness-rule windows",
       "expected_sign": "none",
       "note": "1 %: -1.7 / -2.6 / -1.4 (behind on all three repetitions); 3 %: +0.1 / -0.2 / +0.2; 10 %: -0.6 / -0.1 / +0.1 (means -1.9 / 0.0 / -0.2)"
      },
      {
       "a": "xa_rot",
       "b": "xa_rotr",
       "label": "SARMAE windows minus their own random-place control",
       "expected_sign": "positive",
       "note": "every repetition at every budget (1 %: +7.4 / +6.9 / +6.4; 3 %: +6.4 / +6.2 / +7.1; 10 %: +0.4 / +1.0 / +1.7)"
      },
      {
       "a": "xa_rot",
       "b": "xa_dino",
       "label": "SARMAE windows minus plain DINO",
       "expected_sign": "positive",
       "note": "every repetition at every budget (+7.5 / +7.1 / +1.2)"
      }
     ],
     "animate": "dots",
     "note": "Repetition values of the SARMAE windows at 1 %: 25.9 / 24.8 / 25.2."
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "sardet_map",
     "title": "Detection test, one repetition: mAP in points (6 classes, official test set)",
     "metric_label": "mAP on the official test set, points",
     "splits": [
      1
     ],
     "rows": [
      {
       "label": "no self-supervised training",
       "method_id": "d_base",
       "colour_role": "start",
       "values": [
        15.3,
        20.7,
        28.4
       ]
      },
      {
       "label": "brightness-rule windows",
       "method_id": "d_ro",
       "colour_role": "method",
       "values": [
        17.1,
        22.7,
        29.6
       ]
      },
      {
       "label": "SARMAE windows",
       "method_id": "d_rot",
       "colour_role": "method",
       "variant": "SARMAE finder",
       "values": [
        16.9,
        22.5,
        29.8
       ]
      },
      {
       "label": "the SARMAE finder's random-place control",
       "method_id": "d_rotr",
       "colour_role": "control",
       "values": [
        16.2,
        21.8,
        28.9
       ]
      }
     ],
     "reference": {
      "label": "no self-supervised training",
      "method_id": "d_base"
     },
     "second_reference": {
      "label": "brightness-rule windows",
      "method_id": "d_ro",
      "style": "dotted"
     },
     "pairs": [
      {
       "a": "d_rot",
       "b": "d_ro",
       "label": "SARMAE windows minus brightness-rule windows",
       "expected_sign": "none",
       "note": "-0.2 / -0.2 / +0.2, one repetition"
      },
      {
       "a": "d_rot",
       "b": "d_base",
       "label": "SARMAE windows minus no self-supervised training",
       "expected_sign": "positive",
       "note": "+1.6 / +1.7 / +1.4, one repetition"
      },
      {
       "a": "d_rotr",
       "b": "d_base",
       "label": "the big model's control minus no self-supervised training",
       "expected_sign": "positive",
       "note": "+0.8 / +1.1 / +0.5, one repetition (the brightness-size control gains +1.7 / +1.6 / +1.0 on the same repetition)"
      }
     ],
     "animate": "dots",
     "note": "One repetition, no repeat. A different ruler: detection points."
    },
    {
     "type": "text",
     "html": "<p>A third test, on chips cut from the archive's own boxes, arrives in chapter 16; there the two finders tie as well, 82.0 against 82.4 % mean per-class accuracy at 1 % labels (the big model's own control 80.4), differences that chapter 16 shows are inside that test's noise.</p>"
    },
    {
     "type": "animation",
     "kind": "windows",
     "params": {
      "scene_src": "/file/TeacherRegions/outputs/check_300/preview_zoom2_top5.png",
      "scene_crop": {
       "x": 0.0,
       "y": 0.02,
       "w": 0.25,
       "h": 0.245
      },
      "mode": "two-finders",
      "n_wide": 2,
      "n_small": 4,
      "finder_colours": {
       "brightness rule": "#ff4d4d",
       "big-model finder": "#4da6ff"
      },
      "counter_label": "boxes centered on an annotated object",
      "counter_values": {
       "random": 6.2,
       "placed": 12.3
      },
      "finder_values": {
       "brightness rule": 6.2,
       "big-model finder": 12.3
      },
      "bars": [
       {
        "label": "brightness rule, ATRNet-STAR chips at 1 % labels",
        "method_id": "xa_ro",
        "test": "atrnet_acc",
        "budget": "1pct"
       },
       {
        "label": "SARMAE finder, ATRNet-STAR chips at 1 % labels",
        "method_id": "xa_rot",
        "test": "atrnet_acc",
        "budget": "1pct"
       }
      ],
      "caption_left": "the brightness rule's boxes (red)",
      "caption_right": "the big model's boxes (blue)"
     },
     "caption": "The brightness rule's red boxes and the big model's blue boxes appear on the same scene; a counter shows how often each finder's boxes are centered on an annotated object (6 % against 12 %) while the two accuracy bars beside the scene stop about two points apart."
    },
    {
     "type": "text",
     "beat": "means",
     "html": "<p>What the windows need is label-free bright structure, which the cheap rule already finds. A 1.3-gigabyte helper that does no better than a pixel rule is good news for a paper about small models: the method stays cheap and needs no teacher. One objection remained. Maybe the vehicle dataset is simply too different from the archive, and that difference, not the windows, drives everything. The clean answer is to test on chips cut from the archive's own boxes.</p>"
    },
    {
     "type": "finding",
     "finding_id": "foundation-model-finder-ties-the-rule"
    },
    {
     "type": "recap",
     "text": "a 1.3 GB radar foundation model as the finder points twice as precisely as the pixel rule and trains a network that is no better (25.3 against 27.2 at 1 %); placement matters, the pointer's precision does not; the method stays cheap"
    }
   ]
  },
  {
   "id": "ch21-content-map",
   "number": 21,
   "title": "A third finder: DINOSAR's published content map",
   "eyebrow": "The last finder, 2026-11-27",
   "question": "Is the brightness rule just a worse version of the published content-aware method's map?",
   "closing_question": "Is SARDet-100K a bad teacher because so many of its views are empty water?",
   "colour": "yellow",
   "finding_id": "content-map-finder-ties-the-rule",
   "date": "2026-11-27",
   "blocks": [
    {
     "type": "text",
     "html": "<p>In November 2026 a paper called DINOSAR appeared with the same core idea as ours: choose practice views by what is in the picture, not at random. It picks its views with a 'content map', a picture of how sharply brightness changes around each pixel, and shows on seven million radar tiles that this beats random crops. A reviewer will ask whether our brightness rule is a poorer version of that map. So we re-implemented the map in our own code, line by line, turned it into boxes with the same rule we used for the big model, and dropped it into our recipe as the thing that decides where the windows go, on both archives, with a random-place control of its own sizes. Only the map is theirs; their way of cutting views (their crop sampler) and their large network were not used, because our recipe sizes each window from the box it sits on. This is their map inside our method, not a rerun of their paper.</p>"
    },
    {
     "type": "text",
     "beat": "expected",
     "html": "<p>Either the published map wins, and the brightness rule was the weak link, or it ties, and the finder question is closed.</p>"
    },
    {
     "type": "text",
     "beat": "saw",
     "html": "<p>On annotated scenes the content map is the most object-precise of the three finders: 23 % of its boxes are centered on an annotated object, against 12 % for the big model and 6 % for the brightness rule, with fewer and larger boxes. It still trains the same network. From SARDet-100K on the ATRNet-STAR chips: 26.6 / 49.9 / 74.2 against the rule's 27.2 / 49.0 / 73.7, no difference detected at 1 % or 3 %: at 3 % the content map is ahead on all three repetitions (+0.7 / +0.9 / +1.3), but by less than the two-point floor between differently trained networks, so we do not count it. From FAIR-CSAR: 27.6 / 49.9 / 74.5 against 26.8 / 49.9 / 74.7. On the FAIR-CSAR chips: 28.9 / 34.0 / 44.7 against 28.6 / 34.0 / 43.7. Every gap is within about two points, the spread between differently trained networks. Against its own random-place control it is ahead on all 27 comparisons across those three tests, which rest on six trained networks; on the saturated SARDet-100K chip test nothing separates.</p>"
    },
    {
     "type": "figure",
     "src": "/file/GradientRegions/outputs/regions_sardet/regions_preview.png",
     "alt": "Twelve radar scenes in a grid with thin boxes: white annotation boxes, many small red boxes from the brightness rule, and fewer larger blue boxes from the DINOSAR content-map finder, both on the same bright things.",
     "caption": "Two label-free ways of choosing where to cut practice windows, drawn on the same twelve scenes. White: the dataset's annotations, for you only. Red: our brightness rule. Blue: the finder built from the published content map (how much the picture changes around each pixel). The blue finder draws fewer, larger boxes and lands on labeled objects almost four times as often, yet training with either gave the same accuracy.",
     "key": "The key line printed at the top of the image reads 'white = annotation boxes (measure only); red = brightness rule; blue = gradient content': 'gradient content' is the DINOSAR content-map finder.",
     "width_hint": "full",
     "click_to_open": true,
     "bytes": 1703914,
     "datasets": "Pictures from: SARDet-100K scenes (brightness rule against DINOSAR's content map)"
    },
    {
     "type": "figure",
     "src": "/file/GradientRegions/outputs/regions_fair_tiles/regions_fair_tiles_preview.png",
     "alt": "Twelve city tiles with red and blue boxes covering most of each tile.",
     "caption": "The same two finders on the FAIR-CSAR tiles. Almost everything is bright structure, so both finders fill the tile with boxes; a random window also lands on structure, which is why the random control trails by less on this pile. (3.5 MB; opens in a new tab.)",
     "width_hint": "small",
     "click_to_open": true,
     "inline_preview": false,
     "bytes": 3539990,
     "datasets": "Pictures from: FAIR-CSAR tiles (brightness rule against DINOSAR's content map)"
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "atrnet_acc",
     "title": "ATRNet-STAR chip test: accuracy on the official test set (40 types, %), unlabeled pile = SARDet-100K's scenes",
     "metric_label": "accuracy on the official test set, %",
     "rows": [
      {
       "label": "brightness-rule windows",
       "method_id": "xa_ro",
       "colour_role": "method",
       "values": [
        27.2,
        49.0,
        73.7
       ]
      },
      {
       "label": "content-map windows",
       "method_id": "xa_rog",
       "colour_role": "method",
       "variant": "DINOSAR content-map finder",
       "values": [
        26.6,
        49.9,
        74.2
       ]
      },
      {
       "label": "random windows of the content map's sizes (its control)",
       "method_id": "xa_rogr",
       "colour_role": "control",
       "values": [
        20.1,
        44.5,
        72.3
       ]
      },
      {
       "label": "SARMAE windows (chapter 20)",
       "method_id": "xa_rot",
       "colour_role": "method",
       "variant": "SARMAE finder",
       "faded": true,
       "values": [
        25.3,
        49.0,
        73.5
       ]
      },
      {
       "label": "the big model's control",
       "method_id": "xa_rotr",
       "colour_role": "control",
       "faded": true,
       "values": [
        18.4,
        42.5,
        72.5
       ]
      },
      {
       "label": "the brightness rule's control (chapter 11)",
       "method_id": "xa_ror",
       "colour_role": "control",
       "faded": true,
       "values": [
        20.9,
        45.4,
        72.7
       ]
      },
      {
       "label": "plain DINO on the scenes",
       "method_id": "xa_dino",
       "colour_role": "plain",
       "values": [
        17.8,
        41.8,
        72.3
       ]
      },
      {
       "label": "no self-supervised training",
       "method_id": "a0",
       "colour_role": "start",
       "faded": true,
       "values": [
        20.7,
        43.4,
        71.7
       ]
      }
     ],
     "reference": {
      "label": "brightness-rule windows",
      "method_id": "xa_ro"
     },
     "second_reference": {
      "label": "no self-supervised training",
      "method_id": "a0",
      "style": "faint"
     },
     "pairs": [
      {
       "a": "xa_rog",
       "b": "xa_ro",
       "label": "content-map windows minus brightness-rule windows",
       "expected_sign": "none",
       "note": "1 %: -0.1 / -2.2 / +0.6 (no difference detected); 3 %: +0.7 / +0.9 / +1.3 (ahead on all three repetitions but under the two-point floor, so not counted); 10 %: +0.7 / +0.2 / +0.5 (means -0.6 / +1.0 / +0.5)"
      },
      {
       "a": "xa_rog",
       "b": "xa_rogr",
       "label": "content-map windows minus their own random-place control",
       "expected_sign": "positive",
       "note": "every repetition at every budget (1 %: +7.9 / +5.0 / +6.6; 3 %: +5.2 / +5.2 / +6.0; 10 %: +1.5 / +0.9 / +3.4; means +6.5 / +5.5 / +1.9)"
      },
      {
       "a": "xa_rog",
       "b": "xa_dino",
       "label": "content-map windows minus plain DINO",
       "expected_sign": "positive",
       "note": "every repetition at every budget (1 %: +10.4 / +7.1 / +9.1; 3 %: +8.1 / +8.4 / +7.8; 10 %: +2.8 / +1.2 / +1.6; means +8.9 / +8.1 / +1.9)"
      }
     ],
     "animate": "dots",
     "note": "The 'finder minus rule' dots hug zero; the 'finder minus its own control' dots sit well above it. Repetition values of the content-map windows at 1 %: 27.5 / 25.1 / 27.2. The three controls, which differ only in window sizes, spread 2.5 points (20.9 / 18.4 / 20.1): that is the floor between differently trained networks."
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "atrnet_acc",
     "title": "ATRNet-STAR chip test: accuracy on the official test set (40 types, %), unlabeled pile = the FAIR-CSAR tiles",
     "metric_label": "accuracy on the official test set, %",
     "rows": [
      {
       "label": "brightness-rule windows",
       "method_id": "xf_ro",
       "colour_role": "method",
       "values": [
        26.8,
        49.9,
        74.7
       ]
      },
      {
       "label": "content-map windows",
       "method_id": "xf_rog",
       "colour_role": "method",
       "variant": "DINOSAR content-map finder",
       "values": [
        27.6,
        49.9,
        74.5
       ]
      },
      {
       "label": "random windows of the content map's sizes (its control)",
       "method_id": "xf_rogr",
       "colour_role": "control",
       "values": [
        23.5,
        47.3,
        73.8
       ]
      },
      {
       "label": "SARMAE windows (chapter 19)",
       "method_id": "xf_rot",
       "colour_role": "method",
       "variant": "SARMAE finder",
       "faded": true,
       "values": [
        26.4,
        49.6,
        74.4
       ]
      },
      {
       "label": "the big model's control",
       "method_id": "xf_rotr",
       "colour_role": "control",
       "faded": true,
       "values": [
        23.0,
        47.7,
        73.7
       ]
      },
      {
       "label": "the brightness rule's control",
       "method_id": "xf_ror",
       "colour_role": "control",
       "faded": true,
       "values": [
        23.9,
        48.8,
        74.0
       ]
      },
      {
       "label": "plain DINO on the tiles",
       "method_id": "xf_dino",
       "colour_role": "plain",
       "values": [
        22.6,
        47.5,
        74.2
       ]
      },
      {
       "label": "no self-supervised training",
       "method_id": "a0",
       "colour_role": "start",
       "faded": true,
       "values": [
        20.7,
        43.4,
        71.7
       ]
      }
     ],
     "reference": {
      "label": "brightness-rule windows",
      "method_id": "xf_ro"
     },
     "second_reference": {
      "label": "no self-supervised training",
      "method_id": "a0",
      "style": "faint"
     },
     "pairs": [
      {
       "a": "xf_rog",
       "b": "xf_ro",
       "label": "content-map windows minus brightness-rule windows",
       "expected_sign": "none",
       "note": "a tie: 1 %: +1.0 / +1.9 / -0.4; 3 %: +0.3 / -0.7 / +0.2; 10 %: -0.2 / -0.6 / +0.4 (means +0.8 / -0.1 / -0.1; the result table, which keeps more decimals, prints the 3 % mean as -0.0)"
      },
      {
       "a": "xf_rog",
       "b": "xf_rogr",
       "label": "content-map windows minus their own random-place control",
       "expected_sign": "positive",
       "note": "every repetition at every budget (1 %: +4.2 / +4.8 / +3.4; 3 %: +1.8 / +3.6 / +2.2; 10 %: +0.5 / +0.4 / +1.3; means +4.1 / +2.6 / +0.7)"
      },
      {
       "a": "xf_rog",
       "b": "xf_dino",
       "label": "content-map windows minus plain DINO",
       "expected_sign": "positive",
       "note": "+5.0 / +2.4 / +0.4; eight of nine"
      }
     ],
     "animate": "dots",
     "note": "Same picture from the second archive: the finders tie, each beats random placement."
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "fair_chip_mpc",
     "title": "FAIR-CSAR chip test: mean per-class accuracy on the clean FAIR-CSAR test chips (22 classes, %), unlabeled pile = the FAIR-CSAR tiles, 500 passes",
     "metric_label": "mean per-class accuracy on the clean test chips, %",
     "rows": [
      {
       "label": "brightness-rule windows",
       "method_id": "f_ro_t5",
       "colour_role": "method",
       "values": [
        28.6,
        34.0,
        43.7
       ]
      },
      {
       "label": "content-map windows",
       "method_id": "f_rog_t5",
       "colour_role": "method",
       "variant": "DINOSAR content-map finder",
       "values": [
        28.9,
        34.0,
        44.7
       ]
      },
      {
       "label": "random windows of the content map's sizes (its control)",
       "method_id": "f_rogr_t5",
       "colour_role": "control",
       "values": [
        26.3,
        31.2,
        41.4
       ]
      },
      {
       "label": "SARMAE windows (chapter 17)",
       "method_id": "f_rot_t5",
       "colour_role": "method",
       "variant": "SARMAE finder",
       "faded": true,
       "values": [
        28.5,
        33.8,
        43.7
       ]
      },
      {
       "label": "the big model's control",
       "method_id": "f_rotr_t5",
       "colour_role": "control",
       "faded": true,
       "values": [
        25.0,
        31.4,
        40.8
       ]
      },
      {
       "label": "the brightness rule's control",
       "method_id": "f_ror_t5",
       "colour_role": "control",
       "faded": true,
       "values": [
        28.8,
        32.9,
        41.5
       ]
      },
      {
       "label": "plain DINO on the tiles",
       "method_id": "f_dino_t5",
       "colour_role": "plain",
       "values": [
        27.3,
        32.9,
        43.6
       ]
      },
      {
       "label": "no self-supervised training",
       "method_id": "f_base",
       "colour_role": "start",
       "faded": true,
       "values": [
        24.9,
        29.2,
        39.6
       ]
      }
     ],
     "reference": {
      "label": "brightness-rule windows",
      "method_id": "f_ro_t5"
     },
     "second_reference": {
      "label": "no self-supervised training",
      "method_id": "f_base",
      "style": "dotted"
     },
     "pairs": [
      {
       "a": "f_rog_t5",
       "b": "f_ro_t5",
       "label": "content-map windows minus brightness-rule windows",
       "expected_sign": "none",
       "note": "1 %: +0.8 / +0.1 / 0.0; 3 %: +0.3 / -1.5 / +1.1; 10 %: +3.3 / -1.9 / +1.7 (means +0.3 / 0.0 / +1.0; noisy, a tie)"
      },
      {
       "a": "f_rog_t5",
       "b": "f_rogr_t5",
       "label": "content-map windows minus their own random-place control",
       "expected_sign": "positive",
       "note": "every repetition at every budget (1 %: +5.1 / +2.1 / +0.6; 3 %: +5.2 / +2.9 / +0.4; 10 %: +3.3 / +3.7 / +3.0; means +2.6 / +2.8 / +3.3), established mainly at 10 % where the three repetitions sit within 0.4 of each other"
      },
      {
       "a": "f_rog_t5",
       "b": "f_dino_t5",
       "label": "content-map windows minus plain DINO",
       "expected_sign": "positive",
       "note": "+1.6 / +1.1 / +1.1; seven of nine"
      },
      {
       "a": "f_rog_t5",
       "b": "f_base",
       "label": "content-map windows minus no self-supervised training",
       "expected_sign": "positive",
       "note": "every repetition at every budget (1 %: +6.0 / +3.0 / +2.9; 3 %: +4.9 / +3.4 / +6.2; 10 %: +4.9 / +3.1 / +7.4; means +4.0 / +4.8 / +5.1)"
      }
     ],
     "animate": "dots",
     "note": "On this test the three finders score the same (28.6 / 28.5 / 28.9 at 1 %) while their three random controls differ by up to 3.8 points (28.8 / 25.0 / 26.3), so the size of a placement gain here depends on which control is subtracted. Overall accuracy in the tooltips: content map 49.3 / 56.4 / 64.9; SARMAE finder 49.4 / 56.4 / 64.5; rule 48.3 / 55.5 / 63.6."
    },
    {
     "type": "table",
     "caption": "SARDet-100K chip test (chapter 16's saturated test; mean per-class accuracy, 6 classes, %): the DINOSAR content-map finder lands in the same band as everything else; values at 1 / 3 / 10 % labels",
     "columns": [
      "practiced on",
      "content-map windows",
      "brightness-rule windows",
      "the content map's control",
      "content map minus rule (mean of three repetitions)"
     ],
     "rows": [
      [
       "SARDet-100K",
       "81.8 / 91.9 / 97.1",
       "82.4 / 91.9 / 96.8",
       "81.9 / 91.8 / 96.9",
       "-0.6 / 0.0 / +0.3"
      ],
      [
       "the FAIR-CSAR tiles",
       "80.6 / 91.2 / 97.0",
       "82.5 / 90.6 / 96.7",
       "80.7 / 91.6 / 97.0",
       "-1.9 / +0.5 / +0.2 (at 1 %: -0.6 / -2.1 / -3.0 on the three repetitions)"
      ]
     ],
     "note": "Repetition spread 2 to 4 points at 1 % and about 1 point at 10 %; nothing separates, not even plain DINO from the start, so this test is left out of the control count."
    },
    {
     "type": "chart",
     "kind": "diagnostic",
     "test": "diagnostic",
     "title": "A diagnostic, not a score: how the three finders behave on 300 labeled pictures per pile (labels read only to measure)",
     "metric_label": "finder statistics, one unit per panel",
     "source": "TeacherRegions/outputs/regions_cls/regions_box_agreement.json; GradientRegions/outputs/regions_sardet and regions_fair_tiles box-agreement files",
     "rows": [],
     "reference": null,
     "panels": [
      {
       "title": "Share of the annotated objects a finder reaches with at least one box, %",
       "metric_label": "%",
       "x_labels": [
        "brightness rule",
        "SARMAE finder",
        "DINOSAR content-map finder"
       ],
       "rows": [
        {
         "label": "SARDet-100K scenes (annotated boxes reached)",
         "method_id": "diag-f-reached-sardet",
         "colour_role": "plain",
         "values": [
          59.9,
          57.3,
          55.5
         ]
        },
        {
         "label": "FAIR-CSAR tiles (annotated objects reached)",
         "method_id": "diag-f-reached-fair",
         "colour_role": "plain",
         "values": [
          33.8,
          41.5,
          49.8
         ]
        }
       ]
      },
      {
       "title": "Share of a finder's boxes whose center lies on an annotated object, %",
       "metric_label": "%",
       "x_labels": [
        "brightness rule",
        "SARMAE finder",
        "DINOSAR content-map finder"
       ],
       "rows": [
        {
         "label": "SARDet-100K scenes",
         "method_id": "diag-f-centres-sardet",
         "colour_role": "plain",
         "values": [
          6.2,
          12.3,
          23.0
         ]
        },
        {
         "label": "FAIR-CSAR tiles",
         "method_id": "diag-f-centres-fair",
         "colour_role": "plain",
         "values": [
          1.6,
          3.8,
          5.1
         ]
        }
       ]
      },
      {
       "title": "Usable boxes per picture (at least 12 pixels across)",
       "metric_label": "boxes per picture",
       "x_labels": [
        "brightness rule",
        "SARMAE finder",
        "DINOSAR content-map finder"
       ],
       "rows": [
        {
         "label": "SARDet-100K scenes",
         "method_id": "diag-f-count-sardet",
         "colour_role": "plain",
         "values": [
          29.5,
          17.5,
          8.7
         ]
        },
        {
         "label": "FAIR-CSAR tiles",
         "method_id": "diag-f-count-fair",
         "colour_role": "plain",
         "values": [
          30.0,
          17.8,
          13.7
         ]
        }
       ]
      },
      {
       "title": "Box size on the SARDet-100K scenes, pixels",
       "metric_label": "pixels",
       "x_labels": [
        "brightness rule",
        "SARMAE finder",
        "DINOSAR content-map finder"
       ],
       "rows": [
        {
         "label": "median box",
         "method_id": "diag-f-median-sardet",
         "colour_role": "plain",
         "values": [
          10,
          16,
          21
         ]
        },
        {
         "label": "95 % of boxes are smaller than",
         "method_id": "diag-f-p95-sardet",
         "colour_role": "plain",
         "values": [
          70,
          44,
          102
         ],
         "value_labels": [
          "70",
          "44",
          "about 102 (the full-pile figure; 104 on the 300-scene check)"
         ]
        }
       ]
      }
     ],
     "note": "Three finders that differ fourfold in how often they sit on a labeled object, and threefold in how many boxes they draw, train networks that score the same."
    },
    {
     "type": "text",
     "beat": "means",
     "html": "<p>Three label-free finders have now gone through the same recipe, differing only in the boxes they hand it, and they land within about two points of each other on every test that can tell, while each beats random placement on the ATRNet-STAR chips from both archives. They differ greatly in how often their boxes sit on a labeled object (6, 12 and 23 %) and in how many they draw (30, 18 and 9 per scene); none of that changed the result. Where placement matters, the gain comes from putting small views on bright, label-free structure rather than at random, and a finder four times more precise about objects does not transfer better. We did not test a pinpoint finder, so the claim is 'coarse placement on bright structure is enough', not 'precision never matters'. That closes the finder question. The other question was about the archive itself. We had said it was the empty water. Now we tested that.</p>"
    },
    {
     "type": "finding",
     "finding_id": "content-map-finder-ties-the-rule"
    },
    {
     "type": "recap",
     "text": "a third label-free finder, DINOSAR's content map, ties the brightness rule within about two points on every test that can tell and beats its own random control on all 27 comparisons (the comparison is new; the map is not ours): coarse placement on bright structure is enough"
    }
   ]
  },
  {
   "id": "ch22-reselect",
   "number": 22,
   "title": "Testing our own explanation: is it the empty water?",
   "eyebrow": "Our own explanation on trial, 2026-11-27",
   "question": "Is SARDet-100K's harm caused by its share of empty, background-only views?",
   "closing_question": "One side road before closing, back at the start of the project: the chips carry a record of how each one was taken. Could that help too?",
   "colour": "green",
   "finding_id": "archive-reselection-does-not-fix-plain-training",
   "date": "2026-11-27",
   "blocks": [
    {
     "type": "text",
     "html": "<p>The prediction was simple. In SARDet-100K, 27 % of wide training views hold no bright structure, 'empty' meaning our brightness rule finds nothing in them. Split the archive by content and that share swings: the half of the scenes with the most bright structure, 2.5 %; the land collections, 14 %, about FAIR-CSAR's 13; the emptier half, 51 %; the sea collections, 46 %. If empty views were the cause, plain DINO on the structure-rich half or the land collections should rise toward FAIR-CSAR's 22.6 / 47.5 / 74.2, and the emptier parts should fall.</p>"
    },
    {
     "type": "figure",
     "src": "story/img/sardet_scenes.jpg",
     "alt": "Six radar scenes from SARDet-100K: a ship at sea, a harbour, an airport, parked vehicles, a near-empty sea, and a dense city.",
     "caption": "The five parts were cut from this archive with no labels: by how much of each scene the brightness rule marks as bright structure (the structure-rich half against the emptier half), by source collection (land: airports, cities, car parks, tank farms; sea: ships on water), and at random (the size check). Of these six: the ship at sea, the harbour and the near-empty sea belong to the sea collections, the airport, the parked vehicles and the city to the land collections; the near-empty sea scene is the kind of picture the explanation blamed (the emptier half); the dense city and the airport are the kind it favored (the structure-rich half). Training on only the favored kind did not help.",
     "width_hint": "full",
     "bytes": 231805,
     "datasets": "Pictures from: SARDet-100K (the scene archive used for self-supervised training)"
    },
    {
     "type": "figure",
     "src": "story/img/windows_vs_regions.jpg",
     "alt": "An airport scene with six random square windows drawn on it, several over empty tarmac.",
     "caption": "A random window on empty tarmac is what 'an empty view' means.",
     "width_hint": "small",
     "crop": {
      "x": 0.015,
      "y": 0.072,
      "w": 0.478,
      "h": 0.774
     },
     "bytes": 115786,
     "datasets": "Picture from: SARDet-100K (one airport scene)"
    },
    {
     "type": "text",
     "beat": "expected",
     "html": "<p>We expected exactly the pattern just described, and we had written that prediction down before running anything: this chapter puts our own explanation on trial. We trained plain DINO on five fixed parts of the archive, the structure-rich half, the emptier half, a random half as a size check, the land collections and the sea collections, each for the same number of training steps as the whole archive, three repetitions each, fine-tuned and tested exactly as before.</p>"
    },
    {
     "type": "text",
     "beat": "saw",
     "html": "<p>Nothing moved up. The six piles, whole archive included, span 2.2 points at 1 % labels, from 15.6 to 17.8; the gap the prediction had to explain was 4.8 points, and our runs were precise enough to detect about half of it at 1 % and a third of it at 3 %. Every part is below the ImageNet start at 1 % on every repetition; none rises above it at 3 %; at 10 % everything sits within half a point of it. The emptier half is about two points worse than a random half of the same size, so empty views do cost something. But the cleanest half gains nothing over a random half and stays 3.9 points below the start, and land is no better than sea.</p>"
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "atrnet_acc",
     "title": "ATRNet-STAR chip test: accuracy on the official test set (40 types, %), plain DINO on parts of SARDet-100K",
     "metric_label": "accuracy on the official test set, %",
     "group_by_pool": true,
     "rows": [
      {
       "label": "no self-supervised training",
       "method_id": "a0",
       "colour_role": "start",
       "pool": "no pile",
       "values": [
        20.7,
        43.4,
        71.7
       ]
      },
      {
       "label": "plain DINO, the whole archive",
       "method_id": "xa_dino",
       "colour_role": "plain",
       "pool": "whole SARDet-100K (94,034 scenes)",
       "values": [
        17.8,
        41.8,
        72.3
       ]
      },
      {
       "label": "plain DINO, the structure-rich half",
       "method_id": "xa_dino_dense",
       "colour_role": "plain",
       "pool": "structure-rich half (47,017 scenes)",
       "values": [
        16.9,
        42.3,
        72.0
       ]
      },
      {
       "label": "plain DINO, the emptier half",
       "method_id": "xa_dino_sparse",
       "colour_role": "plain",
       "pool": "emptier half (47,017 scenes)",
       "values": [
        15.6,
        40.3,
        72.2
       ]
      },
      {
       "label": "plain DINO, a random half",
       "method_id": "xa_dino_random",
       "colour_role": "plain",
       "pool": "random half (47,017 scenes)",
       "values": [
        17.4,
        42.9,
        72.1
       ]
      },
      {
       "label": "plain DINO, the land collections",
       "method_id": "xa_dino_land",
       "colour_role": "plain",
       "pool": "land collections (57,036 scenes)",
       "values": [
        15.8,
        40.6,
        72.1
       ]
      },
      {
       "label": "plain DINO, the sea collections",
       "method_id": "xa_dino_sea",
       "colour_role": "plain",
       "pool": "sea collections (36,998 scenes)",
       "values": [
        16.4,
        42.5,
        72.0
       ]
      },
      {
       "label": "plain DINO on the FAIR-CSAR tiles (chapter 19): the point the explanation had to reach",
       "method_id": "xf_dino",
       "colour_role": "contrast",
       "pool": "FAIR-CSAR tiles (19,036 tiles; 500 passes, steps matched)",
       "faded": true,
       "values": [
        22.6,
        47.5,
        74.2
       ]
      },
      {
       "label": "object-window training on the whole SARDet-100K (chapter 11): what changing the views did",
       "method_id": "xa_ro",
       "colour_role": "contrast",
       "pool": "whole SARDet-100K (94,034 scenes)",
       "faded": true,
       "values": [
        27.2,
        49.0,
        73.7
       ]
      }
     ],
     "reference": {
      "label": "no self-supervised training",
      "method_id": "a0"
     },
     "second_reference": {
      "label": "plain DINO on the whole archive",
      "method_id": "xa_dino",
      "style": "dotted"
     },
     "pairs": [
      {
       "a": "xa_dino_dense",
       "b": "a0",
       "label": "the structure-rich half minus no self-supervised training",
       "expected_sign": "negative",
       "note": "1 %: -3.6 / -3.0 / -5.0 (below on every repetition); 3 %: -0.4 / -0.2 / -2.9; 10 %: +0.7 / +0.1 / -0.1"
      },
      {
       "a": "xa_dino_sparse",
       "b": "a0",
       "label": "the emptier half minus no self-supervised training",
       "expected_sign": "negative",
       "note": "1 %: -5.9 / -6.0 / -3.6; 3 %: -2.9 / -2.1 / -4.5 (below on every repetition at both); 10 %: +1.2 / +0.3 / -0.2"
      },
      {
       "a": "xa_dino_random",
       "b": "a0",
       "label": "a random half minus no self-supervised training",
       "expected_sign": "negative",
       "note": "1 %: -3.7 / -3.7 / -2.6; 3 %: -0.6 / +0.2 / -1.2; 10 %: 0.0 / +0.8 / +0.5"
      },
      {
       "a": "xa_dino_land",
       "b": "a0",
       "label": "the land collections minus no self-supervised training",
       "expected_sign": "negative",
       "note": "1 %: -5.0 / -4.5 / -5.4; 3 %: -1.9 / -0.8 / -5.8; 10 %: +0.9 / +0.5 / -0.3"
      },
      {
       "a": "xa_dino_sea",
       "b": "a0",
       "label": "the sea collections minus no self-supervised training",
       "expected_sign": "negative",
       "note": "1 %: -4.2 / -5.3 / -3.6; 3 %: -0.1 / +0.2 / -2.9; 10 %: +0.4 / +0.4 / 0.0. At 1 % all 15 comparisons of the five parts are below the start; they share the same three photo-start runs"
      },
      {
       "a": "xa_dino_dense",
       "b": "xa_dino_sparse",
       "label": "the structure-rich half minus the emptier half (two disjoint halves of equal size)",
       "expected_sign": "positive",
       "note": "1 %: +2.4 / +2.9 / -1.4 (not detected); 3 %: +2.5 / +1.9 / +1.6 (about 2 points on all three repetitions); 10 %: -0.5 / -0.2 / +0.1 (a tie)"
      },
      {
       "a": "xa_dino_random",
       "b": "xa_dino_sparse",
       "label": "a random half minus the emptier half",
       "expected_sign": "positive",
       "note": "+1.9 / +2.7 at 1 / 3 % on all three repetitions: the emptier half is worse than a random half"
      },
      {
       "a": "xa_dino_random",
       "b": "xa_dino_dense",
       "label": "a random half minus the structure-rich half",
       "expected_sign": "none",
       "note": "+0.6 / +0.7 at 1 / 3 %: a tie; the structure-rich half is not better than a random half"
      },
      {
       "a": "xa_dino_land",
       "b": "xa_dino_sea",
       "label": "the land collections minus the sea collections",
       "expected_sign": "none",
       "note": "1 %: -0.9 / +0.7 / -1.8 (a tie); 3 %: -1.8 / -1.0 / -2.9 (land below sea on all three); 10 %: +0.4 / +0.2 / -0.4: no sign of the predicted land advantage"
      },
      {
       "a": "xa_dino_random",
       "b": "xa_dino",
       "label": "a random half minus the whole archive",
       "expected_sign": "none",
       "note": "-0.3 / +1.1 / -0.1 (3 %: +0.8 / +1.4 / +1.1): within the code-path difference; halving the pile costs at most a point"
      },
      {
       "a": "xf_dino",
       "b": "xa_dino_land",
       "label": "plain DINO on the FAIR-CSAR tiles minus the land collections",
       "expected_sign": "positive",
       "note": "every repetition at every budget (+6.8 / +6.9 / +2.1): the part with tile-like view statistics is nowhere near the tiles"
      },
      {
       "a": "xf_dino",
       "b": "xa_dino",
       "label": "plain DINO on the FAIR-CSAR tiles minus the whole SARDet-100K",
       "expected_sign": "positive",
       "note": "every repetition at every budget (1 %: +5.3 / +4.6 / +4.5; means +4.8 / +5.6 / +1.9): the gap the explanation had to close"
      }
     ],
     "show_split_dots": true,
     "animate": "dots",
     "note": "Repetition values at 1 %: structure-rich half 17.2 / 17.8 / 15.7; emptier half 14.8 / 14.9 / 17.1; land collections at 3 %: 40.9 / 42.2 / 38.7. Sign counts are given per budget and never pooled across the 10 % ceiling, where every pile sits within half a point of the start. The whole-archive bar comes from the original DINO code, the five parts from our engine's plain mode; the two agree within about a point (chapter 14), so differences under a point against the whole-archive bar are not interpretable. The cleanest same-engine, same-size comparison is the structure-rich half minus the random half: -0.5 / -0.6 / -0.1. The FAIR-CSAR network (the point the explanation had to reach) had 500 passes and a 2,970-step warm-up; steps are matched to SARDet-100K (148,500 against 146,900), passes per picture and warm-up are not."
    },
    {
     "type": "chart",
     "kind": "diagnostic",
     "test": "diagnostic",
     "title": "A diagnostic, not a score: prediction against outcome",
     "metric_label": "top panel: share of training views, %; bottom panel: ATRNet-STAR chip accuracy at 1 % labels, %",
     "source": "RegionSSL/outputs/pool_hit_rate_sardet_*.json and pool_hit_rate_fair_tiles.json; SARDet_to_ATR/outputs/compare/cross_dataset.md",
     "rows": [],
     "reference": null,
     "scatter": {
      "x_panel": 0,
      "y_panel": 1,
      "predicted_line": "a falling line through the FAIR-CSAR tiles' point: fewer empty views, higher accuracy",
      "gap_bracket": {
       "label": "the gap the explanation had to close: +4.8",
       "from": 17.8,
       "to": 22.6
      },
      "largest_move": {
       "label": "the largest movement toward it: +1.1 (the random half at 3 %); +0.4 for the two parts the explanation favored",
       "value": 1.1
      }
     },
     "panels": [
      {
       "title": "Share of wide training views with no bright structure, %",
       "metric_label": "%",
       "x_labels": [
        "whole archive",
        "structure-rich half",
        "emptier half",
        "random half",
        "land collections",
        "sea collections",
        "FAIR-CSAR tiles"
       ],
       "rows": [
        {
         "label": "wide views with no bright structure",
         "method_id": "diag-c22-empty-wide",
         "colour_role": "plain",
         "values": [
          27.0,
          2.5,
          51.4,
          27.0,
          14.4,
          46.2,
          13.4
         ]
        },
        {
         "label": "small views with no bright structure",
         "method_id": "diag-c22-empty-small",
         "colour_role": "plain",
         "faded": true,
         "values": [
          42.3,
          11.0,
          73.5,
          42.3,
          27.0,
          65.6,
          19.8
         ]
        },
        {
         "label": "near-empty pictures",
         "method_id": "diag-c22-near-empty",
         "colour_role": "plain",
         "faded": true,
         "values": [
          9.5,
          0.0,
          19.0,
          9.4,
          4.3,
          17.5,
          7.3
         ]
        },
        {
         "label": "wide views holding an annotated object",
         "method_id": "diag-c22-object",
         "colour_role": "contrast",
         "faded": true,
         "values": [
          32,
          38,
          27,
          33,
          35,
          30,
          10
         ],
         "value_labels": [
          "32",
          "38",
          "27",
          "33",
          "35",
          "30",
          "10"
         ]
        }
       ]
      },
      {
       "title": "ATRNet-STAR chip accuracy at 1 % labels of plain DINO trained on each pile, %",
       "metric_label": "%",
       "reference": {
        "label": "ImageNet start",
        "value": 20.7
       },
       "x_labels": [
        "whole archive",
        "structure-rich half",
        "emptier half",
        "random half",
        "land collections",
        "sea collections",
        "FAIR-CSAR tiles"
       ],
       "rows": [
        {
         "label": "plain DINO, accuracy at 1 % labels",
         "method_id": "diag-c22-acc",
         "colour_role": "plain",
         "values": [
          17.8,
          16.9,
          15.6,
          17.4,
          15.8,
          16.4,
          22.6
         ]
        }
       ]
      }
     ],
     "note": "The prediction would be a falling line through the tiles' point; the archive's six points sit flat, all below the start. The parts differ in structure per view, not in objects per view (27 to 38 % of wide views hold an annotated object on every part; 10 % on the tiles).",
     "scale_note": "The top panel is a measurement of the piles; the bottom panel repeats the 1 % accuracies of the chart above so that prediction and outcome sit together, one named case per bar."
    },
    {
     "type": "text",
     "beat": "means",
     "html": "<p>The share of empty views is at most a minor part of the harm. Whatever makes this archive a poor teacher for plain DINO is present in each of the five large parts we tried. One property every part keeps and FAIR-CSAR lacks: three quarters of its pictures are 256-pixel images stretched to 512 before the views are cut. Untested, and next in line. The constructive side is sharper than ever: on this same archive, object-window training reaches 27.2 / 49.0 / 73.7. Changing where the views are cut inside each picture did what none of five re-selections of which pictures to use did. That is where the story stands. Here is what we know, how sure we are, and what comes next.</p>"
    },
    {
     "type": "callout",
     "tone": "scope",
     "html": "<p><span class='dot gray'></span> Gray badge: the archive-level cause stays open. The green dot is for the test itself, which nobody had run, and for the sentence it allows: curating the archive does not repair the harm; cutting the views does.</p>"
    },
    {
     "type": "finding",
     "finding_id": "archive-reselection-does-not-fix-plain-training"
    },
    {
     "type": "recap",
     "text": "five ways of choosing better scenes from SARDet-100K, same training steps, and none lifts plain DINO above the start at 1 %; the empty-views explanation accounts for a point or two of a five-point gap; cutting better views did what choosing better scenes could not; why this archive hurts is still open"
    }
   ]
  },
  {
   "id": "ch07-metadata",
   "number": 23,
   "title": "A side road: the sensor's own notes",
   "eyebrow": "A side road, 2026-11-10 (told last)",
   "question": "Could the sensor's own recording notes help the chips teach themselves even more?",
   "closing_question": "Where does all this leave us?",
   "colour": "yellow",
   "finding_id": "metadata-centred-side-result",
   "date": "2026-11-10",
   "blocks": [
    {
     "type": "text",
     "html": "<p>Plain DINO has a quiet weakness. To stop every picture getting the same description, it subtracts a running average of its own outputs, so each picture is pushed to be 'different from the average picture'. On these chips the cheapest way to be different is the recording condition: which scene type, which radar band, how steep the look-down angle, and from which side the vehicle was seen (the viewing direction, kept in sectors). A small network learns the condition before it learns the vehicle.</p>"
    },
    {
     "type": "text",
     "beat": "expected",
     "html": "<p>If the average is kept separately for each of 432 recording conditions, read from the sensor's own record (its metadata: the notes a sensor writes down about each recording, such as the band and the angles) and never from a class label, being unusual for your condition no longer counts, and only the vehicle is left to explain. A fair test needs a control: the same number of groups, but with chips assigned to groups at random. If that scrambled version gains too, the gain was never about the physics.</p>"
    },
    {
     "type": "table",
     "caption": "One running average against 432: the only thing that changes",
     "columns": [
      "",
      "plain DINO",
      "the metadata-grouped variant"
     ],
     "rows": [
      [
       "running averages kept",
       "one, over all chips",
       "432, one per recording condition (scene type, radar band, look-down angle, viewing-angle sector)"
      ],
      [
       "what counts as 'unusual'",
       "different from the average chip, so the recording condition is the cheapest way to stand out",
       "different from the average chip of the same condition, so only the vehicle is left to explain"
      ],
      [
       "what it reads",
       "pixels only",
       "pixels plus four fields of the sensor's record; never a class label"
      ]
     ]
    },
    {
     "type": "text",
     "beat": "saw",
     "html": "<p>The grouped version reaches 40.8 % at 1 % labels against 35.1 % for plain DINO, ahead on every repetition at every budget. The scrambled control sits at 34.8, where plain training sits. A version using only the three fields a sensor always logs, dropping the viewing direction, also gives nothing (34.7). The viewing direction is doing the work, and that is information an unlabeled chip in the field may not carry. On SARDet-100K, where no clean condition exists, the same trick does nothing for detection: within about half a point of the start, as does its scrambled twin.</p>"
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "atrnet_acc",
     "title": "ATRNet-STAR chip test: accuracy on the official test set (40 types, %), unlabeled pile = the ATRNet-STAR chips",
     "metric_label": "accuracy on the official test set, %",
     "rows": [
      {
       "label": "plain DINO on the chips",
       "method_id": "a1",
       "colour_role": "plain",
       "values": [
        35.1,
        55.9,
        77.6
       ]
      },
      {
       "label": "the metadata-grouped variant",
       "method_id": "p4",
       "colour_role": "method",
       "values": [
        40.8,
        60.1,
        78.6
       ]
      },
      {
       "label": "scrambled-condition control (one repetition)",
       "method_id": "p4perm",
       "colour_role": "control",
       "splits": [
        1
       ],
       "values": [
        34.8,
        56.3,
        77.4
       ]
      },
      {
       "label": "three-field variant (one repetition)",
       "method_id": "p4d",
       "colour_role": "control",
       "splits": [
        1
       ],
       "values": [
        34.7,
        56.0,
        76.8
       ]
      },
      {
       "label": "no self-supervised training",
       "method_id": "a0",
       "colour_role": "start",
       "faded": true,
       "values": [
        20.7,
        43.4,
        71.7
       ]
      }
     ],
     "reference": {
      "label": "plain DINO on the chips (the method this variant is compared with)",
      "method_id": "a1"
     },
     "second_reference": {
      "label": "no self-supervised training",
      "method_id": "a0",
      "style": "faint"
     },
     "pairs": [
      {
       "a": "p4",
       "b": "a1",
       "label": "the metadata-grouped variant minus plain DINO",
       "expected_sign": "positive",
       "note": "every repetition at every budget (1 %: +4.2 / +6.4 / +6.3; 3 %: +3.3 / +5.5 / +3.7; 10 %: +0.5 / +1.2 / +1.3; means +5.6 / +4.2 / +1.0)"
      },
      {
       "a": "p4perm",
       "b": "a1",
       "label": "scrambled-condition control minus plain DINO",
       "expected_sign": "none",
       "note": "one repetition only (-0.3 / 0.0 / -0.5)"
      },
      {
       "a": "p4d",
       "b": "a1",
       "label": "three-field variant minus plain DINO",
       "expected_sign": "none",
       "note": "one repetition only (-0.4 / -0.4 / -1.1)"
      }
     ],
     "animate": "dots",
     "note": "The two controls exist on repetition 1 only. Repetition values of the variant at 1 %: 39.3 / 41.0 / 41.9."
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "sardet_map",
     "title": "SARDet-100K detection test: mAP in points (6 classes, official test set), the same idea on SARDet-100K",
     "metric_label": "mAP on the official test set, points",
     "rows": [
      {
       "label": "no self-supervised training",
       "method_id": "d_base",
       "colour_role": "start",
       "values": [
        15.7,
        21.3,
        28.5
       ]
      },
      {
       "label": "the metadata-grouped variant, grouped by source collection and polarization",
       "method_id": "d_cond",
       "colour_role": "method",
       "values": [
        15.9,
        21.6,
        28.3
       ]
      },
      {
       "label": "its scrambled twin",
       "method_id": "d_condp",
       "colour_role": "control",
       "values": [
        16.3,
        21.7,
        28.3
       ]
      }
     ],
     "reference": {
      "label": "no self-supervised training",
      "method_id": "d_base"
     },
     "pairs": [
      {
       "a": "d_cond",
       "b": "d_base",
       "label": "the metadata-grouped variant minus no self-supervised training",
       "expected_sign": "none",
       "note": "+0.2 / +0.3 / -0.3; ahead on five of nine comparisons, two of them within 0.05 of zero (1 %: +0.6 / -0.0 / +0.0)"
      },
      {
       "a": "d_condp",
       "b": "d_base",
       "label": "its scrambled twin minus no self-supervised training",
       "expected_sign": "none",
       "note": "+0.6 / +0.4 / -0.2; ahead on seven of nine comparisons"
      }
     ],
     "animate": "dots",
     "note": "A different ruler: detection points, not chip accuracy. Neither the variant nor its scrambled twin moves more than a point from the start."
    },
    {
     "type": "text",
     "beat": "means",
     "html": "<p>A real effect, carried by one field, parked as a side result. Now the hard question. Nobody has 65,000 unlabeled chips of exactly the vehicles they care about. What exists are big archives of whole scenes. Would those work?</p>"
    },
    {
     "type": "finding",
     "finding_id": "metadata-centred-side-result"
    },
    {
     "type": "recap",
     "text": "a metadata trick adds +5.6 more on the chips but needs the viewing angle, so it is parked"
    }
   ]
  },
  {
   "id": "ch23-stand",
   "number": 24,
   "title": "Where we stand",
   "eyebrow": "The whole story",
   "question": "Where does all this leave us?",
   "closing_question": null,
   "colour": null,
   "finding_id": null,
   "date": "2026-11-27",
   "blocks": [
    {
     "type": "text",
     "html": "<p>Here is the whole story in one breath. A small network can teach itself from unlabeled radar chips of the right kind; that was known, and it is our floor. On a big archive of whole scenes it can get worse than if we had done nothing, and whether it gets worse depends on which archive you use, not on how many pictures you have or which part of the archive you pick. The one diagnostic we have is where the network looks: whole-scene practice moves its attention onto the background. The fix is not a bigger helper model and not a cleaner archive: it is to cut the practice views around the bright blobs in each scene and throw the whole-scene views away. From both archives that gives the best cross-dataset result, and random windows of the same sizes show that placement, not just size, carries most of it on the ATRNet-STAR chips; on the FAIR-CSAR chips most of the repair comes from using small windows at all. Three very different ways of finding those blobs give the same answer, so the cheapest one is enough. The trick does nothing when the unlabeled pictures are already chips, and nothing extra for finding objects inside the archive itself, where windows of the right size help regardless of where they sit (chapters 15 and 13).</p><p>What stays open is the one thing we should admit: we do not know which property of SARDet-100K hurts plain practice. Our best guess, empty water, did not survive its test. The leading remaining candidate, untested, is that three quarters of its pictures are 256-pixel images stretched to 512.</p><p>The published paper closest to ours (DINOSAR, November 2026) owns the sentence 'choose radar self-supervised views by picture content instead of at random, and it beats random crops'. We cite it as confirmation at scale, not as a rival; what is ours is the controls, the scenes-only piles, the dropped whole-scene views, the small network and the negative cases. No published paper contradicts any of the findings; several predict them.</p>"
    },
    {
     "type": "figure",
     "src": "story/img/atrnet_chips.jpg",
     "alt": "A radar chip of a 17-meter semi-trailer truck.",
     "caption": "The test we care about: a vehicle chip.",
     "width_hint": "thumb",
     "crop": {
      "x": 0.754,
      "y": 0.532,
      "w": 0.23,
      "h": 0.361
     },
     "bytes": 178450,
     "datasets": "Pictures from: ATRNet-STAR (the vehicle-chip dataset; the test set for the chip-transfer results)"
    },
    {
     "type": "figure",
     "src": "story/img/windows_vs_regions.jpg",
     "alt": "An airport scene with green boxes around the bright blobs found by the brightness rule.",
     "caption": "The fix: windows cut around label-free bright blobs.",
     "width_hint": "thumb",
     "crop": {
      "x": 0.507,
      "y": 0.072,
      "w": 0.478,
      "h": 0.774
     },
     "bytes": 115786,
     "datasets": "Picture from: SARDet-100K (one airport scene)"
    },
    {
     "type": "figure",
     "src": "story/img/fair_tiles.jpg",
     "alt": "A city tile from FAIR-CSAR, full of bright structure.",
     "caption": "The archive that behaved differently: a one-meter tile from FAIR-CSAR.",
     "width_hint": "thumb",
     "crop": {
      "x": 0.751,
      "y": 0.11,
      "w": 0.236,
      "h": 0.73
     },
     "bytes": 238408,
     "datasets": "Pictures from: FAIR-CSAR (the second scene archive, and the source of the harder chip test)"
    },
    {
     "type": "chart",
     "kind": "bars",
     "test": "atrnet_acc",
     "title": "One test, one scale, 1 % labels: the puzzle, the twist, the fix from both archives, and how far practice on the target's own chips still sits above everything",
     "metric_label": "accuracy on the official test set, %",
     "budgets": [
      "1pct"
     ],
     "group_by_pool": false,
     "rows": [
      {
       "label": "no self-supervised training",
       "method_id": "a0",
       "colour_role": "start",
       "pool": "no pile",
       "values": [
        20.7,
        null,
        null
       ]
      },
      {
       "label": "plain DINO",
       "method_id": "xa_dino",
       "colour_role": "plain",
       "pool": "SARDet-100K",
       "values": [
        17.8,
        null,
        null
       ]
      },
      {
       "label": "plain DINO",
       "method_id": "xf_dino",
       "colour_role": "plain",
       "pool": "FAIR-CSAR tiles (500 passes, steps matched)",
       "values": [
        22.6,
        null,
        null
       ]
      },
      {
       "label": "object-window training",
       "method_id": "xa_ro",
       "colour_role": "method",
       "pool": "SARDet-100K",
       "values": [
        27.2,
        null,
        null
       ]
      },
      {
       "label": "object-window training",
       "method_id": "xf_ro",
       "colour_role": "method",
       "pool": "FAIR-CSAR tiles (500 passes, steps matched)",
       "values": [
        26.8,
        null,
        null
       ]
      },
      {
       "label": "SARMAE finder",
       "method_id": "xa_rot",
       "colour_role": "method",
       "variant": "SARMAE finder",
       "pool": "SARDet-100K",
       "values": [
        25.3,
        null,
        null
       ]
      },
      {
       "label": "DINOSAR content-map finder",
       "method_id": "xa_rog",
       "colour_role": "method",
       "variant": "DINOSAR content-map finder",
       "pool": "SARDet-100K",
       "values": [
        26.6,
        null,
        null
       ]
      },
      {
       "label": "same-dataset plain DINO on the ATRNet-STAR chips",
       "method_id": "xi_dino",
       "colour_role": "contrast",
       "pool": "ATRNet-STAR chips",
       "values": [
        34.0,
        null,
        null
       ]
      }
     ],
     "reference": {
      "label": "no self-supervised training",
      "method_id": "a0"
     },
     "animate": "grow",
     "note": "Bars in story order, with the pile each network practiced on written under its name. Every bar is on the same ruler: the ATRNet-STAR chip test at 1 % labels. The FAIR-CSAR networks had 500 passes and a 2,970-step warm-up; steps are matched to SARDet-100K (148,500 against 146,900), passes per picture and warm-up are not."
    },
    {
     "type": "map",
     "show_legend": true,
     "recoloured": true,
     "pools": [
      {
       "id": "pool_atr",
       "label": "the ATRNet-STAR chips (65,387 unlabeled 128-pixel chips)",
       "thumb": "story/img/atrnet_chips.jpg"
      },
      {
       "id": "pool_sardet",
       "label": "SARDet-100K (94,034 scenes, nine collections, 0.1 to 25 m per pixel)",
       "thumb": "story/img/sardet_scenes.jpg"
      },
      {
       "id": "pool_fair",
       "label": "FAIR-CSAR (19,036 tiles, one satellite, 1 m per pixel)",
       "thumb": "story/img/fair_tiles.jpg"
      }
     ],
     "techniques": [
      {
       "id": "t_none",
       "label": "no self-supervised training (the ImageNet start)",
       "chapter_ids": [
        "ch06-own-chips",
        "ch08-archive-loss",
        "ch14-detection",
        "ch17-easy-chips",
        "ch18-hard-chips",
        "ch20-second-archive"
       ]
      },
      {
       "id": "t_dino",
       "label": "plain DINO",
       "chapter_ids": [
        "ch06-own-chips",
        "ch08-archive-loss",
        "ch13-chip-pool",
        "ch14-detection",
        "ch17-easy-chips",
        "ch18-hard-chips",
        "ch19-repeats",
        "ch20-second-archive",
        "ch22-reselect"
       ]
      },
      {
       "id": "t_lejepa",
       "label": "LeJEPA",
       "chapter_ids": [
        "ch06-own-chips",
        "ch08-archive-loss",
        "ch14-detection",
        "ch17-easy-chips"
       ]
      },
      {
       "id": "t_spark",
       "label": "SparK",
       "chapter_ids": [
        "ch06-own-chips",
        "ch08-archive-loss",
        "ch10-exception",
        "ch14-detection",
        "ch17-easy-chips"
       ]
      },
      {
       "id": "t_meta",
       "label": "the variant steered by the sensor's own recording notes (its metadata; ATRNet-STAR chips only)",
       "chapter_ids": [
        "ch07-metadata"
       ]
      },
      {
       "id": "t_object",
       "label": "object-window training and its random-place control",
       "chapter_ids": [
        "ch11-object-windows",
        "ch13-chip-pool",
        "ch14-detection",
        "ch17-easy-chips",
        "ch18-hard-chips",
        "ch19-repeats",
        "ch20-second-archive",
        "ch21-content-map"
       ]
      },
      {
       "id": "t_scene_object",
       "label": "whole-scene views plus object windows and its control",
       "chapter_ids": [
        "ch12-scene-views",
        "ch13-chip-pool",
        "ch14-detection",
        "ch17-easy-chips"
       ]
      },
      {
       "id": "t_fixed",
       "label": "fixed-size windows (32 to 512 pixels)",
       "chapter_ids": [
        "ch15-size"
       ]
      },
      {
       "id": "t_bigmodel",
       "label": "the SARMAE finder and its control",
       "chapter_ids": [
        "ch16-big-model",
        "ch18-hard-chips",
        "ch20-second-archive"
       ]
      },
      {
       "id": "t_contentmap",
       "label": "the DINOSAR content-map finder and its control",
       "chapter_ids": [
        "ch21-content-map"
       ]
      },
      {
       "id": "t_parts",
       "label": "plain DINO on five parts of SARDet-100K",
       "chapter_ids": [
        "ch22-reselect"
       ]
      }
     ],
     "tests": [
      {
       "id": "test_atrnet",
       "test_id": "atrnet_acc",
       "label": "ATRNet-STAR chip test (ATRNet-STAR, 40 types, accuracy %)"
      },
      {
       "id": "test_det",
       "test_id": "sardet_map",
       "label": "SARDet-100K detection test (SARDet-100K, mAP points)"
      },
      {
       "id": "test_schips",
       "test_id": "sardet_chip_mpc",
       "label": "SARDet-100K chip test (SARDet-100K chips, 6 classes, mean per-class accuracy %)"
      },
      {
       "id": "test_fchips",
       "test_id": "fair_chip_mpc",
       "label": "FAIR-CSAR chip test (FAIR-CSAR chips, 22 classes, mean per-class accuracy %)"
      }
     ],
     "routes": [
      {
       "from": "pool_atr",
       "to": "test_atrnet",
       "chapter_numbers": [
        6,
        7,
        13
       ],
       "label": "chips in, chips out"
      },
      {
       "from": "pool_sardet",
       "to": "test_atrnet",
       "chapter_numbers": [
        8,
        9,
        10,
        11,
        12,
        15,
        16,
        21,
        22
       ],
       "label": "scenes in, another dataset's chips out: the puzzle's route"
      },
      {
       "from": "pool_sardet",
       "to": "test_det",
       "chapter_numbers": [
        10,
        14,
        15,
        16
       ],
       "label": "the archive's own detection job"
      },
      {
       "from": "pool_sardet",
       "to": "test_schips",
       "chapter_numbers": [
        17
       ],
       "label": "the archive's own chips"
      },
      {
       "from": "pool_sardet",
       "to": "test_fchips",
       "chapter_numbers": [
        19
       ],
       "label": "scenes in, the FAIR-CSAR chips out"
      },
      {
       "from": "pool_fair",
       "to": "test_fchips",
       "chapter_numbers": [
        18,
        21
       ],
       "label": "the second archive on its own chips"
      },
      {
       "from": "pool_fair",
       "to": "test_atrnet",
       "chapter_numbers": [
        20,
        21
       ],
       "label": "the second archive on the ATRNet-STAR chips"
      },
      {
       "from": "pool_fair",
       "to": "test_schips",
       "chapter_numbers": [
        20
       ],
       "label": "no difference found; mentioned only",
       "faint": true
      }
     ],
     "rules": [
      "one test per chart",
      "every comparison is between two things that differ in exactly one way, on the same test and the same repetition",
      "a control is compared with its own method",
      "a new method is compared with plain DINO on the same pile and the same test",
      "every self-supervised network with the ImageNet start on the same test",
      "every comparison on the same repetition first, then averaged"
     ],
     "diagnostics_note": "The same map, now colored: every route carries one dot per chapter that traveled it, in that chapter's color; the line of dots under the map is every result chapter in page order; click any dot to jump back."
    },
    {
     "type": "text",
     "html": "<p>Below, every finding by color, then the limits we would tell a reviewer before being asked, then what comes next. Click any finding to reopen its chapter.</p>"
    },
    {
     "type": "text",
     "html": "<p><b>New results nobody has published.</b></p><p><span class='dot green'></span> Training on a scenes-only radar archive can leave a strong self-supervised recipe below the plain ImageNet start on another dataset's object chips (<a href='#scene-archive-training-hurts-on-sardet'>chapter 8</a>), and the same from this archive on a second chip test (<a href='#sardet-to-fair-repeats-the-pattern'>chapter 18</a>). Scope: this archive, two of three recipes; cause open.</p><p><span class='dot green'></span> The archive decides whether plain scene training helps or hurts: SARDet-100K hurts, FAIR-CSAR helps, on the same target chips; object-window training is best from both and beats random placement on all 18 comparisons on the ATRNet-STAR chips (<a href='#second-archive-fair-to-atrnet'>chapter 19</a>).</p><p><span class='dot green'></span> Object windows do nothing on a pile that is already chips: the boundary of the method (<a href='#object-windows-do-not-help-on-chip-pool'>chapter 14</a>).</p><p><span class='dot green'></span> A frozen radar foundation model used only to pick window locations is no better than the cheap brightness rule (<a href='#foundation-model-finder-ties-the-rule'>chapter 20</a>), and so is the published content map (<a href='#content-map-finder-ties-the-rule'>chapter 21</a>, green badge): placement matters, the pointer's precision does not, across the range we tested.</p><p><span class='dot green'></span> None of five content-based re-selections of SARDet-100K repairs the harm; the 'empty views' explanation accounts for at most a point or two of a five-point gap; where the views are cut does what which pictures are chosen did not (<a href='#archive-reselection-does-not-fix-plain-training'>chapter 22</a>; could also be read as gray, a check).</p><p><span class='dot green'></span> Green badges inside yellow findings: the size-matched random-place control and a chip test on another dataset as the final measure (chapter 11); the three-way view comparison with matching attention maps (chapter 12); placement matters for chip transfer but not for same-dataset detection (chapter 15); size and placement varied separately (chapter 13); the view policy moves the attention, measured in numbers (chapter 9); the finder tie repeated on the FAIR-CSAR chips (chapter 17); the three-finder tie with matched controls (chapter 21).</p>"
    },
    {
     "type": "text",
     "html": "<p><b>Others got part of the way; the panel says what we add.</b></p><p><span class='dot yellow'></span> Object-window training itself: choosing views by content was published first by DINOSAR; the controls, the dropped scene views, the compact network and the negative cases are ours (<a href='#object-window-training-fixes-transfer'>chapter 11</a>).</p><p><span class='dot yellow'></span> Keeping the whole-scene views loses about two thirds of the gain where labels are scarcest (<a href='#keeping-scene-views-loses-the-gain'>chapter 12</a>).</p><p><span class='dot yellow'></span> Where the network looks, as a function of the practice views (<a href='#where-the-network-looks'>chapter 9</a>).</p><p><span class='dot yellow'></span> The SparK exception: the ranking flip is ours; its reason is unexplained (<a href='#masked-image-method-is-the-exception'>chapter 10</a>; gray badge).</p><p><span class='dot yellow'></span> Detection inside the same archive gains about 1.5 points from small windows, and random windows gain the same (<a href='#detection-small-windows-help-placement-does-not'>chapter 15</a>).</p><p><span class='dot yellow'></span> The window-size curve is known; its separation from placement is ours (<a href='#window-size-sweep'>chapter 13</a>).</p><p><span class='dot yellow'></span> On the FAIR-CSAR chip test, practice on the dataset's own scenes helps once trained long enough; first chip-classification numbers for that dataset (<a href='#own-scenes-help-on-fair-csar'>chapter 17</a>).</p><p><span class='dot yellow'></span> The DINOSAR content-map finder as such is DINOSAR's (<a href='#content-map-finder-ties-the-rule'>chapter 21</a>).</p><p><span class='dot yellow'></span> The sensor's own notes (<a href='#metadata-centred-side-result'>chapter 23</a>; provisional, not yet checked against the literature).</p>"
    },
    {
     "type": "text",
     "html": "<p><b>Shown before by others; our support.</b></p><p><span class='dot red'></span> Self-supervised training on the target's own unlabeled chips helps a lot with few labels (<a href='#ssl-on-own-chips-helps'>chapter 7</a>).</p><p><span class='dot red'></span> Red badges inside other chapters: self-supervised features spread over background (chapter 9); self-supervised training on this archive helps its own detection by up to about a point (chapter 15); a best crop size around a quarter of the picture (chapter 13); same-dataset self-supervised training helps (chapter 17); a brightness-change content map as a view chooser (chapter 21).</p>"
    },
    {
     "type": "text",
     "html": "<p><b>Checks and dead ends; no claim.</b></p><p><span class='dot gray'></span> The SARDet-100K chip test cut from SARDet-100K's own boxes is saturated and carries no signal (<a href='#sardet-own-chips-too-easy'>chapter 16</a>).</p><p><span class='dot gray'></span> Why SparK survives scene practice (chapter 10).</p><p><span class='dot gray'></span> The 'too many empty views' mechanism (chapter 19), tested in chapter 22 and not supported.</p><p><span class='dot gray'></span> On the detection archive the metadata-grouped variant equals its scrambled control (chapter 23).</p><p><span class='dot gray'></span> The archive-level cause (chapter 22): open.</p>"
    },
    {
     "type": "text",
     "html": "<p><b>The honest limits, the ones we would tell a reviewer before being asked.</b></p><p><b>1.</b> One network design (about 2.2 million adjustable numbers in the picture-reading part; about 3.5 million with the discarded photo-classification head). Whether the effects survive a larger network is unknown; small-model studies predict they would shrink.</p><p><b>2.</b> Three repetitions per budget, each with its own self-supervised seed and labeled draw but a fixed fine-tune seed; how much a different random seed alone changes a result is not measured separately. Repetition-to-repetition noise is about one point; between differently trained networks about two points (three random-place controls that differ only in window sizes spread 2.5 points on the ATRNet-STAR chips and 3.8 on the FAIR-CSAR chips); no formal statistical tests for differences under two points; on the FAIR-CSAR chips the placement gain depends on which control is subtracted.</p><p><b>3.</b> The FAIR-CSAR networks had 500 passes over 19,036 tiles, the SARDet-100K networks 100 passes over 94,034 scenes; the number of training steps is matched (148,500 against 146,900) but repetitions per picture are not, and the FAIR-CSAR warm-up (the opening stretch of training during which the step size is slowly raised) was shorter (2,970 against 14,690 steps); the archive-part runs had 165 to 254 passes.</p><p><b>4.</b> DINOSAR (Tang et al., accepted 4 November 2026) published content-aware view selection for radar self-supervised training first, on 7 million tiles with a large transformer; our contribution is the controls, the scenes-only piles, the dropped whole-scene views, the compact network and the negative cases. We ran their map, not their recipe.</p><p><b>5.</b> The negative transfer holds for SARDet-100K, not for FAIR-CSAR, and its cause is open: the empty-view share is at most a minor part; the candidates are the nine collections' sensors and resolutions from 0.1 m to 25 m (weakened, because the land-only part at 1 to 3 m still hurts), the 78 % of the archive's pictures that are smaller than 512 pixels (76 % at 256 pixels) and are stretched to 512 while every tile is native, and the mixture of collections itself.</p><p><b>6.</b> The archive-part test used one self-supervised method (plain DINO); SparK transfers positively from the same archive, which is unexplained, so 'the archive decides' is a statement about DINO-style whole-scene training.</p><p><b>7.</b> Only plain DINO was given the object-window recipe; LeJEPA and SparK were not.</p><p><b>8.</b> The whole-archive reference and the archive parts come from two code paths that agree within about a point, so sub-point differences between them are not interpretable.</p><p><b>9.</b> The share of the gain that placement explains differs between the ATRNet-STAR chips (two thirds) and the FAIR-CSAR chips (a smaller, noisier share); unexplained.</p><p><b>10.</b> The where-the-network-looks maps have peak-in-box percentages but no background-only control and no significance test; a reviewer will not accept pictures alone.</p><p><b>11.</b> No large radar foundation model has been fine-tuned under our 1 / 3 / 10 % protocol, so our 35 % at 1 % labels cannot be placed next to published results; the number of adjustable numbers and the time one picture takes on an ordinary processor are still to be measured.</p><p><b>12.</b> ATRNet-STAR training chips sit inside the self-supervised piles of several published foundation models; ours exclude the test chips; the paper must state both. The vehicle benchmark's own division into training and test is per picture, so test chips have near-copies in training, which inflates every method equally.</p><p><b>13.</b> No random-start-then-self-supervised control, so nothing is claimed about the photo start itself.</p><p><b>14.</b> In the window-size sweep, window size and magnification are bundled; the 32-pixel windows did not reproduce the random-place control; detection for the sweep and for the SARMAE finder is on one repetition; detection with the DINOSAR content-map finder was not run.</p><p><b>15.</b> The SARDet-100K chip test carries no signal; the FAIR-CSAR chip test has no external comparator yet and needs one published-style number.</p><p><b>16.</b> The metadata-grouped variant needs the sensor's recording notes (metadata) and was not checked against the literature; on the detection archive it equals its scrambled control.</p><p><b>17.</b> The two newest findings (chapters 21 and 22) landed on 2026-11-27 and have not yet been through the literature check.</p><p><b>18.</b> Everything that goes into the paper is to be re-run under one controlled protocol once the story is fixed.</p>"
    },
    {
     "type": "text",
     "html": "<p><b>What is next, in order of cost.</b></p><p>No more finder runs: the finder question is closed.</p><p>The archive-level cause, cheapest first: plain DINO on one clean single-collection pile at native size and resolution (SAR-AIRcraft: Gaofen-3, 1 m, native 512-pixel pictures, 13,581 scenes, which matches FAIR-CSAR on all three); then the tiles shrunk to 2 meters per pixel (already built) to test resolution; then the reverse direction (practice on the ATRNet-STAR chips, test on the two archives' chips). None is needed for the method claim.</p><p>For the paper: a second compact network design; one public radar foundation model fine-tuned under our protocol with parameter count and processor latency beside the compact network; significance across repetitions for the sub-two-point differences; a background-only control for the attention maps; one published-style number on the FAIR-CSAR chips; the related-work section around DINOSAR.</p><p>Optional: detection with the DINOSAR content-map finder (one repetition, about 6 graphics-card hours).</p>"
    },
    {
     "type": "callout",
     "tone": "numbers",
     "items": [
      {
       "value": "129",
       "label": "completed self-supervised training runs (99 on scene or tile piles, 30 on the ATRNet-STAR chip pile)"
      },
      {
       "value": "about 930",
       "label": "graphics-card hours of self-supervised training"
      },
      {
       "value": "762",
       "label": "completed fine-tunes, 138 hours (351 ATRNet-STAR chip classification, 114 detection, 171 easy-chip classification, 126 hard-chip classification)"
      }
     ],
     "footnote": "Nearly all on the university cluster's graphics cards (A100 model); counted from the run records on disk on 2026-11-27, quick test runs excluded. The status document of 2026-11-26 uses a narrower rule (87 self-supervised runs, 531 fine-tune results, about 640 graphics-card hours before the two newest studies, which added 27 runs and 135 results)."
    },
    {
     "type": "callout",
     "tone": "note",
     "html": "<p><b>What a reviewer asked for, and where it stands.</b> The DINOSAR content-map finder as a third option: done (chapter 21). A public foundation model under our protocol: not done. Matched steps between scene and object-window training: already the case (146,900 on SARDet-100K; 148,500 on the tiles). A random-start control: not done. Separate seeds and significance: not done. The archive asymmetry: partly done and open (chapters 19, 22). Whether the recipe helps the other two methods: not done. A larger network: not done. Testing on ATRNet-STAR chips recorded in a scene type never seen during training (the vehicle dataset's hardest official condition): not done. Fine-tuning with all the labels, not just 1 / 3 / 10 %: not done. A number for the attention maps with a background-only control: partly done. A published-style number on the FAIR-CSAR chips: not done.</p>"
    },
    {
     "type": "recap",
     "text": "Label-free practice on the ATRNet-STAR chips themselves helps a lot (known); a metadata trick adds more but needs the viewing angle (parked); practicing on SARDet-100K made two of three methods worse than the ImageNet start (new); the maps suggest why (random scene views pull attention onto background); SparK survived (its scene maps stay on the objects; why it survives is open); cutting the views around label-free bright blobs and dropping the scene views turns the loss into the best cross-dataset result, two thirds of it from placement; keeping the scene views loses about two thirds where labels are scarcest; on a pile that is already chips it does nothing; on same-archive detection small windows help but placement does not; size and placement are two separate levers; a large pretrained radar model as finder ties the cheap rule; the SARDet-100K chip test is saturated; on a FAIR-CSAR chip test practicing on the dataset's own tiles helps once trained long enough; the archive-trained plain network loses there too and object windows repair it (on the FAIR-CSAR chips most of the repair comes from using small windows at all); from a second archive plain training already helps, so the archive decides whether plain scene training helps or hurts, while object windows are best from both; a third finder ties the rule within about two points; and re-selecting SARDet-100K five ways never repairs plain training, while cutting better views does; why that archive hurts is still open"
    }
   ]
  }
 ],
 "findings": [
  {
   "id": "ssl-on-own-chips-helps",
   "chapter_id": "ch06-own-chips",
   "conclusion_ids": [
    "c01"
   ],
   "colour": "red",
   "badges": [
    {
     "claim": "Self-supervised training on a dataset's own unlabeled chips helps a lot when labels are scarce",
     "colour": "red",
     "note": "shown before on much larger networks"
    },
    {
     "claim": "The first numbers for a network this small on ATRNet-STAR, and the first 1 / 3 / 10 % label curves on radar chips (the field reports a handful of examples per class instead)",
     "colour": "yellow"
    }
   ],
   "plain_title": "Self-supervised training on the ATRNet-STAR chips themselves lifts the small network from 21 % to 35 % accuracy when only 1 % of the labels are available.",
   "one_line_why_colour": "Other groups had already shown that self-supervised training on unlabeled radar chips helps a lot when labels are scarce, with much larger networks; we repeat it with our small network and a 1 / 3 / 10 % label protocol, and it is the foundation for everything that follows.",
   "status": "established (3 repetitions)",
   "date": "2026-10-28 (repetition 1), 2026-11-01 (repetitions 2 and 3)",
   "datasets": {
    "ssl_pool": "ATRNet-STAR unlabeled chip pile: 65,387 ATRNet-STAR chips of 128 pixels, labels ignored; the official test chips are never in the pile",
    "finetune_set": "ATRNet-STAR labeled sets of 652 / 1,961 / 6,542 chips (1 / 3 / 10 %), three repetitions",
    "test_set": "ATRNet-STAR official test set, 29,284 chips, 40 classes"
   },
   "purpose": "Establish whether a network with 2.2 million adjustable numbers profits from self-supervised training at all, under the cleanest condition: the same kind of picture in and out. If nothing moves here, nothing else in the project is worth doing.",
   "compared": [
    {
     "a": "plain DINO on the chips",
     "b": "no self-supervised training",
     "why_fair": "same network, same starting weights, same labeled sets and repetitions, same fine-tune recipe; only the label-free stage is added"
    },
    {
     "a": "LeJEPA on the chips",
     "b": "no self-supervised training",
     "why_fair": "same as above"
    },
    {
     "a": "SparK on the chips",
     "b": "no self-supervised training",
     "why_fair": "same as above"
    }
   ],
   "results": [
    {
     "row": "no self-supervised training",
     "label": "",
     "method_id": "a0",
     "test": "atrnet_acc",
     "values": [
      20.7,
      43.4,
      71.7
     ],
     "metric": "accuracy, %",
     "splits": "1 %: 20.7 / 20.8 / 20.7"
    },
    {
     "row": "plain DINO on the chips",
     "label": "",
     "method_id": "a1",
     "test": "atrnet_acc",
     "values": [
      35.1,
      55.9,
      77.6
     ],
     "metric": "accuracy, %",
     "splits": "1 %: 35.1 / 34.7 / 35.6"
    },
    {
     "row": "LeJEPA on the chips",
     "label": "",
     "method_id": "a2",
     "test": "atrnet_acc",
     "values": [
      36.2,
      56.6,
      75.5
     ],
     "metric": "accuracy, %",
     "splits": "1 %: 36.1 / 36.0 / 36.6"
    },
    {
     "row": "SparK on the chips",
     "label": "",
     "method_id": "a3",
     "test": "atrnet_acc",
     "values": [
      24.7,
      50.3,
      74.6
     ],
     "metric": "accuracy, %",
     "splits": "1 %: 24.6 / 24.4 / 24.9"
    },
    {
     "row": "plain DINO",
     "label": "minus no self-supervised training",
     "test": "atrnet_acc",
     "values": [
      14.4,
      12.5,
      5.9
     ],
     "metric": "paired difference, points",
     "sign_count": "positive on all three repetitions at every budget (9 of 9 comparisons; the three budgets of one repetition share one self-supervised run, so these are comparisons, not independent trials)"
    },
    {
     "row": "LeJEPA",
     "label": "minus no self-supervised training",
     "test": "atrnet_acc",
     "values": [
      15.5,
      13.2,
      3.7
     ],
     "metric": "paired difference, points",
     "sign_count": "positive on all three repetitions at every budget (9 of 9)"
    },
    {
     "row": "SparK",
     "label": "minus no self-supervised training",
     "test": "atrnet_acc",
     "values": [
      3.9,
      6.9,
      2.8
     ],
     "metric": "paired difference, points",
     "sign_count": "positive on all three repetitions at every budget (9 of 9)"
    },
    {
     "row": "peak inside the vehicle box, plain DINO on the chips (repetition 1)",
     "label": "",
     "test": "diagnostic",
     "values": [
      87.4,
      null,
      null
     ],
     "metric": "peak in box, % of 2,000 test chips (one value)"
    },
    {
     "row": "peak inside the vehicle box, the ImageNet start",
     "label": "",
     "test": "diagnostic",
     "values": [
      47.4,
      null,
      null
     ],
     "metric": "peak in box, % of 2,000 test chips (one value)"
    }
   ],
   "per_split": "Every method is above the start on all three repetitions at all three budgets (9 of 9 comparisons each). DINO and LeJEPA swap places by about a point: the second method ahead at 1 % on all three repetitions, plain DINO ahead at 10 % on all three. SparK is last among the three everywhere. The repetition-to-repetition standard deviation on the test set is at most 1.1 points (the three values span at most 2.1 points).",
   "why": "Measured: with few labels the fine-tune has almost nothing to learn the radar look from, and the label-free stage has already learned it from 65,000 chips; the gain shrinks as labels increase (+14 at 1 %, about +6 at 10 %). Measured (chapter 9): plain DINO on these chips peaks inside the vehicle box on 87 % of test chips (one repetition; the second version of the recipe, chapter 14, 81 to 84 %), against 47 % for the start. Why SparK lags is not measured; a plausible, untested reason is that rebuilding masked patches of speckled pictures teaches smooth texture more than object shape (its reconstructions are smooth blurs with no speckle).",
   "concluded": "Self-supervised training works for this small network when the unlabeled pictures are the same kind of chips as the test: a very large gain at 1 % labels, a solid one at 10 %. Plain DINO is the fair reference for everything that follows. This is the baseline of the study, not its novelty.",
   "caveats": "One dataset. The official benchmark's division into training and test is random per image, so test chips have near-copies in training; this inflates every method equally. Equal passes are not equal compute (LeJEPA costs about 1.9 times plain DINO). The fine-tune seed is fixed; only the repetition varies. Not run: a larger reference model under the same 1 / 3 / 10 % protocol, so 35 % at 1 % labels cannot yet be placed on the published ladder; a random-start control; the full-label budget.",
   "internal_names": "In our files this is called A0 (no SSL), A1 DINO, A2 LeJEPA, A3 SparK on ATRNet; folders Experiments/Baseline, Experiments/mobileNetv2_DINO, mobileNetv2_LeJEPA, mobileNetv2_SparK; tracker ids a0, a1, a2, a3.",
   "prior_work": [
    {
     "name": "SAR-JEPA",
     "what_they_showed": "a large transformer (a larger family of network designs than ours) self-supervised on about 95,000 radar chips; with 10 labeled examples per class it reaches 70.3 against 16.7 from photo weights on the older MSTAR vehicle dataset",
     "link": "https://arxiv.org/html/2311.15153v6"
    },
    {
     "name": "The 2025 AFRL status report on radar foundation models",
     "what_they_showed": "adding 68,000 unlabeled ATRNet-STAR chips to a self-supervised pile lifts nearest-neighbor accuracy (each test chip is labeled like its most similar training chip, with no fine-tuning) from 61.6 to 79.6",
     "link": "https://arxiv.org/html/2509.21722"
    },
    {
     "name": "DINOSAR",
     "what_they_showed": "the smallest published self-supervised model on ATRNet-STAR is a transformer with 21.4 million parameters (adjustable numbers); ours has about 3.5 million with its head",
     "link": "https://github.com/kenanking/DINOSAR"
    },
    {
     "name": "Mine-JEPA (side-scan sonar)",
     "what_they_showed": "a photo start followed by in-domain self-supervised training beats a random start; in-domain self-supervised training is not safe by default",
     "link": "https://arxiv.org/html/2604.00383"
    }
   ],
   "links": [
    {
     "text": "classification table",
     "href": "classification.html"
    },
    {
     "text": "where the network looks",
     "href": "maps.html"
    },
    {
     "text": "conclusions",
     "href": "conclusions.html"
    }
   ],
   "figures": [
    "/file/Experiments/mobileNetv2_DINO/outputs/ssl/20261028-170414_A1_dino_ssl_mobilenetv2_split2_seed0/view_preview.png",
    "/file/SARDet_to_ATR/outputs/compare/response_maps_split1_web.jpg"
   ]
  },
  {
   "id": "metadata-centred-side-result",
   "chapter_id": "ch07-metadata",
   "conclusion_ids": [
    "c02"
   ],
   "colour": "yellow",
   "colour_note": "provisional: not yet checked against the published literature",
   "badges": [
    {
     "claim": "Steering self-supervised training with picture metadata helps",
     "colour": "yellow",
     "note": "a known direction in optical remote sensing (season- and location-aware matching of views); unchecked for radar"
    },
    {
     "claim": "Keeping one running average per recording condition, with a scrambled-groups control that shows the physical grouping is what helps",
     "colour": "yellow",
     "note": "the mechanism appears to be ours; not yet checked against the literature"
    },
    {
     "claim": "On the detection archive the same idea equals its scrambled control",
     "colour": "grey",
     "note": "there the recording notes predict the class 94.7 % of the time, so grouping by them would secretly hand over the class (a 'label leak')"
    }
   ],
   "plain_title": "Keeping plain DINO's running average separately per recording condition adds about 6 points on the chips, but it needs the sensor's record of the viewing angle, so it is a side result and not the main method.",
   "one_line_why_colour": "Steering self-supervised training with picture metadata is a known idea in optical remote sensing; doing it through the method's running average, and showing with a scrambled-groups control that the physical grouping is what helps, is ours as far as we know, but it only works where the metadata exists and it did nothing on the detection archive.",
   "status": "parked",
   "date": "2026-11-10 (chips), 2026-11-17 (detection)",
   "datasets": {
    "ssl_pool": "ATRNet-STAR unlabeled chip pile, 65,387 chips, with four metadata fields per chip read from the sensor record (scene type, radar band, look-down angle, viewing-angle sector; 432 groups); class labels never read. Also SARDet-100K's 94,034 scenes grouped by source collection and polarization, for the SARDet-100K detection test",
    "finetune_set": "ATRNet-STAR labeled sets, 1 / 3 / 10 %, three repetitions (the two controls on repetition 1 only); the detection labeled sets of SARDet-100K (962 / 2,841 / 9,460 scenes on repetition 1)",
    "test_set": "ATRNet-STAR official test set, 29,284 chips; the SARDet-100K official SARDet-100K detection test set, 11,613 scenes (mAP points)"
   },
   "purpose": "If the running average is kept per condition, so the condition can no longer make a picture unusual, does the network learn the vehicle better? And is the gain from the physical grouping, or would any grouping of the same sizes do?",
   "compared": [
    {
     "a": "the metadata-grouped variant",
     "b": "plain DINO on the same chips",
     "why_fair": "identical recipe except the per-condition running average; same pile, repetitions and labeled sets"
    },
    {
     "a": "the scrambled-condition control (same groups, chips assigned at random)",
     "b": "plain DINO",
     "why_fair": "same group sizes without the physical meaning; if it gains, the gain is not about the physics"
    },
    {
     "a": "the three-field variant (scene type, band, look-down angle only)",
     "b": "plain DINO",
     "why_fair": "the fields a sensor always logs; drops the viewing-angle sector"
    },
    {
     "a": "the metadata-grouped variant on SARDet-100K (grouped by source collection and polarization), and its scrambled twin",
     "b": "no self-supervised training, on the detection test",
     "why_fair": "the detection comparison script compares every method with the ImageNet start on the same repetition"
    }
   ],
   "results": [
    {
     "row": "plain DINO on the chips",
     "label": "",
     "method_id": "a1",
     "test": "atrnet_acc",
     "values": [
      35.1,
      55.9,
      77.6
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "the metadata-grouped variant (four fields)",
     "label": "",
     "method_id": "p4",
     "test": "atrnet_acc",
     "values": [
      40.8,
      60.1,
      78.6
     ],
     "metric": "accuracy, %",
     "splits": "1 %: 39.3 / 41.0 / 41.9"
    },
    {
     "row": "scrambled-condition control (repetition 1 only)",
     "label": "",
     "method_id": "p4perm",
     "test": "atrnet_acc",
     "values": [
      34.8,
      56.3,
      77.4
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "three-field variant (repetition 1 only)",
     "label": "",
     "method_id": "p4d",
     "test": "atrnet_acc",
     "values": [
      34.7,
      56.0,
      76.8
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "the metadata-grouped variant",
     "label": "minus plain DINO",
     "test": "atrnet_acc",
     "values": [
      5.6,
      4.2,
      1.0
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +4.2 / +6.4 / +6.3; 3 %: +3.3 / +5.5 / +3.7; 10 %: +0.5 / +1.2 / +1.3",
     "sign_count": "positive on all three repetitions at every budget (9 of 9); the table means give +5.7 at 1 %, the paired mean +5.6, a rounding difference"
    },
    {
     "row": "scrambled-condition control",
     "label": "minus plain DINO (repetition 1)",
     "test": "atrnet_acc",
     "values": [
      -0.3,
      0.0,
      -0.5
     ],
     "metric": "paired difference, points",
     "sign_count": "one repetition only"
    },
    {
     "row": "three-field variant",
     "label": "minus plain DINO (repetition 1)",
     "test": "atrnet_acc",
     "values": [
      -0.4,
      -0.4,
      -1.1
     ],
     "metric": "paired difference, points",
     "sign_count": "one repetition only"
    },
    {
     "row": "no self-supervised training",
     "label": "",
     "method_id": "d_base",
     "test": "sardet_map",
     "values": [
      15.7,
      21.3,
      28.5
     ],
     "metric": "mAP points"
    },
    {
     "row": "the metadata-grouped variant, source collection and polarization groups",
     "label": "",
     "method_id": "d_cond",
     "test": "sardet_map",
     "values": [
      15.9,
      21.6,
      28.3
     ],
     "metric": "mAP points"
    },
    {
     "row": "its scrambled twin",
     "label": "",
     "method_id": "d_condp",
     "test": "sardet_map",
     "values": [
      16.3,
      21.7,
      28.3
     ],
     "metric": "mAP points"
    },
    {
     "row": "the metadata-grouped variant",
     "label": "minus no self-supervised training (detection)",
     "test": "sardet_map",
     "values": [
      0.2,
      0.3,
      -0.3
     ],
     "metric": "paired difference, points",
     "sign_count": "five of nine, two of them within 0.05 of zero (1 %: +0.6 / -0.0 / +0.0)"
    },
    {
     "row": "its scrambled twin",
     "label": "minus no self-supervised training (detection)",
     "test": "sardet_map",
     "values": [
      0.6,
      0.4,
      -0.2
     ],
     "metric": "paired difference, points",
     "sign_count": "7 of 9"
    }
   ],
   "per_split": "On the chips the four-field variant beats plain DINO on all three repetitions at every budget (9 of 9); the two controls (one repetition) sit at plain DINO. On detection neither the variant nor its scrambled twin moves more than a point from the start.",
   "why": "Measured: the scrambled control gains nothing, so the gain is from the physical grouping, not from having more running averages. Measured: the viewing-angle sector is the field doing the work; the three sensor-logged fields alone give nothing (34.7 against 35.1). A check that the groups do not secretly reveal the vehicle type (a 'label leak') showed they carry the recording condition, not the class (guessing the class from the group alone gives 4.9 % against 2.5 % chance). On SARDet-100K no condition field independent of the class exists (the source collection almost names the class; the recording notes predict the class 94.7 % of the time, so grouping by them would secretly hand over the class), and detection stays within a point of the start. Not measured: whether the gain survives when the viewing angle is unknown at deployment (the three-field result says it does not).",
   "concluded": "A real effect, but it depends on knowing the viewing angle of an unlabeled chip, information the other methods never get. Kept as a 'when metadata is available' side section; it cannot be the headline method, and it does nothing on the scene archive.",
   "caveats": "Controls on one repetition only. The viewing angle in this dataset is measured relative to the target heading and may not be known for an unlabeled chip in the field. One dataset for the positive result. The literature check is still to be done.",
   "internal_names": "In our files this is called P4 CondDINO (P4perm the scrambled control, P4d the three-field variant); detection rows CondDINO_SARDet:condcenter_source_pol and :condcenter_perm; folder Experiments/mobileNetv2_DINO_P4; tracker ids p4, p4perm, p4d, d_cond, d_condp.",
   "prior_work": [
    {
     "name": "Season- and location-aware self-supervised training in optical remote sensing",
     "what_they_showed": "picture metadata is used to build the self-supervised task (which views count as the same place); no radar precedent known to us; literature check still to do"
    }
   ],
   "links": [
    {
     "text": "classification table",
     "href": "classification.html"
    },
    {
     "text": "detection table",
     "href": "detection.html"
    },
    {
     "text": "conclusions",
     "href": "conclusions.html"
    }
   ],
   "figures": []
  },
  {
   "id": "scene-archive-training-hurts-on-sardet",
   "chapter_id": "ch08-archive-loss",
   "conclusion_ids": [
    "c03"
   ],
   "colour": "green",
   "badges": [
    {
     "claim": "A scenes-only radar archive leaves DINO and LeJEPA below the ImageNet start on another dataset's ATRNet-STAR chips",
     "colour": "green"
    },
    {
     "claim": "The same from this archive to the FAIR-CSAR chips (a second test dataset, chapter 18)",
     "colour": "green"
    },
    {
     "claim": "SparK is the exception and transfers positively",
     "colour": "grey",
     "note": "unexplained; chapter 10"
    },
    {
     "claim": "Scope revised by chapter 19: the loss holds for SARDet-100K, not for FAIR-CSAR; the cause is open after chapter 22",
     "colour": "green",
     "note": "the claim is now 'the archive decides whether plain scene training helps or hurts'"
    }
   ],
   "plain_title": "Self-supervised training on 94,000 big radar scenes made the network worse at recognising ATRNet-STAR chips than no self-supervised training at all, for two of the three methods.",
   "one_line_why_colour": "No published radar paper trains on a scenes-only archive and tests on another dataset's object chips, so nobody had seen that a strong self-supervised recipe can land below the plain ImageNet start; optical studies from 2025 and 2026 show the same shape, which makes the result believable rather than odd.",
   "status": "established for SARDet-100K (3 repetitions); cause open",
   "date": "2026-11-17",
   "datasets": {
    "ssl_pool": "SARDet-100K scene pile, 94,034 whole scenes (scaled to 512 pixels across by the detector's resize rule; nine source collections; labels ignored; anything touching the archive's validation or test images removed)",
    "finetune_set": "ATRNet-STAR labeled sets, 652 / 1,961 / 6,542 chips, three repetitions (repetition s uses the scene-trained network of repetition s)",
    "test_set": "ATRNet-STAR official test set, 29,284 chips"
   },
   "purpose": "The realistic setting. Nobody has a huge unlabeled archive of chips of their exact targets; what exists are big archives of scenes and a handful of labeled chips. Can the small network learn general radar understanding from the archive and recognize vehicles in chips from a different dataset? Do bigger, richer scenes give a better network than 128-pixel chips?",
   "compared": [
    {
     "a": "each of the three methods on the scenes",
     "b": "no self-supervised training",
     "why_fair": "same fine-tune, labeled sets and test as every ATRNet-STAR chip result; only the self-supervised stage differs"
    },
    {
     "a": "each scene-trained network",
     "b": "its own chip-trained twin (chapter 7)",
     "why_fair": "same method, same recipe, only the pile swapped"
    }
   ],
   "results": [
    {
     "row": "no self-supervised training",
     "label": "",
     "method_id": "a0",
     "test": "atrnet_acc",
     "values": [
      20.7,
      43.4,
      71.7
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "plain DINO on the scenes",
     "label": "",
     "method_id": "xa_dino",
     "test": "atrnet_acc",
     "values": [
      17.8,
      41.8,
      72.3
     ],
     "metric": "accuracy, %",
     "splits": "1 %: 17.1 / 18.0 / 18.1; 3 %: 41.4 / 41.8 / 42.3; 10 %: 71.3 / 72.8 / 72.7"
    },
    {
     "row": "LeJEPA on the scenes",
     "label": "",
     "method_id": "xa_lejepa",
     "test": "atrnet_acc",
     "values": [
      12.3,
      32.8,
      64.6
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "SparK on the scenes",
     "label": "",
     "method_id": "xa_spark",
     "test": "atrnet_acc",
     "values": [
      22.7,
      48.0,
      73.9
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "plain DINO on the ATRNet-STAR chips (chapter 7), for reference",
     "label": "",
     "method_id": "a1",
     "test": "atrnet_acc",
     "values": [
      35.1,
      55.9,
      77.6
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "LeJEPA on the ATRNet-STAR chips, for reference",
     "label": "",
     "method_id": "a2",
     "test": "atrnet_acc",
     "values": [
      36.2,
      56.6,
      75.5
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "SparK on the ATRNet-STAR chips, for reference",
     "label": "",
     "method_id": "a3",
     "test": "atrnet_acc",
     "values": [
      24.7,
      50.3,
      74.6
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "plain DINO on the scenes",
     "label": "minus no self-supervised training",
     "test": "atrnet_acc",
     "values": [
      -3.0,
      -1.6,
      0.5
     ],
     "metric": "paired difference, points",
     "splits": "1 %: -3.6 / -2.8 / -2.6; 3 %: -1.4 / -1.1 / -2.2; 10 %: +0.1 / +1.2 / +0.4",
     "sign_count": "below on all three repetitions at 1 and 3 %, above at 10 % (3 of 9 positive, all at 10 %)"
    },
    {
     "row": "LeJEPA on the scenes",
     "label": "minus no self-supervised training",
     "test": "atrnet_acc",
     "values": [
      -8.5,
      -10.6,
      -7.2
     ],
     "metric": "paired difference, points",
     "sign_count": "below on every repetition at every budget (0 of 9 positive)"
    },
    {
     "row": "SparK on the scenes",
     "label": "minus no self-supervised training",
     "test": "atrnet_acc",
     "values": [
      1.9,
      4.6,
      2.2
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +0.7 / +2.5 / +2.5; 3 %: +4.6 / +5.6 / +3.7; 10 %: +2.8 / +2.3 / +1.6",
     "sign_count": "above on every repetition at every budget (9 of 9)"
    },
    {
     "row": "plain DINO on the scenes",
     "label": "minus plain DINO on the chips",
     "test": "atrnet_acc",
     "values": [
      -17.4,
      -14.1,
      -5.4
     ],
     "metric": "paired difference, points",
     "sign_count": "below on every repetition at every budget (0 of 9 positive)"
    },
    {
     "row": "peak inside the vehicle box, plain DINO on the scenes (three repetitions; the ImageNet start scores 47.4)",
     "label": "",
     "test": "diagnostic",
     "values": [
      17.8,
      17.2,
      19.4
     ],
     "metric": "peak in box, % of 2,000 test chips (one value per repetition)"
    },
    {
     "row": "peak inside the vehicle box, LeJEPA on the scenes",
     "label": "",
     "test": "diagnostic",
     "values": [
      28.6,
      21.1,
      31.4
     ],
     "metric": "peak in box, % (one value per repetition)"
    },
    {
     "row": "peak inside the vehicle box, SparK on the scenes",
     "label": "",
     "test": "diagnostic",
     "values": [
      16.0,
      13.9,
      15.2
     ],
     "metric": "peak in box, % (one value per repetition)"
    }
   ],
   "per_split": "Plain DINO is below the start on every repetition at 1 and 3 % and barely above at 10 % (3 of 9 comparisons positive, all at 10 %); LeJEPA is below on all 9; SparK is above on all 9; plain DINO on the scenes is below its chip-trained twin on all 9.",
   "why": "Measured: after scene training, plain DINO's strongest response sits inside the vehicle box on only 18 % of chips, against 47 % for the start: scene training moved the network's attention off the object and onto the surroundings. Measured later (chapter 19): the same recipe on a different scene archive transfers better than the start, so the loss is a property of this archive, not of scene training in general. Measured later still (chapter 22): re-selecting the archive's scenes by content does not remove the loss. Speculation, not measured: the mix of nine sensors at 0.1 to 25 m per pixel, and the 78 % of pictures that are smaller than 512 pixels (76 % at 256 pixels) and are stretched to 512.",
   "concluded": "Training on this archive taught the network the scenes, the wrong lesson when the task is small object chips from another dataset; two of three methods ended below the start. This is the problem the rest of the study attacks. The claim is 'scene training can hurt, depending on the archive', not 'scene training hurts'.",
   "caveats": "One archive at first (the second gave the opposite sign). Every method on this archive had the same number of training steps (146,900). The comparison with chip-trained networks changes the pile and the object scale at once. The cause of the archive-specific loss is open. Not run: a control that starts from random weights, so nothing is claimed about the photo start itself.",
   "internal_names": "In our files these are the XA DINO / LeJEPA / SparK on SARDet rows (study SARDet_to_ATR, arm A); networks from SARDet/<method>_SARDet; tracker ids xa_dino, xa_lejepa, xa_spark.",
   "prior_work": [
    {
     "name": "The 2025 AFRL status report",
     "what_they_showed": "a satellite-pretrained transformer scores 25.6 against 30.8 for its twin trained on ordinary web photos on radar chip tasks; the authors' explanation is that satellite data encourages scene features, web data object features",
     "link": "https://arxiv.org/html/2509.21722"
    },
    {
     "name": "Agrawal et al. 2026 (optical)",
     "what_they_showed": "a satellite-trained foundation model trails its photo-trained twin by up to 22.5 points, worst on small man-made objects at 1 % labels",
     "link": "https://arxiv.org/html/2611.13849"
    },
    {
     "name": "Lahrichi et al. 2025 (optical)",
     "what_they_showed": "photo weights win 13 of 36 comparisons against satellite self-supervised training under an identical recipe",
     "link": "https://arxiv.org/html/2502.10669v1"
    },
    {
     "name": "SAR-JEPA, SARATR-X and SSL4SAR result tables",
     "what_they_showed": "results below the photo start exist but are framed as 'the photo start remains competitive', from weak recipes or tiny piles",
     "link": "https://arxiv.org/html/2405.09365"
    },
    {
     "name": "Pu and Xu",
     "what_they_showed": "the only paper that pretrains on SARDet-100K; it tests on SARDet-100K itself and never carries the network to another dataset's chips",
     "link": "https://arxiv.org/html/2501.11249"
    }
   ],
   "links": [
    {
     "text": "classification table",
     "href": "classification.html"
    },
    {
     "text": "where the network looks",
     "href": "maps.html"
    },
    {
     "text": "conclusions",
     "href": "conclusions.html"
    }
   ],
   "figures": [
    "story/img/sardet_scenes.jpg",
    "/file/SARDet_to_ATR/outputs/compare/scene_maps_split1_web.jpg",
    "/file/SARDet_to_ATR/outputs/compare/response_maps_split1_web.jpg"
   ]
  },
  {
   "id": "where-the-network-looks",
   "chapter_id": "ch09-looks",
   "conclusion_ids": [
    "c07"
   ],
   "colour": "yellow",
   "badges": [
    {
     "claim": "Self-supervised features spread their response over background",
     "colour": "red",
     "note": "known from natural-image work and from a 2026 study of radar foundation models"
    },
    {
     "claim": "The choice of training views moves the attention (scene views spread it, object windows bring it back), measured as the share of pictures whose response peak lies inside an annotated box, on radar, for a small network",
     "colour": "green",
     "note": "no background-only control or significance test yet"
    }
   ],
   "plain_title": "Looking at where each frozen network responds is consistent with one mechanism: scene training spreads the network's attention over the background, and object windows bring it back onto the objects (no background-only control yet).",
   "one_line_why_colour": "That self-supervised models spread their attention over background was known, and a 2026 study showed radar foundation models lean on background; what is ours is showing that the choice of training views moves the attention, on radar, for a small network, as a number per network rather than only pictures.",
   "status": "established (3 repetitions, a diagnostic)",
   "date": "2026-11-19",
   "datasets": {
    "ssl_pool": "frozen networks from SARDet-100K's scene pile (94,034 scenes) and, for comparison, from the ATRNet-STAR chip pile; no fine-tuning and no labels used for training",
    "finetune_set": "none: the networks are used exactly as exported; the annotation boxes are read only to score the maps",
    "test_set": "2,000 ATRNet-STAR official test chips (a vehicle box covers 17.2 % of a chip on average) and 1,500 SARDet-100K official test scenes with at least one box (boxes cover 3.4 % of a scene)"
   },
   "purpose": "A cheap diagnostic of why accuracy moved: is the network looking at the object or the background?",
   "compared": [
    {
     "a": "each scene-trained network",
     "b": "the ImageNet start",
     "why_fair": "same pictures, paired per picture; the start is what every network began from"
    },
    {
     "a": "each object-window network (chapter 11)",
     "b": "plain DINO on the same pile",
     "why_fair": "same recipe family, only the views differ"
    },
    {
     "a": "each method",
     "b": "its random-place control",
     "why_fair": "same window sizes, random places"
    }
   ],
   "results": [
    {
     "row": "ATRNet-STAR chips: ImageNet start",
     "label": "",
     "test": "diagnostic",
     "values": [
      47.4,
      null,
      null
     ],
     "metric": "peak in box, % of 2,000 test chips (one network); mass in box 25.7 % (a map with no preference would score 17.2 %)"
    },
    {
     "row": "ATRNet-STAR chips: plain DINO trained on the chips",
     "label": "",
     "test": "diagnostic",
     "values": [
      87.4,
      null,
      null
     ],
     "metric": "peak in box, % (the chapter-7 network, repetition 1; the object-window engine's version 83.7 / 83.2 / 81.0)"
    },
    {
     "row": "ATRNet-STAR chips: plain DINO trained on the scenes",
     "label": "",
     "test": "diagnostic",
     "values": [
      17.8,
      17.2,
      19.4
     ],
     "metric": "peak in box, % (one value per repetition); mass in box 18.6 / 19.1 / 19.8 %"
    },
    {
     "row": "ATRNet-STAR chips: LeJEPA on the scenes",
     "label": "",
     "test": "diagnostic",
     "values": [
      28.6,
      21.1,
      31.4
     ],
     "metric": "peak in box, % (one value per repetition)"
    },
    {
     "row": "ATRNet-STAR chips: SparK on the scenes",
     "label": "",
     "test": "diagnostic",
     "values": [
      16.0,
      13.9,
      15.2
     ],
     "metric": "peak in box, % (one value per repetition)"
    },
    {
     "row": "ATRNet-STAR chips: whole-scene views plus object windows (its control 11.0 / 12.7 / 10.2)",
     "label": "",
     "test": "diagnostic",
     "values": [
      11.6,
      21.0,
      14.1
     ],
     "metric": "peak in box, % (one value per repetition)"
    },
    {
     "row": "ATRNet-STAR chips: object-window training (its control 13.1 / 13.8 / 19.1)",
     "label": "",
     "test": "diagnostic",
     "values": [
      62.1,
      56.2,
      59.2
     ],
     "metric": "peak in box, % (one value per repetition); mass in box 28.0 / 25.9 / 26.3 %"
    },
    {
     "row": "whole scenes: ImageNet start",
     "label": "",
     "test": "diagnostic",
     "values": [
      36.4,
      null,
      null
     ],
     "metric": "peak on an annotated object, % of 1,500 test scenes; mass in box 6.5 % (no preference would score 3.4 %)"
    },
    {
     "row": "whole scenes: plain DINO on the scenes",
     "label": "",
     "test": "diagnostic",
     "values": [
      7.6,
      11.1,
      10.6
     ],
     "metric": "peak on an annotated object, % (one value per repetition)"
    },
    {
     "row": "whole scenes: LeJEPA",
     "label": "",
     "test": "diagnostic",
     "values": [
      8.5,
      7.8,
      7.5
     ],
     "metric": "peak on an annotated object, % (one value per repetition)"
    },
    {
     "row": "whole scenes: SparK",
     "label": "",
     "test": "diagnostic",
     "values": [
      26.8,
      32.7,
      33.4
     ],
     "metric": "peak on an annotated object, % (one value per repetition)"
    },
    {
     "row": "whole scenes: whole-scene views plus object windows (its control 13.1 / 8.1 / 13.5)",
     "label": "",
     "test": "diagnostic",
     "values": [
      17.3,
      17.5,
      21.3
     ],
     "metric": "peak on an annotated object, % (one value per repetition)"
    },
    {
     "row": "whole scenes: object-window training (its control 19.7 / 15.1 / 27.5)",
     "label": "",
     "test": "diagnostic",
     "values": [
      28.7,
      33.3,
      31.3
     ],
     "metric": "peak on an annotated object, % (one value per repetition)"
    },
    {
     "row": "mass in box on chips, object-window training minus plain DINO on the scenes (per-chip pairing)",
     "label": "",
     "test": "diagnostic",
     "values": [
      9.5,
      6.8,
      6.5
     ],
     "metric": "paired difference in mass in box, points (one value per repetition); higher on 94 / 88 / 86 % of chips"
    },
    {
     "row": "mass in box on chips, plain DINO on the scenes minus the ImageNet start (per-chip pairing)",
     "label": "",
     "test": "diagnostic",
     "values": [
      -7.2,
      -6.6,
      -5.9
     ],
     "metric": "paired difference in mass in box, points (one value per repetition); higher on only 7 / 9 / 10 % of chips"
    }
   ],
   "per_split": "Consistent across the three repetitions: on scenes every self-supervised network spreads its response relative to the start; object-window training peaks in a box three times as often as plain DINO on both chips and scenes. The ordering repeats on every source collection of the archive.",
   "why": "Scene training with whole-scene views moves attention onto backgrounds (ships at sea become 'sea'); windows on bright blobs move it back (chapter 11). Inside one family of methods, where only the training views differ, a sharper map and a higher accuracy go together. Across different families they do not: SparK has one of the weakest chip maps and the second-best scene-trained accuracy, the ImageNet start a good map and middling accuracy. What the map cannot do is rank different method families.",
   "concluded": "The pictures and the counts say the same thing as the accuracy tables, inside one method family: scene training with whole-scene views teaches the small network the background; cutting the views around bright blobs teaches it the objects. The map is a within-family diagnostic, never a score.",
   "caveats": "The map is a simple proxy: how strongly the network's last layer responds at each position of the picture. Peak-in-box ignores how much response sits elsewhere; there is no background-only (vehicle removed) control and no significance test yet, which a reviewer will ask for.",
   "internal_names": "In our files this is called response_maps.py (chips) and scene_maps.py (scenes); metrics peak in box, mass in box, concentration; data tracker/data/maps.json; page maps.html.",
   "prior_work": [
    {
     "name": "DiLo",
     "what_they_showed": "self-supervised models' saliency (a map of the eye-catching spots) spreads over background; they lack the ability to localize foreground objects",
     "link": "https://ar5iv.labs.arxiv.org/html/2004.06638"
    },
    {
     "name": "The 2026 background-shortcut study on ATRNet-STAR",
     "what_they_showed": "a network still scores 63.3 % on ATRNet-STAR with the vehicle removed (chance is 2.5 %); a radar foundation model gains 4 to 6 points when the vehicle is removed",
     "link": "https://arxiv.org/abs/2611.21827"
    }
   ],
   "links": [
    {
     "text": "where the network looks",
     "href": "maps.html"
    },
    {
     "text": "conclusions",
     "href": "conclusions.html"
    }
   ],
   "figures": [
    "/file/SARDet_to_ATR/outputs/compare/response_maps_split1_web.jpg",
    "/file/SARDet_to_ATR/outputs/compare/scene_maps_split1_web.jpg"
   ]
  },
  {
   "id": "masked-image-method-is-the-exception",
   "chapter_id": "ch10-exception",
   "conclusion_ids": [
    "c03",
    "c08"
   ],
   "colour": "yellow",
   "badges": [
    {
     "claim": "A SparK model trained on this archive helps the archive's own detection by about a point",
     "colour": "red",
     "note": "known in direction (Pu and Xu, +1.3 mAP)"
    },
    {
     "claim": "The ranking flip between the chip pile and the scene pile for a compact network, with the maps that go with it",
     "colour": "yellow"
    },
    {
     "claim": "Why SparK behaves this way",
     "colour": "grey",
     "note": "unexplained; we claim nothing about the mechanism"
    }
   ],
   "plain_title": "SparK is the one plain method whose scene training carried over to the ATRNet-STAR chips, although it was the weakest when trained on the chips themselves.",
   "one_line_why_colour": "Masked-image models carrying over is known in direction (a masked model on this archive gained about a point on its own detection); the ranking flip between the chip pile and the scene pile for a compact network, with the maps that go with it, is ours; the mechanism is unexplained and we claim nothing about it.",
   "status": "established (3 repetitions on both tests)",
   "date": "2026-11-17",
   "datasets": {
    "ssl_pool": "the ATRNet-STAR chips (65,387) in chapter 7 and SARDet-100K's scenes (94,034) here",
    "finetune_set": "ATRNet-STAR labeled sets (1 / 3 / 10 %, three repetitions) and, in chapter 15, the detection labeled sets (962 / 2,841 / 9,460 scenes on repetition 1)",
    "test_set": "ATRNet-STAR official test set (29,284 chips) and the SARDet-100K official SARDet-100K detection test set (11,613 scenes, mAP points)"
   },
   "purpose": "Among the three plain exercises one behaved differently in every setting; what does that tell us about what scene training teaches?",
   "compared": [
    {
     "a": "SparK on the scenes, tested on the vehicle chips",
     "b": "no self-supervised training",
     "why_fair": "same fine-tune and test as every ATRNet-STAR chip result"
    },
    {
     "a": "SparK on the scenes",
     "b": "its own chip-trained version (chapter 7)",
     "why_fair": "same method, pile swapped"
    },
    {
     "a": "SparK on the scenes, on the detection test",
     "b": "no self-supervised training",
     "why_fair": "same detector head, labeled sets and test as every detection result"
    }
   ],
   "results": [
    {
     "row": "no self-supervised training",
     "label": "",
     "method_id": "a0",
     "test": "atrnet_acc",
     "values": [
      20.7,
      43.4,
      71.7
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "SparK on the scenes",
     "label": "",
     "method_id": "xa_spark",
     "test": "atrnet_acc",
     "values": [
      22.7,
      48.0,
      73.9
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "SparK on the chips (chapter 7)",
     "label": "",
     "method_id": "a3",
     "test": "atrnet_acc",
     "values": [
      24.7,
      50.3,
      74.6
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "plain DINO on the scenes, for contrast",
     "label": "",
     "method_id": "xa_dino",
     "test": "atrnet_acc",
     "values": [
      17.8,
      41.8,
      72.3
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "SparK on the scenes",
     "label": "minus no self-supervised training",
     "test": "atrnet_acc",
     "values": [
      1.9,
      4.6,
      2.2
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +0.7 / +2.5 / +2.5; 3 %: +4.6 / +5.6 / +3.7; 10 %: +2.8 / +2.3 / +1.6",
     "sign_count": "positive on every repetition at every budget (9 of 9)"
    },
    {
     "row": "SparK on the scenes",
     "label": "minus SparK on the chips",
     "test": "atrnet_acc",
     "values": [
      -2.0,
      -2.3,
      -0.6
     ],
     "metric": "paired difference, points",
     "sign_count": "below on every repetition at every budget (0 of 9 positive)"
    },
    {
     "row": "no self-supervised training",
     "label": "",
     "method_id": "d_base",
     "test": "sardet_map",
     "values": [
      15.7,
      21.3,
      28.5
     ],
     "metric": "mAP points"
    },
    {
     "row": "SparK",
     "label": "",
     "method_id": "d_spark",
     "test": "sardet_map",
     "values": [
      16.4,
      21.9,
      29.2
     ],
     "metric": "mAP points"
    },
    {
     "row": "plain DINO",
     "label": "",
     "method_id": "d_dino",
     "test": "sardet_map",
     "values": [
      16.0,
      21.6,
      28.3
     ],
     "metric": "mAP points"
    },
    {
     "row": "SparK",
     "label": "minus no self-supervised training (detection)",
     "test": "sardet_map",
     "values": [
      0.7,
      0.6,
      0.7
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +0.6 / +0.6 / +1.0; 3 %: +0.6 / +0.4 / +0.7; 10 %: +0.9 / +0.4 / +0.7",
     "sign_count": "positive on every repetition at every budget (9 of 9)"
    },
    {
     "row": "peak on an annotated object in whole scenes, SparK (plain DINO 7.6 / 11.1 / 10.6; the start 36.4)",
     "label": "",
     "test": "diagnostic",
     "values": [
      26.8,
      32.7,
      33.4
     ],
     "metric": "peak on an annotated object, % of 1,500 test scenes (one value per repetition)"
    },
    {
     "row": "peak inside the vehicle box on chips, SparK on the scenes",
     "label": "",
     "test": "diagnostic",
     "values": [
      16.0,
      13.9,
      15.2
     ],
     "metric": "peak in box, % of 2,000 test chips (one value per repetition): a weak chip map next to a good accuracy"
    }
   ],
   "per_split": "Above the start on all 9 comparisons on the ATRNet-STAR chips and on all 9 on detection; below its own chip-trained version on all 9.",
   "why": "Measured: on whole scenes the SparK network keeps its strongest response on objects far more often than DINO and LeJEPA (27 to 33 % of scenes against 8 to 11 %), so it did not learn 'which scene is this' the way they did. Also measured: a weak chip map with good accuracy, which is why the maps are used as a diagnostic inside one method family and never as a score across methods. The reason the method behaves this way is not measured; a plausible reading is that filling in local patches rewards local structure rather than whole-image identity.",
   "concluded": "Scene training is not doomed; it depends on what the method learns from scenes. SparK learns something that carries over, while DINO and LeJEPA learn the scene. That pointed the study at the views themselves.",
   "caveats": "Still the weakest method on the chip pile; the scene gain (+1.9 at 1 %) is modest; about 19 graphics-card hours per run; it runs with full-precision arithmetic, slower but safer, because the faster half-precision mode gave numerical trouble at its start; the object-window recipe (chapter 11) was given only to plain DINO, not to this method.",
   "internal_names": "In our files this is called A3 SparK on ATRNet, XA SparK on SARDet, SparK_SARDet (detection), spark (chips); folders Experiments/mobileNetv2_SparK, SARDet/SparK_SARDet; tracker ids a3, xa_spark, d_spark, c_spark.",
   "prior_work": [
    {
     "name": "Pu and Xu",
     "what_they_showed": "a masked autoencoder (a SparK model) on this archive's chips gained about 1.3 mAP on its own detection",
     "link": "https://arxiv.org/html/2501.11249"
    },
    {
     "name": "Our literature check of 2026-11-25",
     "what_they_showed": "lists 'does guided view selection help masked objectives differently' as a live question"
    }
   ],
   "links": [
    {
     "text": "classification table",
     "href": "classification.html"
    },
    {
     "text": "detection table",
     "href": "detection.html"
    },
    {
     "text": "where the network looks",
     "href": "maps.html"
    }
   ],
   "figures": [
    "/file/SARDet_to_ATR/outputs/compare/scene_maps_split1_web.jpg",
    "/file/Experiments/mobileNetv2_SparK/outputs/ssl/20261027-153237_A3_spark_ssl_mobilenetv2_seed0/charts/reconstruction_epoch100.png"
   ]
  },
  {
   "id": "object-window-training-fixes-transfer",
   "chapter_id": "ch11-object-windows",
   "conclusion_ids": [
    "c04"
   ],
   "colour": "yellow",
   "colour_note": "yellow dot because the idea was published first by DINOSAR; green badges on the control, the final measure, the finder and the compact network",
   "badges": [
    {
     "claim": "Choosing self-supervised views by picture content helps on radar",
     "colour": "yellow",
     "note": "published first by DINOSAR, November 2026; we cite it as the large-scale confirmation"
    },
    {
     "claim": "A random-place control with exactly the same window sizes, so placement is separated from size",
     "colour": "green"
    },
    {
     "claim": "A chip test on another dataset as the final measure, where a losing network becomes the best one",
     "colour": "green"
    },
    {
     "claim": "A label-free pixel rule on scene archives giving object-sized windows, for a small convolutional network",
     "colour": "green"
    },
    {
     "claim": "The whole-scene views have to go (chapter 12)",
     "colour": "yellow",
     "note": "direction known in natural-image work; our size and setting are new (chapter 12)"
    },
    {
     "claim": "The honest negative on the FAIR-CSAR chips, where random windows recover most of the gain (chapter 18)",
     "colour": "green"
    }
   ],
   "plain_title": "Cutting the training views only around label-free bright blobs, with the whole-scene views removed, turns the loss into the best cross-dataset result: 9.4 points above plain DINO at 1 % labels.",
   "one_line_why_colour": "Choosing views by picture content was published first by another group; proving that where the windows sit matters, with same-size random windows, on another dataset's chips, with a small network, is ours.",
   "status": "established on SARDet-100K (3 repetitions); confirmed from a second archive (chapter 19) and on a second chip test (chapter 18)",
   "date": "2026-11-18",
   "datasets": {
    "ssl_pool": "SARDet-100K scene pile, 94,034 scenes; the brightness rule proposes about 60 blobs per scene (median extent 10 pixels, 95 % below 70), computed once with no labels; training uses blobs at least 12 pixels across and cuts 18 views per scene around them (per blob, 2 wider windows of 1.4 to 2.2 times its size resized to 96 pixels, and 4 tighter windows of 0.5 to 1.0 times its size resized to 64 pixels; a window is never smaller than half the view size)",
    "finetune_set": "ATRNet-STAR labeled sets of 652 / 1,961 / 6,542 chips (1 / 3 / 10 %), three repetitions",
    "test_set": "ATRNet-STAR official test set, 29,284 chips, 40 classes"
   },
   "purpose": "If scene training fails because the network learns the scene instead of the things in it, show it things; and a size-matched random control must separate 'small windows help' from 'windows on objects help'.",
   "compared": [
    {
     "a": "object-window training",
     "b": "plain DINO on the same scenes",
     "why_fair": "same training program, pile, steps, optimizer and view sizes; only where the views are cut differs"
    },
    {
     "a": "the random-place control",
     "b": "plain DINO",
     "why_fair": "same as the method except the places"
    },
    {
     "a": "object-window training",
     "b": "its random-place control",
     "why_fair": "the comparison that isolates placement from window size"
    },
    {
     "a": "object-window training",
     "b": "no self-supervised training",
     "why_fair": "every self-supervised result is compared with the ImageNet start"
    }
   ],
   "results": [
    {
     "row": "no self-supervised training",
     "label": "",
     "method_id": "a0",
     "test": "atrnet_acc",
     "values": [
      20.7,
      43.4,
      71.7
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "plain DINO on the scenes",
     "label": "",
     "method_id": "xa_dino",
     "test": "atrnet_acc",
     "values": [
      17.8,
      41.8,
      72.3
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "object-window training",
     "label": "",
     "method_id": "xa_ro",
     "test": "atrnet_acc",
     "values": [
      27.2,
      49.0,
      73.7
     ],
     "metric": "accuracy, %",
     "splits": "1 %: 27.6 / 27.3 / 26.6; 3 %: 48.8 / 49.3 / 48.8; 10 %: 73.5 / 73.8 / 73.8"
    },
    {
     "row": "random-place control",
     "label": "",
     "method_id": "xa_ror",
     "test": "atrnet_acc",
     "values": [
      20.9,
      45.4,
      72.7
     ],
     "metric": "accuracy, %",
     "splits": "1 %: 20.3 / 21.3 / 21.2; 3 %: 45.5 / 46.2 / 44.6; 10 %: 72.6 / 73.0 / 72.6"
    },
    {
     "row": "object-window training",
     "label": "minus plain DINO",
     "test": "atrnet_acc",
     "values": [
      9.4,
      7.1,
      1.4
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +10.5 / +9.3 / +8.5; 3 %: +7.3 / +7.5 / +6.5; 10 %: +2.1 / +1.0 / +1.1",
     "sign_count": "positive on all three repetitions at every budget (9 of 9)"
    },
    {
     "row": "random-place control",
     "label": "minus plain DINO",
     "test": "atrnet_acc",
     "values": [
      3.2,
      3.6,
      0.5
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +3.2 / +3.2 / +3.1; 3 %: +4.1 / +4.4 / +2.3; 10 %: +1.2 / +0.2 / -0.0",
     "sign_count": "positive on 8 of 9; the ninth is a hair below zero (-0.05 at 10 %, which the result table prints as -0.0)"
    },
    {
     "row": "object-window training",
     "label": "minus its random-place control",
     "test": "atrnet_acc",
     "values": [
      6.3,
      3.6,
      1.0
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +7.3 / +6.0 / +5.4; 3 %: +3.3 / +3.1 / +4.2; 10 %: +0.9 / +0.8 / +1.2",
     "sign_count": "positive on all three repetitions at every budget (9 of 9)"
    },
    {
     "row": "object-window training",
     "label": "minus no self-supervised training",
     "test": "atrnet_acc",
     "values": [
      6.4,
      5.5,
      2.0
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +6.9 / +6.5 / +5.9; 3 %: +6.0 / +6.3 / +4.3; 10 %: +2.3 / +2.2 / +1.5",
     "sign_count": "positive on all three repetitions at every budget (9 of 9)"
    },
    {
     "row": "peak inside the vehicle box, object-window training (plain DINO 17.8 / 17.2 / 19.4; the control 13.1 / 13.8 / 19.1; the start 47.4)",
     "label": "",
     "test": "diagnostic",
     "values": [
      62.1,
      56.2,
      59.2
     ],
     "metric": "peak in box, % of 2,000 test chips (one value per repetition)"
    }
   ],
   "per_split": "Above plain DINO on all nine comparisons, above its own control on all nine, above the start on all nine. The control gets about a third of the gain at 1 % (+3.2 of +9.4).",
   "why": "Measured: the control recovers a third of the gain, so part of the effect is 'small object-sized windows instead of whole-scene views' and the other two thirds is where the windows sit. Measured: the frozen network's strongest response returns to the vehicle box on about 60 % of chips (plain DINO 18 %, control 15 %). Measured later: the gain repeats from a second archive (chapter 19: +4.2 over plain DINO, above its control on every repetition) and on a second chip test (chapter 18: +3.9 / +4.2 / +4.1 over plain DINO). Not measured: whether it holds for a larger network or at full label budgets.",
   "concluded": "Where the training views are cut decides whether scene training helps or hurts this small network on object chips; views on label-free bright blobs, with the scene views dropped, give the best result from this archive with no labels and no large helper model. This is the core method of the study.",
   "caveats": "One archive-and-test combination when first found (since confirmed on two more). The brightness rule misses faint targets and keeps bright clutter, and its blobs sit on an annotated object only about 6 % of the time, which turns out not to matter (chapters 20 and 21). Counting the brightness rule against its own control across the three informative tests gives 25 of 27 comparisons (9 of 9 from each archive on the ATRNet-STAR chips, 7 of 9 on the FAIR-CSAR chip test, where it is 0.2 below its control at 1 %); the 27 of 27 figure belongs to the DINOSAR content-map finder (chapter 21). The tracker's status line for this finding still reads 'needs confirmation' from before the second-archive results landed. Not run: a larger network; full label budgets; the recipe on the other two methods.",
   "internal_names": "In our files this is called RegionDINO object-only (XA regiondino_o, tracker id xa_ro) with regiondino_o_random (xa_ror) as its control; study RegionSSL/RegionDINO_object; region rule felz_grouped; regions file RegionSSL/regions/regions.npz.",
   "prior_work": [
    {
     "name": "DINOSAR (Tang et al., accepted 4 November 2026)",
     "what_they_showed": "content-aware multi-crop (several views per picture, chosen by content) from a brightness-change map on 7 million radar tiles with a large transformer (a larger family of network designs than ours) beats random crops; keeps the whole-scene views; its baseline is random resized cropping (views cut at random places and sizes), which changes size and position together; a mixed pile; no negative cases",
     "link": "https://github.com/kenanking/DINOSAR"
    },
    {
     "name": "SAMBA",
     "what_they_showed": "the closest radar precedent for a brightness rule: strong scatterers decide what a masked autoencoder hides on chips (masking, not view placement on scenes)",
     "link": "https://arxiv.org/html/2606.31668v2"
    },
    {
     "name": "Mishra et al. (natural images)",
     "what_they_showed": "object-aware cropping gives +8.8 mAP points over scene crops on OpenImages (a standard photo dataset)",
     "link": "https://arxiv.org/html/2112.00319v1"
    },
    {
     "name": "Coarse Is Better; SoCo",
     "what_they_showed": "random boxes recover about half the gain of objectness crops on COCO (a standard photo dataset), but sizes were not matched",
     "link": "https://ar5iv.labs.arxiv.org/html/2306.04244"
    },
    {
     "name": "SSLight",
     "what_they_showed": "crop sampling has the largest effect on the smallest networks",
     "link": "https://ar5iv.labs.arxiv.org/html/2210.02808"
    }
   ],
   "links": [
    {
     "text": "classification table",
     "href": "classification.html"
    },
    {
     "text": "where the network looks",
     "href": "maps.html"
    },
    {
     "text": "conclusions",
     "href": "conclusions.html"
    }
   ],
   "figures": [
    "story/img/windows_vs_regions.jpg",
    "/file/RegionSSL/outputs/segment_lab/felz_grouped.png",
    "/file/RegionSSL/outputs/box_zoom/felz_grouped_SADD-SAR-AIRcraft.png",
    "/file/SARDet_to_ATR/outputs/compare/response_maps_split1_web.jpg"
   ]
  },
  {
   "id": "keeping-scene-views-loses-the-gain",
   "chapter_id": "ch12-scene-views",
   "conclusion_ids": [
    "c05"
   ],
   "colour": "yellow",
   "badges": [
    {
     "claim": "Object-only views beat object plus scene views",
     "colour": "yellow",
     "note": "the direction appears in natural-image work by a hair; vision-transformer papers report the opposite"
    },
    {
     "claim": "Object-only, mixed and scene-only views compared with a convolutional network on a cross-dataset object-chip test, with the frozen response maps",
     "colour": "green"
    }
   ],
   "plain_title": "Keeping the whole-scene views next to the object windows gives only about a third of the gain at 1 % labels (about half at 3 %, most of it at 10 %), and the network's attention stays on the scene.",
   "one_line_why_colour": "Natural-image studies had already hinted that two object crops beat an object crop paired with a scene crop, but by a hair, and vision-transformer work says the opposite; ours is the first to show on radar, with a small network and a cross-dataset chip test, that the whole-scene views cost two thirds of the gain where labels are scarcest, with matching attention maps.",
   "status": "established (3 repetitions)",
   "date": "2026-11-19",
   "datasets": {
    "ssl_pool": "SARDet-100K scene pile, 94,034 scenes, with the standard two wide and eight small whole-scene views kept and object windows from two blobs per scene added",
    "finetune_set": "ATRNet-STAR labeled sets, 1 / 3 / 10 %, three repetitions",
    "test_set": "ATRNet-STAR official test set, 29,284 chips"
   },
   "purpose": "Is dropping the whole-scene views necessary, or would adding object windows to the normal views be enough (and safer)?",
   "compared": [
    {
     "a": "whole-scene views plus object windows",
     "b": "plain DINO on the same scenes",
     "why_fair": "same engine and pile; adds the object windows to the normal views"
    },
    {
     "a": "its random-place control (same-size windows at random spots, next to the scene views)",
     "b": "plain DINO",
     "why_fair": "same recipe, random places"
    },
    {
     "a": "whole-scene views plus object windows",
     "b": "object-window training (scene views dropped)",
     "why_fair": "both read against the same plain-DINO reference, so this is a side-by-side of two paired gains on one test"
    }
   ],
   "results": [
    {
     "row": "plain DINO on the scenes",
     "label": "",
     "method_id": "xa_dino",
     "test": "atrnet_acc",
     "values": [
      17.8,
      41.8,
      72.3
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "whole-scene views plus object windows",
     "label": "",
     "method_id": "xa_rso",
     "test": "atrnet_acc",
     "values": [
      20.2,
      45.7,
      73.4
     ],
     "metric": "accuracy, %",
     "splits": "1 %: 19.7 / 21.0 / 20.1"
    },
    {
     "row": "its random-place control",
     "label": "",
     "method_id": "xa_rsor",
     "test": "atrnet_acc",
     "values": [
      17.1,
      41.5,
      72.0
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "object-window training (scene views dropped), for contrast",
     "label": "",
     "method_id": "xa_ro",
     "test": "atrnet_acc",
     "values": [
      27.2,
      49.0,
      73.7
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "whole-scene views plus object windows",
     "label": "minus plain DINO",
     "test": "atrnet_acc",
     "values": [
      2.5,
      3.9,
      1.1
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +2.5 / +2.9 / +2.0; 3 %: +4.1 / +4.4 / +3.2; 10 %: +2.1 / +0.4 / +0.9",
     "sign_count": "positive on all three repetitions at every budget (9 of 9), but about a third of the object-only gain at 1 % (half at 3 %, most at 10 %)"
    },
    {
     "row": "its random-place control",
     "label": "minus plain DINO",
     "test": "atrnet_acc",
     "values": [
      -0.6,
      -0.3,
      -0.3
     ],
     "metric": "paired difference, points",
     "splits": "1 %: -0.2 / -0.6 / -1.1; 3 %: +0.3 / +0.5 / -1.9; 10 %: +1.0 / -0.3 / -1.6",
     "sign_count": "level with plain DINO (3 of 9 positive)"
    },
    {
     "row": "whole-scene views plus object windows",
     "label": "minus its random-place control",
     "test": "atrnet_acc",
     "values": [
      3.1,
      4.2,
      1.4
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +2.7 / +3.6 / +3.1; 3 %: +3.7 / +3.9 / +5.1; 10 %: +1.1 / +0.7 / +2.5",
     "sign_count": "positive on all three repetitions at every budget (9 of 9): the placement effect, diluted by the scene views"
    },
    {
     "row": "whole-scene views plus object windows",
     "label": "minus no self-supervised training",
     "test": "atrnet_acc",
     "values": [
      -0.5,
      2.3,
      1.7
     ],
     "metric": "paired difference, points",
     "sign_count": "7 of 9; still below the start at 1 % on two of three repetitions",
     "splits": "1 %: -1.1 / +0.2 / -0.6; 3 %: +2.7 / +3.2 / +1.0; 10 %: +2.2 / +1.6 / +1.2"
    },
    {
     "row": "object-window training (scene views dropped)",
     "label": "minus plain DINO, for contrast",
     "test": "atrnet_acc",
     "values": [
      9.4,
      7.1,
      1.4
     ],
     "metric": "paired difference, points",
     "sign_count": "positive on all three repetitions at every budget (9 of 9)"
    },
    {
     "row": "peak inside the vehicle box on chips, whole-scene views plus object windows (plain DINO 17.8 / 17.2 / 19.4; object-only 62.1 / 56.2 / 59.2)",
     "label": "",
     "test": "diagnostic",
     "values": [
      11.6,
      21.0,
      14.1
     ],
     "metric": "peak in box, % of 2,000 test chips (one value per repetition)"
    },
    {
     "row": "peak on an annotated object in whole scenes, whole-scene views plus object windows (plain DINO 7.6 / 11.1 / 10.6; object-only 28.7 / 33.3 / 31.3)",
     "label": "",
     "test": "diagnostic",
     "values": [
      17.3,
      17.5,
      21.3
     ],
     "metric": "peak on an annotated object, % of 1,500 test scenes (one value per repetition)"
    }
   ],
   "per_split": "Above plain DINO on all 9 comparisons but by about a third of the object-only gain at 1 %; above its own control on all 9 (+3.1 / +4.2 / +1.4); its control level with plain DINO (3 of 9 positive); against the start still below at 1 %.",
   "why": "Measured: the mixed version's maps look like plain DINO's; as long as the scene views are present the network keeps learning the scene. The control's random small windows next to scene views do nothing, so the small gain of the mixed version comes from the placement, only diluted.",
   "concluded": "Dropping the scene views is what makes the object windows count; the mixed version is kept as the experiment that shows why.",
   "caveats": "Same single archive as the main result; three repetitions; the mixed version costs twice the graphics-card time (10 against 5.3 graphics-card hours per run) because it runs two kinds of view through the network; must be stated as task- and domain-specific (whole-scene views hurt when the test is object chips cut from scene-centric data with a small convolutional network; vision-transformer results on object-centered photos go the other way); the control's differences against plain DINO are under two points.",
   "internal_names": "In our files this is called RegionDINO scene+object (XA regiondino_so, tracker id xa_rso) with regiondino_so_random (xa_rsor) as its control; study RegionSSL/RegionDINO_scene_object.",
   "prior_work": [
    {
     "name": "Mishra et al.",
     "what_they_showed": "two object crops 58.6 against object plus scene 58.1 OpenImages mAP",
     "link": "https://arxiv.org/html/2112.00319v1"
    },
    {
     "name": "Purushwalkam and Gupta",
     "what_they_showed": "training only on ground-truth boxes helps cropped-box evaluation and hurts full-image evaluation, the only analogue of 'placement matters for chips, not for scene tasks'",
     "link": "https://ar5iv.labs.arxiv.org/html/2007.13916"
    },
    {
     "name": "Coarse Is Better",
     "what_they_showed": "pseudo-object crops beat whole-image pretraining with a convolutional network",
     "link": "https://ar5iv.labs.arxiv.org/html/2306.04244"
    },
    {
     "name": "Counter-evidence from vision transformers, a different family of network designs (Two Global Crops; DINO; ODIS)",
     "what_they_showed": "replacing global views by local ones drops nearest-neighbor accuracy 72.4 to 47.0; dropping local crops costs 6.8 points; object-aware local windows lose to random context-rich ones when objects are centered",
     "link": "https://arxiv.org/html/2609.28187v1"
    }
   ],
   "links": [
    {
     "text": "classification table",
     "href": "classification.html"
    },
    {
     "text": "where the network looks",
     "href": "maps.html"
    }
   ],
   "figures": [
    "/file/SARDet_to_ATR/outputs/compare/response_maps_split1_web.jpg"
   ]
  },
  {
   "id": "object-windows-do-not-help-on-chip-pool",
   "chapter_id": "ch13-chip-pool",
   "conclusion_ids": [
    "c06"
   ],
   "colour": "green",
   "badges": [
    {
     "claim": "Object windows give nothing on a pile that is already chips (an explicit null)",
     "colour": "green",
     "note": "expected from natural-image work on tight crops; DINOSAR never reports the chip-only case"
    }
   ],
   "plain_title": "When the unlabeled pictures are already object chips, the object windows do not help: on the chip pile they are level with or two points below plain DINO.",
   "one_line_why_colour": "Nobody had published the case where the self-supervised pile is already object-centered chips; natural-image work predicts that forcing views even tighter onto a centered object only removes context, and that is what we see. This explicit null is the boundary that makes the whole story consistent.",
   "status": "established (3 repetitions)",
   "date": "2026-11-19",
   "datasets": {
    "ssl_pool": "ATRNet-STAR unlabeled chip pile, 65,387 chips of 128 pixels; the brightness rule proposes about 4 blobs per chip (median extent 16 pixels); views cut from the chip upscaled to 224 pixels",
    "finetune_set": "ATRNet-STAR labeled sets, 1 / 3 / 10 %, three repetitions (the same sets and seeds as chapter 7)",
    "test_set": "ATRNet-STAR official test set, 29,284 chips"
   },
   "purpose": "Does the object-window recipe also beat plain DINO when both practice on the chip pile? If it helps only on scenes, the paper must say so.",
   "compared": [
    {
     "a": "plain DINO run by the object-window engine",
     "b": "chapter 7's plain DINO",
     "why_fair": "a check that the engine reproduces the earlier result; only crop-recipe details differ"
    },
    {
     "a": "object windows, and whole-chip views plus object windows",
     "b": "plain DINO run by the same engine",
     "why_fair": "same engine, pile and seeds; only the views differ"
    },
    {
     "a": "each version",
     "b": "its random-place control",
     "why_fair": "same sizes, random places"
    }
   ],
   "results": [
    {
     "row": "plain DINO of chapter 7",
     "label": "",
     "method_id": "a1",
     "test": "atrnet_acc",
     "values": [
      35.1,
      55.9,
      77.6
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "plain DINO run by the object-window engine",
     "label": "",
     "method_id": "xi_dino",
     "test": "atrnet_acc",
     "values": [
      34.0,
      56.2,
      77.3
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "whole-chip views plus object windows",
     "label": "",
     "method_id": "xi_rso",
     "test": "atrnet_acc",
     "values": [
      33.8,
      55.8,
      77.1
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "its random-place control",
     "label": "",
     "method_id": "xi_rsor",
     "test": "atrnet_acc",
     "values": [
      33.9,
      54.8,
      77.1
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "object-window training (whole-chip views dropped)",
     "label": "",
     "method_id": "xi_ro",
     "test": "atrnet_acc",
     "values": [
      32.0,
      54.5,
      75.7
     ],
     "metric": "accuracy, %",
     "splits": "1 %: 30.5 / 32.9 / 32.6"
    },
    {
     "row": "its random-place control",
     "label": "",
     "method_id": "xi_ror",
     "test": "atrnet_acc",
     "values": [
      30.1,
      53.0,
      76.1
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "the engine's plain DINO",
     "label": "minus chapter 7's plain DINO",
     "test": "atrnet_acc",
     "values": [
      -1.1,
      0.3,
      -0.3
     ],
     "metric": "paired difference, points",
     "sign_count": "reproduces within a point"
    },
    {
     "row": "whole-chip views plus object windows",
     "label": "minus plain DINO by the engine",
     "test": "atrnet_acc",
     "values": [
      -0.2,
      -0.5,
      -0.2
     ],
     "metric": "paired difference, points",
     "splits": "1 %: -0.5 / -0.4 / +0.2; 3 %: -1.0 / -0.2 / -0.2; 10 %: +0.3 / 0.0 / -1.0",
     "sign_count": "level (2 of 9 positive, all within a point)"
    },
    {
     "row": "object-window training",
     "label": "minus plain DINO by the engine",
     "test": "atrnet_acc",
     "values": [
      -2.0,
      -1.8,
      -1.6
     ],
     "metric": "paired difference, points",
     "splits": "1 %: -3.6 / -0.7 / -1.8; 3 %: -2.1 / -1.4 / -1.9; 10 %: -1.6 / -1.6 / -1.6",
     "sign_count": "below on every repetition at every budget (0 of 9 positive)"
    },
    {
     "row": "the object-window control",
     "label": "minus plain DINO by the engine",
     "test": "atrnet_acc",
     "values": [
      -3.9,
      -3.3,
      -1.2
     ],
     "metric": "paired difference, points",
     "sign_count": "below on every repetition at every budget"
    },
    {
     "row": "object-window training",
     "label": "minus its random-place control (both on the chips)",
     "test": "atrnet_acc",
     "values": [
      1.9,
      1.5,
      -0.4
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +0.2 / +3.7 / +1.7; 3 %: +0.7 / +1.3 / +2.5; 10 %: -0.4 / -0.4 / -0.3",
     "sign_count": "6 of 9: placement still shows against random windows at 1 and 3 %, although both sit below plain DINO"
    },
    {
     "row": "whole-chip views plus object windows",
     "label": "minus its random-place control",
     "test": "atrnet_acc",
     "values": [
      -0.1,
      1.0,
      0.0
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +0.2 / -0.9 / +0.3; 3 %: -0.2 / +0.1 / +2.9; 10 %: +0.7 / +0.3 / -1.0",
     "sign_count": "5 of 9: a tie"
    },
    {
     "row": "peak inside the vehicle box, plain DINO on the chips (the engine's version)",
     "label": "",
     "test": "diagnostic",
     "values": [
      83.7,
      83.2,
      81.0
     ],
     "metric": "peak in box, % of 2,000 test chips (one value per repetition)"
    },
    {
     "row": "peak inside the vehicle box, object-window training on the chips",
     "label": "",
     "test": "diagnostic",
     "values": [
      42.9,
      42.6,
      54.5
     ],
     "metric": "peak in box, % (one value per repetition)"
    }
   ],
   "per_split": "The object-only version is below plain DINO on all 9 comparisons (by 1.6 to 2.0 on average); the mixed version is level (2 of 9 positive, all within a point).",
   "why": "Measured: on a 128-pixel chip the brightness blobs are fragments of the vehicle plus clutter (the rule paints part of the vehicle on 99 % of chips but covers the generous annotation box only 36 % of the time), so object windows cut from a chip remove context the chip already had; plain DINO on chips already looks at the vehicle (81 to 84 % peak in box), and the object windows lower that to 43 to 55 %. There was nothing to fix.",
   "concluded": "The method is for scene archives, not chip piles: when every picture is already an object chip, cutting windows inside it only throws away context. The paper says so explicitly, and the chip-pile result makes the scene-versus-chip story consistent.",
   "caveats": "Views on chips are cut from the chip upscaled to 224 pixels, so the window-size ratios differ from the scene runs; the engine's plain DINO reproduces chapter 7 within a point, which validates the comparison.",
   "internal_names": "In our files these are the XI rows (arm I): XI DINO (suite recipe) on ATRNet (tracker id xi_dino), XI RegionDINO object-only (xi_ro), XI RegionDINO scene+object (xi_rso), controls xi_ror and xi_rsor; study RegionSSL/DINO_reference; regions file regions_atrnet.npz.",
   "prior_work": [
    {
     "name": "ORL; UniVIP; Coarse Is Better; ODIS (natural images)",
     "what_they_showed": "tight ground-truth boxes do worse than loose proposals (85.4 against 86.7; 58.5 against 60.2; 66.9 against 69.5); object-aware crops lose when objects are centered",
     "link": "https://ar5iv.labs.arxiv.org/html/2306.04244"
    },
    {
     "name": "DINOSAR",
     "what_they_showed": "never reports the chip-only case",
     "link": "https://github.com/kenanking/DINOSAR"
    }
   ],
   "links": [
    {
     "text": "classification table",
     "href": "classification.html"
    },
    {
     "text": "where the network looks",
     "href": "maps.html"
    }
   ],
   "figures": [
    "/file/RegionSSL/outputs/chip_lab/chips_128.png",
    "/file/SARDet_to_ATR/outputs/compare/response_maps_split1_web.jpg"
   ]
  },
  {
   "id": "detection-small-windows-help-placement-does-not",
   "chapter_id": "ch14-detection",
   "conclusion_ids": [
    "c08"
   ],
   "colour": "yellow",
   "badges": [
    {
     "claim": "Self-supervised training on this archive helps its own detection by about a point",
     "colour": "red",
     "note": "Pu and Xu +1.3 mAP points; DINOSAR +1.06 mAP points, without a same-size control"
    },
    {
     "claim": "Placement matters only for transfer to object chips, not for same-dataset detection (the control gains the same)",
     "colour": "green"
    }
   ],
   "plain_title": "On the detection task of the same archive, object-window training is the first method to gain more than a point at every label budget, but random windows of the same sizes gain just as much: small windows help, their placement does not.",
   "one_line_why_colour": "Others had shown that self-supervised training on this archive helps its own detection by about a point, and the content-aware-crop paper reports a similar gain without a same-size control; ours adds the control that shows the detection gain comes from small crops and exposure to the archive, not from where the crops sit.",
   "status": "established (3 repetitions)",
   "date": "2026-11-20",
   "datasets": {
    "ssl_pool": "SARDet-100K scene pile, 94,034 scenes (the same networks as the chip transfer)",
    "finetune_set": "the standard box-drawing add-on (a 'detector head', published name Faster R-CNN) fine-tuned on 1 / 3 / 10 % of the official training images (962 / 2,841 / 9,460 scenes on repetition 1), the best pass picked on a fixed set of 2,000 labeled images kept aside for that choice",
    "test_set": "SARDet-100K official test set, 11,613 scenes, 6 classes; metric mAP, the standard detection score, in points from 0 to 100: a found box counts when it overlaps the true box enough, and the score averages over lenient and strict overlap requirements"
   },
   "purpose": "Does the object-window gain carry over to the task the archive was made for, and is placement still what matters when the test is on the same dataset?",
   "compared": [
    {
     "a": "every method",
     "b": "no self-supervised training",
     "why_fair": "the same box-drawing add-on with the same starting values, the same data order, labeled sets and test; only the practiced network differs; the detection comparison script compares every method with the ImageNet start"
    },
    {
     "a": "object-window training",
     "b": "its random-place control",
     "why_fair": "same window sizes, random places; read as the difference of two paired gains"
    }
   ],
   "results": [
    {
     "row": "no self-supervised training",
     "label": "",
     "method_id": "d_base",
     "test": "sardet_map",
     "values": [
      15.7,
      21.3,
      28.5
     ],
     "metric": "mAP points",
     "splits": "1 %: 15.3 / 15.5 / 16.1"
    },
    {
     "row": "object-window training",
     "label": "",
     "method_id": "d_ro",
     "test": "sardet_map",
     "values": [
      17.3,
      22.7,
      29.8
     ],
     "metric": "mAP points",
     "splits": "1 %: 17.1 / 17.0 / 17.9"
    },
    {
     "row": "its random-place control",
     "label": "",
     "method_id": "d_ror",
     "test": "sardet_map",
     "values": [
      17.5,
      22.9,
      29.6
     ],
     "metric": "mAP points",
     "splits": "1 %: 17.0 / 17.5 / 17.9"
    },
    {
     "row": "whole-scene views plus object windows",
     "label": "",
     "method_id": "d_rso",
     "test": "sardet_map",
     "values": [
      16.9,
      22.3,
      28.9
     ],
     "metric": "mAP points"
    },
    {
     "row": "its control",
     "label": "",
     "method_id": "d_rsor",
     "test": "sardet_map",
     "values": [
      16.3,
      22.2,
      29.2
     ],
     "metric": "mAP points"
    },
    {
     "row": "plain DINO",
     "label": "",
     "method_id": "d_dino",
     "test": "sardet_map",
     "values": [
      16.0,
      21.6,
      28.3
     ],
     "metric": "mAP points"
    },
    {
     "row": "LeJEPA",
     "label": "",
     "method_id": "d_lejepa",
     "test": "sardet_map",
     "values": [
      16.8,
      21.5,
      27.6
     ],
     "metric": "mAP points"
    },
    {
     "row": "SparK",
     "label": "",
     "method_id": "d_spark",
     "test": "sardet_map",
     "values": [
      16.4,
      21.9,
      29.2
     ],
     "metric": "mAP points"
    },
    {
     "row": "the metadata-grouped variant",
     "label": "",
     "method_id": "d_cond",
     "test": "sardet_map",
     "values": [
      15.9,
      21.6,
      28.3
     ],
     "metric": "mAP points"
    },
    {
     "row": "object-window training",
     "label": "minus no self-supervised training",
     "test": "sardet_map",
     "values": [
      1.6,
      1.4,
      1.2
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +1.7 / +1.5 / +1.7; 3 %: +2.0 / +0.9 / +1.4; 10 %: +1.2 / +1.4 / +1.1",
     "sign_count": "positive on every repetition at every budget (9 of 9)"
    },
    {
     "row": "its random-place control",
     "label": "minus no self-supervised training",
     "test": "sardet_map",
     "values": [
      1.8,
      1.6,
      1.0
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +1.7 / +1.9 / +1.7; 3 %: +1.6 / +1.4 / +1.8; 10 %: +1.0 / +1.0 / +1.1",
     "sign_count": "positive on every repetition at every budget (9 of 9)"
    },
    {
     "row": "the control",
     "label": "minus object-window training",
     "test": "sardet_map",
     "values": [
      0.2,
      0.2,
      -0.2
     ],
     "metric": "paired difference, points",
     "sign_count": "the same amount"
    },
    {
     "row": "whole-scene views plus object windows",
     "label": "minus no self-supervised training",
     "test": "sardet_map",
     "values": [
      1.2,
      1.0,
      0.3
     ],
     "metric": "paired difference, points",
     "sign_count": "8 of 9, with one exact tie at 10 % on repetition 1 (0.0 / +0.4 / +0.6)"
    },
    {
     "row": "plain DINO",
     "label": "minus no self-supervised training",
     "test": "sardet_map",
     "values": [
      0.3,
      0.3,
      -0.2
     ],
     "metric": "paired difference, points",
     "sign_count": "7 of 9 (one of them +0.04, effectively zero)"
    },
    {
     "row": "LeJEPA",
     "label": "minus no self-supervised training",
     "test": "sardet_map",
     "values": [
      1.1,
      0.2,
      -1.0
     ],
     "metric": "paired difference, points",
     "sign_count": "6 of 9"
    },
    {
     "row": "SparK",
     "label": "minus no self-supervised training",
     "test": "sardet_map",
     "values": [
      0.7,
      0.6,
      0.7
     ],
     "metric": "paired difference, points",
     "sign_count": "positive on every repetition at every budget (9 of 9)"
    }
   ],
   "per_split": "Object-window training beats the start on all 9 comparisons; so does its control, by the same amount (control minus method +0.2 / +0.2 / -0.2); every plain method stays within about a point of the start.",
   "why": "Measured: the control with identical window sizes at random places gains the same, so on this task the win is small object-sized crops instead of whole scenes; on the chip transfer (chapter 11) placement carried two thirds. Two effects are separated: window size helps whenever the training pictures are scenes (detection and transfer alike); placement matters only when the test is object chips from another dataset. Chapter 13 maps the size effect.",
   "concluded": "A modest but consistent detection gain (+1.2 to +1.6 points at every budget) from training on small windows of the scenes; the brightness-rule placement adds nothing for detection on the same dataset. Placement is a cross-dataset chip effect, not a universal one.",
   "caveats": "Gains of one to two points on three repetitions; fine-tune seed noise checked once (about one point); the detector fine-tune costs about 12 hours per job, so later studies ran detection on one repetition only.",
   "internal_names": "In our files this is called the SARDet detection suite, rows RegionDINO_object:regiondino_o and its random control (tracker ids d_ro, d_ror, d_rso, d_rsor); compare table SARDet/compare/outputs/20261122-181618/summary.md; page detection.html.",
   "prior_work": [
    {
     "name": "Pu and Xu",
     "what_they_showed": "+1.3 mAP points from a masked (SparK) model on this archive",
     "link": "https://arxiv.org/html/2501.11249"
    },
    {
     "name": "DINOSAR",
     "what_they_showed": "+1.06 mAP points on SARDet-100K from content-aware crops, no same-size control",
     "link": "https://github.com/kenanking/DINOSAR"
    },
    {
     "name": "SoCo",
     "what_they_showed": "random boxes 41.4 against selective-search boxes (a classic rule for proposing object boxes) 41.6 mAP points",
     "link": "https://ar5iv.labs.arxiv.org/html/2106.02637"
    },
    {
     "name": "Purushwalkam and Gupta",
     "what_they_showed": "the only published analogue of 'placement matters for object chips, not for scene-level tasks'",
     "link": "https://ar5iv.labs.arxiv.org/html/2007.13916"
    }
   ],
   "links": [
    {
     "text": "detection table",
     "href": "detection.html"
    },
    {
     "text": "conclusions",
     "href": "conclusions.html"
    }
   ],
   "figures": [
    "/file/SARDet/compare/outputs/20261120-103659/detection_samples_1pct_split1_web.jpg"
   ]
  },
  {
   "id": "window-size-sweep",
   "chapter_id": "ch15-size",
   "conclusion_ids": [
    "c10"
   ],
   "colour": "yellow",
   "colour_note": "yellow because the size curve was already known; the separation of size from placement is the new part (green badge)",
   "badges": [
    {
     "claim": "Gain rises with window size up to about 256 pixels of a 512-pixel frame and then flattens",
     "colour": "red",
     "note": "a best crop size around a quarter of the picture is known from several natural-image papers"
    },
    {
     "claim": "Size and placement varied separately: blob-placed windows stay about 5 points above the best fixed size on the ATRNet-STAR chip test, and nothing above it for same-archive detection",
     "colour": "green",
     "note": "no published design varies size and placement independently; no sweep with an object-chip endpoint"
    },
    {
     "claim": "Even whole-frame windows with the small-view recipe (18 small views, no large view) beat standard views by about 4 points on these scenes",
     "colour": "yellow",
     "note": "crop-scale effects for small networks are known"
    }
   ],
   "plain_title": "Sweeping the training-window size from 32 to 512 pixels shows the gain rising up to about 256 pixels, but windows placed on bright blobs stay five points above the best fixed size: size and placement are two separate levers.",
   "one_line_why_colour": "That there is a best crop size, around a quarter of the picture, is known from several natural-image papers; what nobody had done is vary size and placement separately, and our sweep shows placement is a second factor worth about 5 points on top of the best fixed size, on the cross-dataset chip test but not on same-dataset detection.",
   "status": "established for the ATRNet-STAR chip test (3 repetitions); one repetition for detection",
   "date": "2026-11-22",
   "datasets": {
    "ssl_pool": "SARDet-100K scene pile, 94,034 scenes, with random square windows of one fixed size (32 / 64 / 128 / 256 / 512 pixels in the 512-pixel frame), everything else as the object-window recipe (18 views per picture, same steps and optimizer); 15 new runs (5 sizes x 3 repetitions)",
    "finetune_set": "ATRNet-STAR labeled sets (1 / 3 / 10 %, three repetitions); the detection labeled sets on repetition 1 only",
    "test_set": "ATRNet-STAR official test set (29,284 chips); the SARDet-100K official SARDet-100K detection test set (repetition 1)"
   },
   "purpose": "Two things are mixed in object-window training, small windows and windows on objects; detection said only size matters there, the chip transfer said placement carries two thirds. Is there a best size, and does the curve ever reach the blob-placed version?",
   "compared": [
    {
     "a": "each fixed window size",
     "b": "plain DINO on the same scenes (ATRNet-STAR chip test)",
     "why_fair": "same pile and steps; the comparison script compares every window-size result with plain DINO"
    },
    {
     "a": "each fixed window size",
     "b": "no self-supervised training (detection test)",
     "why_fair": "the detection comparison script compares every result with the ImageNet start"
    },
    {
     "a": "the five sizes as a curve",
     "b": "object-window training and its random-place control as marked points",
     "why_fair": "they share pile, steps, view counts and sizes; they are reference points on the same axis, not re-runs"
    }
   ],
   "results": [
    {
     "row": "32-pixel windows",
     "label": "",
     "method_id": "xa_vs32",
     "test": "atrnet_acc",
     "values": [
      18.3,
      42.6,
      72.3
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "64-pixel windows",
     "label": "",
     "method_id": "xa_vs64",
     "test": "atrnet_acc",
     "values": [
      20.0,
      44.3,
      72.5
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "128-pixel windows",
     "label": "",
     "method_id": "xa_vs128",
     "test": "atrnet_acc",
     "values": [
      21.4,
      46.8,
      73.2
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "256-pixel windows",
     "label": "",
     "method_id": "xa_vs256",
     "test": "atrnet_acc",
     "values": [
      22.6,
      46.6,
      73.6
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "512-pixel windows (the whole frame)",
     "label": "",
     "method_id": "xa_vs512",
     "test": "atrnet_acc",
     "values": [
      22.0,
      45.6,
      73.2
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "plain DINO on the scenes (the reference)",
     "label": "",
     "method_id": "xa_dino",
     "test": "atrnet_acc",
     "values": [
      17.8,
      41.8,
      72.3
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "object-window training (blob-placed)",
     "label": "",
     "method_id": "xa_ro",
     "test": "atrnet_acc",
     "values": [
      27.2,
      49.0,
      73.7
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "its random-place control",
     "label": "",
     "method_id": "xa_ror",
     "test": "atrnet_acc",
     "values": [
      20.9,
      45.4,
      72.7
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "32-pixel windows",
     "label": "minus plain DINO",
     "test": "atrnet_acc",
     "values": [
      0.6,
      0.7,
      0.0
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +1.4 / -0.4 / +0.7",
     "sign_count": "6 of 9, mixed signs"
    },
    {
     "row": "64-pixel windows",
     "label": "minus plain DINO",
     "test": "atrnet_acc",
     "values": [
      2.2,
      2.5,
      0.2
     ],
     "metric": "paired difference, points",
     "sign_count": "8 of 9"
    },
    {
     "row": "128-pixel windows",
     "label": "minus plain DINO",
     "test": "atrnet_acc",
     "values": [
      3.7,
      4.9,
      0.9
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +5.6 / +2.5 / +3.0"
    },
    {
     "row": "256-pixel windows",
     "label": "minus plain DINO",
     "test": "atrnet_acc",
     "values": [
      4.9,
      4.7,
      1.3
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +4.8 / +4.9 / +4.9",
     "sign_count": "positive on every repetition at every budget (9 of 9)"
    },
    {
     "row": "512-pixel windows",
     "label": "minus plain DINO",
     "test": "atrnet_acc",
     "values": [
      4.3,
      3.7,
      0.9
     ],
     "metric": "paired difference, points"
    },
    {
     "row": "object-window training (blob-placed)",
     "label": "minus plain DINO",
     "test": "atrnet_acc",
     "values": [
      9.4,
      7.1,
      1.4
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +10.5 / +9.3 / +8.5",
     "sign_count": "positive on every repetition at every budget (9 of 9); about 5 points above the best fixed size at 1 % on every repetition"
    },
    {
     "row": "random-place control",
     "label": "minus plain DINO",
     "test": "atrnet_acc",
     "values": [
      3.2,
      3.6,
      0.5
     ],
     "metric": "paired difference, points",
     "sign_count": "8 of 9"
    },
    {
     "row": "no self-supervised training, repetition 1",
     "label": "",
     "method_id": "d_base",
     "test": "sardet_map",
     "values": [
      15.3,
      20.7,
      28.4
     ],
     "metric": "mAP points (repetition 1)"
    },
    {
     "row": "32-pixel windows, repetition 1",
     "label": "",
     "method_id": "d_vs32",
     "test": "sardet_map",
     "values": [
      15.9,
      21.4,
      28.4
     ],
     "metric": "mAP points (repetition 1)"
    },
    {
     "row": "64-pixel windows, repetition 1",
     "label": "",
     "method_id": "d_vs64",
     "test": "sardet_map",
     "values": [
      17.0,
      21.6,
      28.3
     ],
     "metric": "mAP points (repetition 1)"
    },
    {
     "row": "128-pixel windows, repetition 1",
     "label": "",
     "method_id": "d_vs128",
     "test": "sardet_map",
     "values": [
      17.3,
      22.2,
      29.4
     ],
     "metric": "mAP points (repetition 1)"
    },
    {
     "row": "256-pixel windows, repetition 1",
     "label": "",
     "method_id": "d_vs256",
     "test": "sardet_map",
     "values": [
      17.5,
      22.2,
      29.7
     ],
     "metric": "mAP points (repetition 1)"
    },
    {
     "row": "512-pixel windows (the whole frame), repetition 1",
     "label": "",
     "method_id": "d_vs512",
     "test": "sardet_map",
     "values": [
      17.0,
      22.1,
      28.7
     ],
     "metric": "mAP points (repetition 1)"
    },
    {
     "row": "32-pixel windows, detection",
     "label": "minus no self-supervised training (repetition 1)",
     "method_id": "d_vs32",
     "test": "sardet_map",
     "values": [
      0.5,
      0.7,
      0.1
     ],
     "metric": "paired difference, points (one repetition)"
    },
    {
     "row": "64-pixel windows, detection",
     "label": "minus no self-supervised training (repetition 1)",
     "method_id": "d_vs64",
     "test": "sardet_map",
     "values": [
      1.7,
      0.9,
      -0.1
     ],
     "metric": "paired difference, points (one repetition)"
    },
    {
     "row": "128-pixel windows, detection",
     "label": "minus no self-supervised training (repetition 1)",
     "method_id": "d_vs128",
     "test": "sardet_map",
     "values": [
      1.9,
      1.4,
      1.1
     ],
     "metric": "paired difference, points (one repetition)"
    },
    {
     "row": "256-pixel windows, detection",
     "label": "minus no self-supervised training (repetition 1)",
     "method_id": "d_vs256",
     "test": "sardet_map",
     "values": [
      2.1,
      1.4,
      1.3
     ],
     "metric": "paired difference, points (one repetition)"
    },
    {
     "row": "512-pixel windows, detection",
     "label": "minus no self-supervised training (repetition 1)",
     "method_id": "d_vs512",
     "test": "sardet_map",
     "values": [
      1.6,
      1.3,
      0.3
     ],
     "metric": "paired difference, points (one repetition)"
    },
    {
     "row": "object-window training, detection",
     "label": "minus no self-supervised training (three repetitions)",
     "method_id": "d_ro",
     "test": "sardet_map",
     "values": [
      1.6,
      1.4,
      1.2
     ],
     "metric": "paired difference, points",
     "sign_count": "positive on every repetition at every budget (9 of 9); on repetition 1 alone +1.7 / +2.0 / +1.2"
    },
    {
     "row": "random-place control, detection",
     "label": "minus no self-supervised training (three repetitions)",
     "method_id": "d_ror",
     "test": "sardet_map",
     "values": [
      1.8,
      1.6,
      1.0
     ],
     "metric": "paired difference, points",
     "sign_count": "positive on every repetition at every budget (9 of 9); on repetition 1 alone +1.7 / +1.6 / +1.0"
    }
   ],
   "per_split": "The 256-pixel point beats plain DINO on all 9 ATRNet-STAR chip comparisons; the 32-pixel point is near zero (6 of 9, mixed signs); the blob-placed version is about 5 points above the best fixed size at 1 % on every repetition. Detection is one repetition and is not repeated.",
   "why": "Three measured readings. Even whole-frame windows run through this recipe (18 small views, no 224-pixel whole-scene view) beat plain DINO by about 4 points on the ATRNet-STAR chips, so the recipe itself is better than standard crops on these scenes. The size curve rises to 128 to 256 pixels and flattens; 32-pixel windows give almost nothing. The blob-placed version sits about 5 points above the best fixed size on the ATRNet-STAR chips, so placement is a second, separate lever there; on detection the curve's top equals the blob-placed version and its control. Design caveat: window size and magnification are bundled because the view pixel size stays 96 / 64 (a 10-pixel ship becomes 2 pixels in a 512-pixel window); the 32-pixel point did not reproduce the random control (+0.6 against +3.2), so the control's mixture of sizes, with its tail of larger windows, carries part of its gain.",
   "concluded": "Window size matters up to about a quarter of the scene, and then placement on bright blobs is worth as much again when the test is object chips from another dataset. Fixed-size windows never reach the blob-placed version.",
   "caveats": "Detection on one repetition only; extent and magnification bundled (a constant-resolution point was designed, not run); the 32-pixel and 512-pixel ends are clamped by the recipe's floors; ATRNet-STAR chip gains at 10 % are within about a point. The detection summary prints the 64-pixel gain at 1 % as +1.7; the sweep's own analysis file prints +1.6 (computed before rounding).",
   "internal_names": "In our files this is called the ViewScale study, rows e32 / e64 / e128 / e256 / e512 (tracker ids xa_vs32 .. xa_vs512; detection d_vs32 .. d_vs512); outputs/analysis/curve.csv and curve.png.",
   "prior_work": [
    {
     "name": "DINO; SSLight; the 2026 fixed-scale sweep; InfoMin; SatDINO",
     "what_they_showed": "a best crop fraction around 0.24 to 0.4 of the picture; for this network the best crop scales lie in 0.3 to 0.4; none of them moves placement",
     "link": "https://ar5iv.labs.arxiv.org/html/2210.02808"
    },
    {
     "name": "Jha and Tuytelaars",
     "what_they_showed": "say explicitly that no paper varies size and placement independently",
     "link": "https://arxiv.org/html/2409.18228"
    },
    {
     "name": "MA3E (remote sensing)",
     "what_they_showed": "the only crop-position control in remote sensing: +0.15 mAP, called limited by its authors",
     "link": "https://arxiv.org/html/2408.01946v1"
    }
   ],
   "links": [
    {
     "text": "classification table",
     "href": "classification.html"
    },
    {
     "text": "detection table",
     "href": "detection.html"
    },
    {
     "text": "conclusions",
     "href": "conclusions.html"
    }
   ],
   "figures": [
    "/file/ViewScale/outputs/analysis/curve.png"
   ]
  },
  {
   "id": "foundation-model-finder-ties-the-rule",
   "chapter_id": "ch16-big-model",
   "conclusion_ids": [
    "c11"
   ],
   "colour": "green",
   "badges": [
    {
     "claim": "A frozen (its numbers never change) radar foundation model's attention as region finder equals the brightness rule on the three tests that can tell (the ATRNet-STAR chips from two archives and the FAIR-CSAR chips) and is within noise on one detection repetition; the SARDet-100K chips cannot tell",
     "colour": "green"
    },
    {
     "claim": "Both finders beat their own same-size random windows at 1 % labels on the ATRNet-STAR chip test (from SARDet-100K by 6.3 and 6.9 points; from FAIR-CSAR by 2.8 and 3.4), so placement matters while the finder's precision does not",
     "colour": "green",
     "note": "on the FAIR-CSAR chips the SARMAE finder beats its control (+3.5) but the brightness rule does not (-0.2 at 1 %)"
    }
   ],
   "plain_title": "Letting a large pretrained radar model choose where the object windows go does not beat the cheap brightness rule, although both beat random placement by six to seven points.",
   "one_line_why_colour": "Nobody has used a radar foundation model as a frozen region finder for another model's self-supervised views, and nobody in any domain has compared a learned finder against a pixel rule and found them equal; the result says the expensive helper is not needed for this job, which is exactly what a compact-model paper wants.",
   "status": "established (ATRNet-STAR chips 3 repetitions; detection one repetition; SARDet-100K chips 3 repetitions); ties the rule on the ATRNet-STAR chips from both archives and on the FAIR-CSAR chips after chapters 17 and 19, within noise on one detection repetition; closed as a finder question after chapter 21",
   "date": "2026-11-22",
   "datasets": {
    "ssl_pool": "SARDet-100K scene pile, 94,034 scenes, with regions from the frozen foundation model's attention (top 2 % of the map, connected blobs, at least 12 pixels, at most 20 per scene; 1.84 million regions, median extent 16 pixels, 95 % below 44), computed once; the model is never fine-tuned and never used at test time",
    "finetune_set": "ATRNet-STAR labeled sets (three repetitions), the detection labeled sets (one repetition) and the easy-chip labeled sets (three repetitions)",
    "test_set": "ATRNet-STAR official test set (29,284 chips); the SARDet-100K detection test set (one repetition); the 24,000 clean easy-test chips"
   },
   "purpose": "If better pointing gives a better small network, the method needs the big model; if not, the cheap rule is enough and the method stays teacher-free.",
   "compared": [
    {
     "a": "SARMAE windows",
     "b": "brightness-rule windows",
     "why_fair": "same recipe, pile, steps, view counts and sizes; only the region file differs"
    },
    {
     "a": "SARMAE windows",
     "b": "random windows of the big model's sizes",
     "why_fair": "its own size-matched control; the rule's control would not match because the big model's boxes have a different size mix (median 16 against 10 pixels across, about two and a half times the area, with a shorter tail: 95 % below 44 against 70 pixels)"
    },
    {
     "a": "SARMAE windows",
     "b": "plain DINO on the same scenes",
     "why_fair": "same pile and test"
    }
   ],
   "results": [
    {
     "row": "object windows placed by the big model",
     "label": "",
     "method_id": "xa_rot",
     "test": "atrnet_acc",
     "values": [
      25.3,
      49.0,
      73.5
     ],
     "metric": "accuracy, %",
     "splits": "1 %: 25.9 / 24.8 / 25.2"
    },
    {
     "row": "object windows placed by the brightness rule",
     "label": "",
     "method_id": "xa_ro",
     "test": "atrnet_acc",
     "values": [
      27.2,
      49.0,
      73.7
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "random windows of the big model's sizes (its control)",
     "label": "",
     "method_id": "xa_rotr",
     "test": "atrnet_acc",
     "values": [
      18.4,
      42.5,
      72.5
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "plain DINO on the scenes",
     "label": "",
     "method_id": "xa_dino",
     "test": "atrnet_acc",
     "values": [
      17.8,
      41.8,
      72.3
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "SARMAE windows",
     "label": "minus brightness-rule windows",
     "test": "atrnet_acc",
     "values": [
      -1.9,
      0.0,
      -0.2
     ],
     "metric": "paired difference, points",
     "splits": "1 %: -1.7 / -2.6 / -1.4; 3 %: +0.1 / -0.2 / +0.2; 10 %: -0.6 / -0.1 / +0.1",
     "sign_count": "3 of 9 positive: slightly behind at 1 % on all three repetitions, a tie at 3 and 10 %"
    },
    {
     "row": "SARMAE windows",
     "label": "minus their own random-place control",
     "test": "atrnet_acc",
     "values": [
      6.9,
      6.6,
      1.0
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +7.4 / +6.9 / +6.4; 3 %: +6.4 / +6.2 / +7.1; 10 %: +0.4 / +1.0 / +1.7",
     "sign_count": "positive on every repetition at every budget (9 of 9)"
    },
    {
     "row": "SARMAE windows",
     "label": "minus plain DINO",
     "test": "atrnet_acc",
     "values": [
      7.5,
      7.1,
      1.2
     ],
     "metric": "paired difference, points",
     "sign_count": "positive on every repetition at every budget (9 of 9)"
    },
    {
     "row": "no self-supervised training, repetition 1",
     "label": "",
     "method_id": "d_base",
     "test": "sardet_map",
     "values": [
      15.3,
      20.7,
      28.4
     ],
     "metric": "mAP points (repetition 1)"
    },
    {
     "row": "brightness-rule windows, repetition 1",
     "label": "",
     "method_id": "d_ro",
     "test": "sardet_map",
     "values": [
      17.1,
      22.7,
      29.6
     ],
     "metric": "mAP points (repetition 1)"
    },
    {
     "row": "SARMAE windows, repetition 1",
     "label": "",
     "method_id": "d_rot",
     "test": "sardet_map",
     "values": [
      16.9,
      22.5,
      29.8
     ],
     "metric": "mAP points (repetition 1)"
    },
    {
     "row": "the SARMAE finder's random-place control, repetition 1",
     "label": "",
     "method_id": "d_rotr",
     "test": "sardet_map",
     "values": [
      16.2,
      21.8,
      28.9
     ],
     "metric": "mAP points (repetition 1)"
    },
    {
     "row": "SARMAE windows",
     "label": "minus brightness-rule windows (detection, repetition 1)",
     "test": "sardet_map",
     "values": [
      -0.2,
      -0.2,
      0.2
     ],
     "metric": "paired difference, points (one repetition)"
    },
    {
     "row": "the SARMAE finder's random-place control",
     "label": "minus no self-supervised training (detection, repetition 1)",
     "test": "sardet_map",
     "values": [
      0.8,
      1.1,
      0.5
     ],
     "metric": "paired difference, points (one repetition); the brightness-size control gains +1.7 / +1.6 / +1.0 on the same repetition"
    },
    {
     "row": "SARMAE windows",
     "label": "",
     "method_id": "c_rot",
     "test": "sardet_chip_mpc",
     "values": [
      82.0,
      91.4,
      97.2
     ],
     "metric": "mean per-class accuracy, %"
    },
    {
     "row": "brightness-rule windows",
     "label": "",
     "method_id": "c_ro",
     "test": "sardet_chip_mpc",
     "values": [
      82.4,
      91.9,
      96.8
     ],
     "metric": "mean per-class accuracy, %"
    },
    {
     "row": "the SARMAE finder's random-place control",
     "label": "",
     "method_id": "c_rotr",
     "test": "sardet_chip_mpc",
     "values": [
      80.4,
      90.2,
      96.8
     ],
     "metric": "mean per-class accuracy, %"
    },
    {
     "row": "SARMAE windows",
     "label": "minus brightness-rule windows (SARDet-100K chips)",
     "test": "sardet_chip_mpc",
     "values": [
      -0.4,
      -0.5,
      0.4
     ],
     "metric": "paired difference, points",
     "sign_count": "a null; the repetition spread on this test is 2 to 4 points"
    },
    {
     "row": "finder statistics on 300 annotated scenes: annotated boxes reached, the big model",
     "label": "",
     "test": "diagnostic",
     "values": [
      57.3,
      null,
      null
     ],
     "metric": "% (one value); region centers on an annotated object 12.3 %; regions per scene 17.5; extent median 16 pixels, 95 % below 44"
    },
    {
     "row": "finder statistics on 300 annotated scenes: annotated boxes reached, the brightness rule",
     "label": "",
     "test": "diagnostic",
     "values": [
      59.9,
      null,
      null
     ],
     "metric": "% (one value); region centers on an annotated object 6.2 %; regions per scene 29.5; extent median 10 pixels, 95 % below 70"
    }
   ],
   "per_split": "Against the rule: slightly worse at 1 % on all three repetitions, a tie at 3 and 10 % (3 of 9 positive). Against its own control: better on all 9 comparisons by 6 to 7 points at 1 and 3 %. Detection (one repetition) and the SARDet-100K chip test agree (ties within noise). Later: a tie on the FAIR-CSAR chips (chapter 17) and from FAIR-CSAR (chapter 19), where it beats its own control on all 9.",
   "why": "Measured: twice the precision about annotated objects with the same reach buys nothing; measured: placement still matters (the SARMAE windows beat their control by 7 points, the rule beats its own by 6). What the windows need is label-free bright structure, which the cheap rule already finds. Side note consistent with chapter 13: the SARMAE-size control (shorter size tail, 95 % below 44 pixels) gains less than the brightness-size control (tail to 70 pixels), so the larger windows in the tail carry part of a random control's gain.",
   "concluded": "A smarter, far more expensive region finder does not transfer better; the method stays cheap and teacher-free. The planned follow-up (distilling the big model's features into the small one) was not built because the finder question was answered.",
   "caveats": "The foundation model's own pretraining pile contains SARDet-100K (unlabeled), so the big model had already seen SARDet-100K's pictures during its own pretraining and the SARDet-100K detection test is not a clean test for it; the ATRNet-STAR chip transfer is the clean test (the big model never saw ATRNet-STAR or FAIR-CSAR). Detection on one repetition, no repeat. A tie within about two points on three repetitions is 'no difference detected', not proof of equality. The model's second kind of map (token norm) reached only 12 % of boxes and was dropped at the finder stage. Cost: 3 to 4 hours on one graphics card to propose regions for the pile.",
   "internal_names": "In our files this is called the TeacherRegions study: XA RegionDINO object-only, teacher regions (tracker id xa_rot) and teacher-size random windows (xa_rotr); the SARMAE ViT-B/16 attention (CLS attention, zoom 2, top 2 %) is the finder; detection rows TeacherRegions:regiondino_o_teacher (d_rot, d_rotr); chip rows regiondino_o_teacher / _random (c_rot, c_rotr).",
   "prior_work": [
    {
     "name": "Coarse Is Better",
     "what_they_showed": "a near-random grid 68.1 against ground-truth boxes 66.9 against learned proposals 69.5; the objectness-scoring network 'is not strictly necessary'",
     "link": "https://ar5iv.labs.arxiv.org/html/2306.04244"
    },
    {
     "name": "Addepalli et al.",
     "what_they_showed": "saliency crops (crops chosen with a map of the eye-catching spots) give +3.08 on ImageNet-100 (a 100-class photo dataset), a gain that vanishes once the saliency model's training cost is charged",
     "link": "https://ar5iv.labs.arxiv.org/html/2210.09866"
    },
    {
     "name": "The 2025 AFRL status report",
     "what_they_showed": "masked-image foundation models do not perform well as fixed feature extractors",
     "link": "https://arxiv.org/html/2509.21722"
    },
    {
     "name": "SlotSAR, SURGE, LightKD-SAR, SARMAE, A-squared",
     "what_they_showed": "the nearest uses of frozen radar foundation models: feature extraction, slot attention (a way of splitting a picture into object-like parts), supervised distillation (training a small network to imitate a large one); none has a teacher that only tells the student where to look",
     "link": "https://arxiv.org/abs/2509.09298"
    }
   ],
   "links": [
    {
     "text": "classification table",
     "href": "classification.html"
    },
    {
     "text": "detection table",
     "href": "detection.html"
    },
    {
     "text": "SARDet-100K chip table",
     "href": "chips.html"
    },
    {
     "text": "conclusions",
     "href": "conclusions.html"
    }
   ],
   "figures": [
    "/file/TeacherRegions/outputs/check_300/preview_zoom2_top5.png"
   ]
  },
  {
   "id": "sardet-own-chips-too-easy",
   "chapter_id": "ch17-easy-chips",
   "conclusion_ids": [
    "c09"
   ],
   "colour": "grey",
   "badges": [],
   "plain_title": "Classifying chips cut from the scene archive's own boxes cannot tell the methods apart: the test is so easy that every method sits within the repetition noise of no self-supervised training.",
   "one_line_why_colour": "A check, not a finding: with no self-supervised training at all the compact network already reaches 81 % mean per-class accuracy with 1 % of the labels, and the three repetitions differ by up to 7 points, more than any method difference, so this test cannot tell the methods apart.",
   "status": "established null (3 repetitions, 8 methods; every later network agrees)",
   "date": "2026-11-20",
   "datasets": {
    "ssl_pool": "SARDet-100K scene pile, 94,034 scenes (the existing networks; no new training)",
    "finetune_set": "chips cut from the boxes of the same 1 / 3 / 10 % labeled image lists as the SARDet-100K detection test (about 2,200 / 6,000 / 20,000 chips per repetition: 2,197 / 5,984 / 20,080 on repetition 1; square window = the larger of 64 pixels and 1.5 times the longer box side, resized to 128 pixels)",
    "test_set": "24,000 clean test chips (chips from the official test images, minus chips whose window holds another class and minus 50 images that share content with training), 6 classes; metric mean per-class accuracy"
   },
   "purpose": "Remove the objection that the ATRNet-STAR chip gain is only about changing datasets, by testing on chips from the archive itself.",
   "compared": [
    {
     "a": "the plain methods",
     "b": "no self-supervised training",
     "why_fair": "same chips, labeled sets, repetitions and recipe"
    },
    {
     "a": "object windows and the mixed version",
     "b": "plain DINO",
     "why_fair": "same pile; only the views differ"
    },
    {
     "a": "each control",
     "b": "plain DINO",
     "why_fair": "as the comparison script for this test compares them"
    }
   ],
   "results": [
    {
     "row": "no self-supervised training",
     "label": "",
     "method_id": "c_base",
     "test": "sardet_chip_mpc",
     "values": [
      81.0,
      91.4,
      96.5
     ],
     "metric": "mean per-class accuracy, %",
     "splits": "1 %: 82.9 / 80.5 / 79.6; overall accuracy 91.7 / 96.7 / 98.4"
    },
    {
     "row": "plain DINO",
     "label": "",
     "method_id": "c_dino",
     "test": "sardet_chip_mpc",
     "values": [
      82.2,
      92.1,
      97.0
     ],
     "metric": "mean per-class accuracy, %",
     "splits": "1 %: 86.4 / 81.5 / 78.8"
    },
    {
     "row": "LeJEPA",
     "label": "",
     "method_id": "c_lejepa",
     "test": "sardet_chip_mpc",
     "values": [
      81.3,
      90.9,
      96.5
     ],
     "metric": "mean per-class accuracy, %"
    },
    {
     "row": "SparK",
     "label": "",
     "method_id": "c_spark",
     "test": "sardet_chip_mpc",
     "values": [
      82.3,
      90.6,
      96.7
     ],
     "metric": "mean per-class accuracy, %"
    },
    {
     "row": "whole-scene views plus object windows",
     "label": "",
     "method_id": "c_rso",
     "test": "sardet_chip_mpc",
     "values": [
      82.4,
      91.5,
      97.1
     ],
     "metric": "mean per-class accuracy, %"
    },
    {
     "row": "its control",
     "label": "",
     "method_id": "c_rsor",
     "test": "sardet_chip_mpc",
     "values": [
      83.6,
      91.3,
      97.2
     ],
     "metric": "mean per-class accuracy, %"
    },
    {
     "row": "object-window training",
     "label": "",
     "method_id": "c_ro",
     "test": "sardet_chip_mpc",
     "values": [
      82.4,
      91.9,
      96.8
     ],
     "metric": "mean per-class accuracy, %"
    },
    {
     "row": "its control",
     "label": "",
     "method_id": "c_ror",
     "test": "sardet_chip_mpc",
     "values": [
      80.5,
      92.1,
      97.3
     ],
     "metric": "mean per-class accuracy, %"
    },
    {
     "row": "SARMAE finder (chapter 20)",
     "label": "",
     "method_id": "c_rot",
     "test": "sardet_chip_mpc",
     "values": [
      82.0,
      91.4,
      97.2
     ],
     "metric": "mean per-class accuracy, %"
    },
    {
     "row": "DINOSAR content-map finder (chapter 21)",
     "label": "",
     "method_id": "c_rog",
     "test": "sardet_chip_mpc",
     "values": [
      81.8,
      91.9,
      97.1
     ],
     "metric": "mean per-class accuracy, %"
    },
    {
     "row": "plain DINO from the FAIR-CSAR tiles (chapter 19)",
     "label": "",
     "method_id": "c_f_dino",
     "test": "sardet_chip_mpc",
     "values": [
      81.1,
      92.8,
      97.2
     ],
     "metric": "mean per-class accuracy, %"
    },
    {
     "row": "object-window training from the FAIR-CSAR tiles",
     "label": "",
     "method_id": "c_f_ro",
     "test": "sardet_chip_mpc",
     "values": [
      82.5,
      90.6,
      96.7
     ],
     "metric": "mean per-class accuracy, %"
    },
    {
     "row": "plain DINO",
     "label": "minus no self-supervised training",
     "test": "sardet_chip_mpc",
     "values": [
      1.3,
      0.7,
      0.5
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +3.5 / +1.1 / -0.8; 3 %: +0.3 / +1.8 / 0.0; 10 %: +0.3 / +0.3 / +0.8",
     "sign_count": "7 of 9, all inside the repetition spread"
    },
    {
     "row": "object-window training",
     "label": "minus plain DINO",
     "test": "sardet_chip_mpc",
     "values": [
      0.2,
      -0.2,
      -0.2
     ],
     "metric": "paired difference, points",
     "splits": "1 %: -1.0 / +1.0 / +0.6",
     "sign_count": "4 of 9"
    },
    {
     "row": "its control",
     "label": "minus plain DINO",
     "test": "sardet_chip_mpc",
     "values": [
      -1.7,
      0.0,
      0.3
     ],
     "metric": "paired difference, points",
     "sign_count": "4 of 9"
    }
   ],
   "per_split": "No method is consistently above or below any other; almost every difference flips sign across repetitions, and none exceeds the repetition spread; a null for every method, including the later finders and the networks trained on FAIR-CSAR.",
   "why": "Measured: the test is saturated: six coarse classes whose source style gives the class away, and 81 % mean per-class (92 % overall) from the start at 1 % labels; with a 7-point repetition spread a 1-point method effect cannot show. Even plain DINO against the start is +1.3 / +0.7 / +0.5 with every interval including zero, which is why this test is left out of every control count on this page.",
   "concluded": "A null on an easy test; it neither supports nor contradicts the object-window result. It sent the study to a harder second dataset (22 classes) where the start scores 25 % instead of 81 %.",
   "caveats": "The chip test shares the source-style shortcut across all methods, so paired differences stay fair but small; a harder protocol (train and test on different source collections, smaller budgets, or the parked 'blind tiles' pile) could revive it; none was run.",
   "internal_names": "In our files this is called study S1, folder SARDet_chips (chips_u8.npy, test_clean); S2 (blind 2 x 2 tiles) designed but parked; tracker rows c_* on chips.html.",
   "prior_work": [],
   "links": [
    {
     "text": "SARDet-100K chip table",
     "href": "chips.html"
    },
    {
     "text": "conclusions",
     "href": "conclusions.html"
    }
   ],
   "figures": [
    "story/img/chip_vs_scene.jpg"
   ]
  },
  {
   "id": "own-scenes-help-on-fair-csar",
   "chapter_id": "ch18-hard-chips",
   "conclusion_ids": [
    "c12"
   ],
   "colour": "yellow",
   "badges": [
    {
     "claim": "Self-supervised training on a dataset's own unlabeled scenes helps its chip classification",
     "colour": "red",
     "note": "well established in direction; our own chapter 7"
    },
    {
     "claim": "The first chip-classification numbers of any kind for this dataset, and the training-length crossing: 100 passes under-sells it, 500 passes with matched steps crosses the start at every budget",
     "colour": "yellow",
     "note": "no radar paper reports that curve; radar papers only warn that long training overfits"
    },
    {
     "claim": "On the same-dataset pile, placement is worth about 2 points only at 10 % labels",
     "colour": "yellow",
     "note": "inside noise at 1 and 3 %; the three random controls differ by up to 3.8 points among themselves while the three finders tie, so the placement gain here depends on which control is subtracted"
    },
    {
     "claim": "The SARMAE finder ties the brightness rule again",
     "colour": "green",
     "note": "part of chapter 20's finding"
    }
   ],
   "plain_title": "On a hard 22-class dataset, self-supervised training on the dataset's own 1-meter scenes helps the small network by 2 to 4 points at every label budget once it is trained long enough; here the brightness-rule placement adds about 2 points only at 10 % labels.",
   "one_line_why_colour": "That self-supervised training on a dataset's own unlabeled scenes helps that dataset is well established, so that part is support; this dataset had no chip-classification result of any kind, and no radar paper had shown a training-length curve that crosses the ImageNet start, so those parts are new.",
   "status": "established (3 repetitions, 3 budgets, 100 and 500 passes)",
   "date": "2026-11-24 (100 passes), 2026-11-25 (500 passes)",
   "datasets": {
    "ssl_pool": "FAIR-CSAR unlabeled pile, 19,036 unique 512-pixel tiles at native 1 m (the training slices minus the slices kept aside for choosing the best pass, de-duplicated because slices overlap 50 %), 100 passes (29,700 steps) and 500 passes (148,500 steps, the SARDet-100K runs' count)",
    "finetune_set": "FAIR-CSAR labeled chips, one chip per physical object, 270 to 313 / 570 to 580 / 1,911 to 1,916 chips (1 / 3 / 10 %, per-class floor of 5), three repetitions; the best pass picked on 1,950 held-out objects",
    "test_set": "the clean FAIR-CSAR test chips (objects owned by the 2,706 test slices; 4,486 chips after removing those whose window holds another class), 22 classes; metric mean per-class accuracy, overall accuracy stored next to it"
   },
   "purpose": "A FAIR-CSAR chip test where the small network struggles. Does self-supervised training on the dataset's own unlabeled scenes help at all, and does placing the views on bright blobs beat plain DINO here as it did across datasets?",
   "compared": [
    {
     "a": "plain DINO on the tiles (500 passes)",
     "b": "no self-supervised training",
     "why_fair": "same chips, labeled sets, repetitions and recipe"
    },
    {
     "a": "object-window training",
     "b": "plain DINO of the same pile and passes",
     "why_fair": "only the views differ"
    },
    {
     "a": "object-window training",
     "b": "its random-place control",
     "why_fair": "same sizes, random places"
    },
    {
     "a": "SARMAE windows",
     "b": "brightness-rule windows",
     "why_fair": "only the region file differs"
    },
    {
     "a": "SARMAE windows",
     "b": "their own size-matched control",
     "why_fair": "same sizes, random places"
    }
   ],
   "results": [
    {
     "row": "no self-supervised training",
     "label": "",
     "method_id": "f_base",
     "test": "fair_chip_mpc",
     "values": [
      24.9,
      29.2,
      39.6
     ],
     "metric": "mean per-class accuracy, %",
     "splits": "1 %: 21.9 / 28.0 / 24.8; overall accuracy 43.3 / 49.5 / 59.2"
    },
    {
     "row": "plain DINO on the tiles, 100 passes",
     "label": "",
     "method_id": "f_dino_t",
     "test": "fair_chip_mpc",
     "values": [
      26.2,
      30.5,
      43.3
     ],
     "metric": "mean per-class accuracy, %"
    },
    {
     "row": "object-window training, 100 passes",
     "label": "",
     "method_id": "f_ro_t",
     "test": "fair_chip_mpc",
     "values": [
      27.9,
      33.4,
      42.4
     ],
     "metric": "mean per-class accuracy, %"
    },
    {
     "row": "its random-place control, 100 passes",
     "label": "",
     "method_id": "f_ror_t",
     "test": "fair_chip_mpc",
     "values": [
      27.5,
      33.8,
      42.2
     ],
     "metric": "mean per-class accuracy, %"
    },
    {
     "row": "plain DINO on the tiles, 500 passes",
     "label": "",
     "method_id": "f_dino_t5",
     "test": "fair_chip_mpc",
     "values": [
      27.3,
      32.9,
      43.6
     ],
     "metric": "mean per-class accuracy, %",
     "splits": "1 %: 27.6 / 29.5 / 24.8; 3 %: 34.3 / 35.1 / 29.4; 10 %: 44.2 / 43.4 / 43.3; overall accuracy 47.9 / 55.1 / 62.9"
    },
    {
     "row": "object-window training, 500 passes",
     "label": "",
     "method_id": "f_ro_t5",
     "test": "fair_chip_mpc",
     "values": [
      28.6,
      34.0,
      43.7
     ],
     "metric": "mean per-class accuracy, %",
     "splits": "overall accuracy 48.3 / 55.5 / 63.6"
    },
    {
     "row": "its random-place control, 500 passes",
     "label": "",
     "method_id": "f_ror_t5",
     "test": "fair_chip_mpc",
     "values": [
      28.8,
      32.9,
      41.5
     ],
     "metric": "mean per-class accuracy, %"
    },
    {
     "row": "SARMAE finder, 500 passes",
     "label": "",
     "method_id": "f_rot_t5",
     "test": "fair_chip_mpc",
     "values": [
      28.5,
      33.8,
      43.7
     ],
     "metric": "mean per-class accuracy, %",
     "splits": "overall accuracy 49.4 / 56.4 / 64.5"
    },
    {
     "row": "the SARMAE finder's random-place control, 500 passes",
     "label": "",
     "method_id": "f_rotr_t5",
     "test": "fair_chip_mpc",
     "values": [
      25.0,
      31.4,
      40.8
     ],
     "metric": "mean per-class accuracy, %"
    },
    {
     "row": "plain DINO, 500 passes",
     "label": "minus no self-supervised training",
     "test": "fair_chip_mpc",
     "values": [
      2.4,
      3.8,
      4.0
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +5.7 / +1.5 / -0.1; 3 %: +3.8 / +5.6 / +1.9; 10 %: +3.6 / +4.1 / +4.4",
     "sign_count": "8 of 9: positive on every repetition at 3 and 10 %; overall accuracy +4.6 / +5.6 / +3.7"
    },
    {
     "row": "plain DINO, 100 passes",
     "label": "minus no self-supervised training",
     "test": "fair_chip_mpc",
     "values": [
      1.3,
      1.4,
      3.7
     ],
     "metric": "paired difference, points",
     "splits": "10 %: +2.4 / +2.8 / +5.9",
     "sign_count": "8 of 9 (the one exception is -0.8 at 3 % on repetition 1)"
    },
    {
     "row": "object-window training, 500 passes",
     "label": "minus plain DINO, 500 passes",
     "test": "fair_chip_mpc",
     "values": [
      1.3,
      1.1,
      0.1
     ],
     "metric": "paired difference, points",
     "splits": "1 %: -0.5 / +1.5 / +3.0; 3 %: +0.8 / -0.6 / +3.2; 10 %: -2.0 / +0.9 / +1.3",
     "sign_count": "6 of 9, inside noise"
    },
    {
     "row": "object-window training, 500 passes",
     "label": "minus its random-place control",
     "test": "fair_chip_mpc",
     "values": [
      -0.2,
      1.1,
      2.2
     ],
     "metric": "paired difference, points",
     "sign_count": "placement shows only at 10 %"
    },
    {
     "row": "object-window training, 100 passes",
     "label": "minus its random-place control",
     "test": "fair_chip_mpc",
     "values": [
      0.5,
      -0.4,
      0.2
     ],
     "metric": "paired difference, points",
     "sign_count": "nothing"
    },
    {
     "row": "SARMAE finder",
     "label": "minus brightness-rule windows (500 passes)",
     "test": "fair_chip_mpc",
     "values": [
      -0.1,
      -0.2,
      0.0
     ],
     "metric": "paired difference, points",
     "splits": "1 %: -0.7 / 0.0 / +0.3; 3 %: -0.2 / -0.1 / -0.5; 10 %: +0.4 / -2.4 / +2.0",
     "sign_count": "a tie"
    },
    {
     "row": "SARMAE finder",
     "label": "minus its own random-place control (500 passes)",
     "test": "fair_chip_mpc",
     "values": [
      3.5,
      2.4,
      2.9
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +3.7 / +4.0 / +2.7; 3 %: +4.9 / +2.3 / -0.0; 10 %: +3.5 / +1.7 / +3.5",
     "sign_count": "8 of 9; the ninth is a hair below zero (-0.02 at 3 %)"
    },
    {
     "row": "finder statistics on 300 annotated tiles: objects reached, the big model",
     "label": "",
     "test": "diagnostic",
     "values": [
      41.5,
      null,
      null
     ],
     "metric": "% (one value); regions per tile 17.8; centers on an object 3.8 %"
    },
    {
     "row": "finder statistics on 300 annotated tiles: objects reached, the brightness rule",
     "label": "",
     "test": "diagnostic",
     "values": [
      33.8,
      null,
      null
     ],
     "metric": "% (one value); regions per tile 30.0; centers on an object 1.6 %"
    }
   ],
   "per_split": "Plain DINO at 500 passes beats the start on every repetition at 3 and 10 % (one repetition -0.1 at 1 %); object windows against plain DINO 6 of 9, inside noise; the SARMAE finder against the rule a tie on every budget; both region-placed versions beat their size-matched controls at 10 % (+2.2 and +2.9); the SARMAE version beats its control at every budget (8 of 9; the ninth a hair below zero).",
   "why": "Measured: with matched steps the gain over the start is +2 to +4 at every budget, where the under-trained 100-pass runs showed only the 10 % gain (training loss 4.6 after 100 passes, 2.6 after 500; the SARDet-100K runs reach 0.74). Measured: when the pile is the same dataset as the test, the object-window recipe lands within about a point of plain DINO and placement shows only at 10 % against the size-matched control; the large placement effect of chapters 11 and 19 belongs to the ATRNet-STAR chip test, from both archives; on the FAIR-CSAR chips placement is small whether the pile is the dataset's own tiles or SARDet-100K (chapter 18), and why the two tests differ is open (limit 9). Measured: the big model finds more objects on 1-meter imagery (41.5 against 33.8 %) and the small network still classifies the same. Caution for this test: the three same-size random controls, which differ only in window sizes, spread 3.8 points among themselves at 1 % (28.8 / 25.0 / 26.3 for the rule's, the big model's and the content map's), while the three finders tie (28.6 / 28.5 / 28.9), so the size of a placement gain on this test depends on which control is subtracted; we read placement as helping here mainly at 10 %. Aircraft types stay at 22 to 26 % for every method at 1 %. Not measured: whether native 1 m beats a 2-m downsampled pile (built, not trained).",
   "concluded": "The small network does learn something useful from a dataset's own unlabeled scenes on a hard test, provided it trains long enough; on the same dataset the self-supervised stage itself is the win and the cheap brightness rule is all the placement needs.",
   "caveats": "The 1 % budget is a setting with only a few examples per class (5 chips for the rarest classes); the slices kept aside for choosing the best pass overlap pile slices in pixels (not in labels); the dataset's own division into training and test separates recording dates, not places (14 scenes are the same harbour on different dates); three repetitions; 1 % differences under about 3 points are noise; this benchmark has no external comparator yet.",
   "internal_names": "In our files this is called the FAIR_chips study (F1): fair_dino_tiles / fair_ro_tiles / fair_ror_tiles (100 epochs), fair_dino_tiles500 / fair_ro_tiles500 / fair_ror_tiles500 / fair_rot_tiles500 / fair_rotr_tiles500 (500 epochs); pool fair_tiles; tracker ids f_dino_t, f_ro_t, f_ror_t, f_dino_t5, f_ro_t5, f_ror_t5, f_rot_t5, f_rotr_t5; page fair.html.",
   "prior_work": [
    {
     "name": "HPT (Hierarchical Pre-Training)",
     "what_they_showed": "a photo start followed by target self-supervised training helps on 15 of 16 datasets",
     "link": "https://ar5iv.labs.arxiv.org/html/2103.12718"
    },
    {
     "name": "VHR-Bench",
     "what_they_showed": "continued self-supervised training on very-high-resolution tiles: +1.2 at 10 % labels",
     "link": "https://arxiv.org/html/2611.08003v1"
    },
    {
     "name": "XuanJian-DINOSAR",
     "what_they_showed": "the only published self-supervised number on FAIR-CSAR is an oriented-detection score (boxes that may be rotated); no chip-classification result exists",
     "link": "https://arxiv.org/pdf/2611.06105"
    },
    {
     "name": "SARATR-X and SAR-JEPA",
     "what_they_showed": "warn that long training overfits, the opposite of our crossing",
     "link": "https://arxiv.org/html/2405.09365"
    }
   ],
   "links": [
    {
     "text": "FAIR-CSAR chip table",
     "href": "fair.html"
    },
    {
     "text": "conclusions",
     "href": "conclusions.html"
    }
   ],
   "figures": [
    "story/img/fair_tiles.jpg",
    "/file/TeacherRegions/outputs/regions_cls_fair_tiles/regions_fair_tiles_preview.png"
   ]
  },
  {
   "id": "sardet-to-fair-repeats-the-pattern",
   "chapter_id": "ch19-repeats",
   "conclusion_ids": [
    "c12"
   ],
   "colour": "green",
   "badges": [
    {
     "claim": "SARDet-100K's plain DINO transfers below the ImageNet start to a second chip test",
     "colour": "green",
     "note": "the second test dataset of chapter 8's finding"
    },
    {
     "claim": "Object windows repair it, but same-size random windows recover most of that gain here",
     "colour": "yellow",
     "note": "the idea is DINOSAR's; object windows above their control on 7 of 9 comparisons"
    }
   ],
   "plain_title": "Taken to the 22-class FAIR-CSAR chip test, the SARDet-100K networks repeat the cross-dataset pattern: plain DINO lands below no self-supervised training, and object-window training repairs it by about 4 points at every budget.",
   "one_line_why_colour": "The second test dataset for the scene-to-chip loss, which no radar paper reports; the repair is the content-aware-crop paper's idea, and here same-size random windows recover most of the gain, one of the negative cases that paper does not report.",
   "status": "established (3 repetitions, 3 budgets)",
   "date": "2026-11-23",
   "datasets": {
    "ssl_pool": "SARDet-100K scene pile, 94,034 scenes (the existing networks: plain DINO, object-window training, its control; no new training)",
    "finetune_set": "FAIR-CSAR labeled chips, 270 to 313 / 570 to 580 / 1,911 to 1,916 chips, three repetitions",
    "test_set": "the clean FAIR-CSAR test chips, 22 classes; mean per-class accuracy (overall accuracy stored)"
   },
   "purpose": "Does plain DINO's loss repeat on a second chip test, and does object-window training repair it again?",
   "compared": [
    {
     "a": "plain DINO from SARDet-100K",
     "b": "no self-supervised training",
     "why_fair": "same chips, labeled sets, repetitions and recipe"
    },
    {
     "a": "object-window training",
     "b": "plain DINO of the same pile",
     "why_fair": "only the views differ"
    },
    {
     "a": "the random-place control",
     "b": "plain DINO of the same pile",
     "why_fair": "as the comparison script for this test compares them"
    },
    {
     "a": "plain DINO from SARDet-100K",
     "b": "plain DINO on the dataset's own tiles (chapter 17)",
     "why_fair": "both on the hard-chip scale; a side-by-side of two piles for one method, read from the means"
    }
   ],
   "results": [
    {
     "row": "no self-supervised training",
     "label": "",
     "method_id": "f_base",
     "test": "fair_chip_mpc",
     "values": [
      24.9,
      29.2,
      39.6
     ],
     "metric": "mean per-class accuracy, %"
    },
    {
     "row": "plain DINO from SARDet-100K",
     "label": "",
     "method_id": "f_sd_dino",
     "test": "fair_chip_mpc",
     "values": [
      22.7,
      27.7,
      36.8
     ],
     "metric": "mean per-class accuracy, %",
     "splits": "1 %: 22.0 / 24.0 / 22.2; overall accuracy 40.7 / 46.9 / 57.4"
    },
    {
     "row": "object-window training from SARDet-100K",
     "label": "",
     "method_id": "f_sd_ro",
     "test": "fair_chip_mpc",
     "values": [
      26.6,
      31.9,
      40.9
     ],
     "metric": "mean per-class accuracy, %",
     "splits": "1 %: 25.2 / 28.2 / 26.3; overall accuracy 46.3 / 53.5 / 62.2"
    },
    {
     "row": "its random-place control",
     "label": "",
     "method_id": "f_sd_ror",
     "test": "fair_chip_mpc",
     "values": [
      25.8,
      29.2,
      40.7
     ],
     "metric": "mean per-class accuracy, %",
     "splits": "overall accuracy 43.1 / 48.4 / 61.0"
    },
    {
     "row": "plain DINO on the dataset's own tiles, 500 passes (chapter 17), for contrast",
     "label": "",
     "method_id": "f_dino_t5",
     "test": "fair_chip_mpc",
     "values": [
      27.3,
      32.9,
      43.6
     ],
     "metric": "mean per-class accuracy, %"
    },
    {
     "row": "plain DINO from SARDet-100K",
     "label": "minus no self-supervised training",
     "test": "fair_chip_mpc",
     "values": [
      -2.2,
      -1.5,
      -2.8
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +0.1 / -4.1 / -2.6; 3 %: -1.6 / -2.4 / -0.4; 10 %: -4.3 / -2.8 / -1.2",
     "sign_count": "below on 8 of 9"
    },
    {
     "row": "object-window training",
     "label": "minus plain DINO (both from SARDet-100K)",
     "test": "fair_chip_mpc",
     "values": [
      3.9,
      4.2,
      4.1
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +3.2 / +4.2 / +4.1; 3 %: +1.7 / +5.5 / +5.4; 10 %: +5.7 / +1.5 / +5.1",
     "sign_count": "positive on every repetition at every budget (9 of 9)"
    },
    {
     "row": "object-window training",
     "label": "minus no self-supervised training",
     "test": "fair_chip_mpc",
     "values": [
      1.7,
      2.7,
      1.3
     ],
     "metric": "paired difference, points",
     "sign_count": "above the start on average at every budget"
    },
    {
     "row": "its random-place control",
     "label": "minus plain DINO",
     "test": "fair_chip_mpc",
     "values": [
      3.1,
      1.5,
      3.9
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +1.0 / +3.5 / +4.9; 3 %: -1.9 / +2.9 / +3.5; 10 %: +6.2 / +1.4 / +4.1",
     "sign_count": "8 of 9: the control gets most of the gain"
    },
    {
     "row": "object-window training",
     "label": "minus its random-place control",
     "test": "fair_chip_mpc",
     "values": [
      0.7,
      2.7,
      0.2
     ],
     "metric": "paired difference, points",
     "sign_count": "7 of 9; within noise except at 3 %; in overall accuracy (the secondary metric) +3.2 / +5.1 / +1.2",
     "splits": "1 %: +2.2 / +0.8 / -0.8; 3 %: +3.6 / +2.6 / +1.9; 10 %: -0.6 / +0.1 / +1.0"
    },
    {
     "row": "plain DINO on the dataset's own tiles",
     "label": "minus plain DINO from SARDet-100K (read from the means)",
     "test": "fair_chip_mpc",
     "values": [
      4.6,
      5.2,
      6.8
     ],
     "metric": "difference of the two means, points"
    }
   ],
   "per_split": "Plain DINO from SARDet-100K is below the start on 8 of 9 comparisons; object windows are above plain DINO on all 9; the control gets most of that gain (8 of 9 above plain DINO); object windows are above their control on 7 of 9.",
   "why": "Measured: the pattern of the first archive-and-test combination repeats. Measured: on this test the random-place control recovers most of the gain in mean per-class accuracy, while on the ATRNet-STAR chips placement carried two thirds; in overall accuracy (the secondary metric) it is +3.2 / +5.1 / +1.2 here. Not measured: why the two tests differ in the placement share (speculation: 22 fine classes with tiny per-class counts make mean per-class accuracy noisy).",
   "concluded": "The repair is not a quirk of one archive-and-test combination; from the same archive plain DINO transfers worse than no practice to a second chip test and object windows turn that into a gain on every repetition. Honest part: on this test most of the gain comes from using small windows at all.",
   "caveats": "Mean per-class accuracy at 1 % has a 2 to 3 point repetition spread; the archive networks trained 100 passes, the same-dataset network 500 (steps matched, repetitions per picture not).",
   "internal_names": "In our files these are the FAIR_chips rows sardet_dino / sardet_regiondino_o / sardet_regiondino_o_random (SSL-SARDet-100K / FINETUNE-FAIR-CSAR / TEST-FAIR-CSAR); tracker ids f_sd_dino, f_sd_ro, f_sd_ror.",
   "prior_work": [
    {
     "name": "The prior work of chapter 8",
     "what_they_showed": "this is the second test dataset of that finding; no radar paper reports scene-to-chip negative transfer"
    },
    {
     "name": "DINOSAR",
     "what_they_showed": "the case where random windows recover most of the gain is one of the negative cases the content-aware-crop paper does not report",
     "link": "https://github.com/kenanking/DINOSAR"
    }
   ],
   "links": [
    {
     "text": "FAIR-CSAR chip table",
     "href": "fair.html"
    },
    {
     "text": "conclusions",
     "href": "conclusions.html"
    }
   ],
   "figures": [
    "story/img/sardet_scenes.jpg",
    "story/img/fair_tiles.jpg"
   ]
  },
  {
   "id": "second-archive-fair-to-atrnet",
   "chapter_id": "ch20-second-archive",
   "conclusion_ids": [
    "c13"
   ],
   "colour": "green",
   "badges": [
    {
     "claim": "The archive decides whether plain scene training helps or hurts a compact network (SARDet-100K hurts, FAIR-CSAR helps)",
     "colour": "green"
    },
    {
     "claim": "Object-window training removes that dependence: the best cross-dataset result from both archives, above plain DINO on 18 of 18 comparisons and above its same-size control on 18 of 18",
     "colour": "green"
    },
    {
     "claim": "19,036 tiles beat 94,034 scenes for plain DINO (pile size is not the lever)",
     "colour": "green",
     "note": "repetitions per picture differ; steps matched"
    },
    {
     "claim": "The SARMAE finder ties the rule here too",
     "colour": "green",
     "note": "part of chapter 20's finding"
    },
    {
     "claim": "The mechanism proposed here, 'too many empty-water views'",
     "colour": "grey",
     "note": "did not survive the direct test in chapter 22 (at most a minor part of the harm); the cause is open"
    }
   ],
   "plain_title": "From a second scene archive (1-meter airport and port scenes) plain DINO already transfers to the ATRNet-STAR chips better than no self-supervised training, so the earlier loss belongs to SARDet-100K; object-window training still adds 4 points over plain DINO and beats random placement on every repetition.",
   "one_line_why_colour": "No published work compares two scenes-only radar archives as self-supervised piles on the same target chips, so nobody had seen that the sign of plain scene training flips with the archive while object-window training stays positive from both; this is the sentence that replaces 'scene training hurts', and it is ours.",
   "status": "established (3 repetitions, 3 budgets); the mechanism sentence superseded by chapter 22",
   "date": "2026-11-26",
   "datasets": {
    "ssl_pool": "FAIR-CSAR tile pile, 19,036 unique 512-pixel tiles at 1 m, 500 passes (148,500 steps; the SARDet-100K networks had 146,900 steps over 94,034 scenes)",
    "finetune_set": "ATRNet-STAR labeled sets (652 / 1,961 / 6,542 chips, three repetitions), exactly as every other ATRNet-STAR chip result; also the easy-chip labeled sets",
    "test_set": "ATRNet-STAR official test set (29,284 chips); the 24,000 clean easy-test chips"
   },
   "purpose": "Does plain scene training hurt from this archive too, and does the object-window gain repeat from a second pile?",
   "compared": [
    {
     "a": "plain DINO on the tiles",
     "b": "no self-supervised training",
     "why_fair": "same labeled sets, repetitions and recipe"
    },
    {
     "a": "object-window training on the tiles",
     "b": "plain DINO on the tiles",
     "why_fair": "same pile and steps; only the views differ"
    },
    {
     "a": "object-window training on the tiles",
     "b": "its random-place control",
     "why_fair": "same sizes, random places"
    },
    {
     "a": "SARMAE windows",
     "b": "brightness-rule windows, and their own control",
     "why_fair": "only the region file differs; the control keeps the sizes"
    },
    {
     "a": "plain DINO on the tiles",
     "b": "plain DINO on SARDet-100K",
     "why_fair": "same method and test, the two piles side by side; the gap chapter 22 tries to explain"
    }
   ],
   "results": [
    {
     "row": "no self-supervised training",
     "label": "",
     "method_id": "a0",
     "test": "atrnet_acc",
     "values": [
      20.7,
      43.4,
      71.7
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "plain DINO on the FAIR-CSAR tiles",
     "label": "",
     "method_id": "xf_dino",
     "test": "atrnet_acc",
     "values": [
      22.6,
      47.5,
      74.2
     ],
     "metric": "accuracy, %",
     "splits": "1 %: 22.5 / 22.6 / 22.6; 3 %: 48.0 / 47.6 / 46.8; 10 %: 74.2 / 74.7 / 73.6"
    },
    {
     "row": "object-window training on the tiles",
     "label": "",
     "method_id": "xf_ro",
     "test": "atrnet_acc",
     "values": [
      26.8,
      49.9,
      74.7
     ],
     "metric": "accuracy, %",
     "splits": "1 %: 26.7 / 26.1 / 27.6; 3 %: 49.8 / 50.5 / 49.5; 10 %: 74.7 / 74.9 / 74.3"
    },
    {
     "row": "its random-place control",
     "label": "",
     "method_id": "xf_ror",
     "test": "atrnet_acc",
     "values": [
      23.9,
      48.8,
      74.0
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "SARMAE finder on the tiles",
     "label": "",
     "method_id": "xf_rot",
     "test": "atrnet_acc",
     "values": [
      26.4,
      49.6,
      74.4
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "the SARMAE finder's random-place control",
     "label": "",
     "method_id": "xf_rotr",
     "test": "atrnet_acc",
     "values": [
      23.0,
      47.7,
      73.7
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "plain DINO on SARDet-100K (chapter 8), for contrast",
     "label": "",
     "method_id": "xa_dino",
     "test": "atrnet_acc",
     "values": [
      17.8,
      41.8,
      72.3
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "object-window training on SARDet-100K (chapter 11), for contrast",
     "label": "",
     "method_id": "xa_ro",
     "test": "atrnet_acc",
     "values": [
      27.2,
      49.0,
      73.7
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "same-dataset plain DINO on the ATRNet-STAR chips (chapter 14), for contrast",
     "label": "",
     "method_id": "xi_dino",
     "test": "atrnet_acc",
     "values": [
      34.0,
      56.2,
      77.3
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "plain DINO on the tiles",
     "label": "minus no self-supervised training",
     "test": "atrnet_acc",
     "values": [
      1.8,
      4.1,
      2.4
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +1.7 / +1.8 / +1.9; 3 %: +5.2 / +4.7 / +2.3; 10 %: +3.0 / +3.0 / +1.3",
     "sign_count": "positive on every repetition at every budget (9 of 9); from SARDet-100K the same recipe gave -3.0 / -1.6 / +0.5"
    },
    {
     "row": "object-window training on the tiles",
     "label": "minus plain DINO on the tiles",
     "test": "atrnet_acc",
     "values": [
      4.2,
      2.5,
      0.5
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +4.2 / +3.4 / +5.0; 3 %: +1.8 / +2.9 / +2.7; 10 %: +0.6 / +0.2 / +0.7",
     "sign_count": "positive on every repetition at every budget (9 of 9)"
    },
    {
     "row": "object-window training on the tiles",
     "label": "minus its random-place control",
     "test": "atrnet_acc",
     "values": [
      2.8,
      1.2,
      0.7
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +2.9 / +2.1 / +3.5; 3 %: +1.8 / +0.7 / +0.9; 10 %: +0.9 / +0.8 / +0.3",
     "sign_count": "positive on every repetition at every budget (9 of 9); with chapter 11's nine from SARDet-100K, 18 of 18 on this test"
    },
    {
     "row": "SARMAE finder",
     "label": "minus brightness-rule windows",
     "test": "atrnet_acc",
     "values": [
      -0.4,
      -0.3,
      -0.3
     ],
     "metric": "paired difference, points",
     "sign_count": "a tie"
    },
    {
     "row": "SARMAE finder",
     "label": "minus its own random-place control",
     "test": "atrnet_acc",
     "values": [
      3.4,
      1.9,
      0.7
     ],
     "metric": "paired difference, points",
     "sign_count": "positive on every repetition at every budget (9 of 9)"
    },
    {
     "row": "plain DINO on the tiles",
     "label": "minus plain DINO on SARDet-100K",
     "test": "atrnet_acc",
     "values": [
      4.8,
      5.6,
      1.9
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +5.3 / +4.6 / +4.5; 3 %: +6.6 / +5.8 / +4.5; 10 %: +2.8 / +1.9 / +0.9",
     "sign_count": "positive on every repetition at every budget (9 of 9): 19,036 tiles beat 94,034 scenes"
    },
    {
     "row": "object-window training on the tiles",
     "label": "minus object-window training on SARDet-100K",
     "test": "atrnet_acc",
     "values": [
      -0.4,
      1.0,
      0.9
     ],
     "metric": "paired difference, points",
     "sign_count": "equal: the method removes the pile dependence"
    },
    {
     "row": "no self-supervised training",
     "label": "",
     "method_id": "c_base",
     "test": "sardet_chip_mpc",
     "values": [
      81.0,
      91.4,
      96.5
     ],
     "metric": "mean per-class accuracy, % (inside chapter 16's noise)"
    },
    {
     "row": "plain DINO from the tiles",
     "label": "",
     "method_id": "c_f_dino",
     "test": "sardet_chip_mpc",
     "values": [
      81.1,
      92.8,
      97.2
     ],
     "metric": "mean per-class accuracy, % (inside chapter 16's noise)"
    },
    {
     "row": "object-window training from the tiles",
     "label": "",
     "method_id": "c_f_ro",
     "test": "sardet_chip_mpc",
     "values": [
      82.5,
      90.6,
      96.7
     ],
     "metric": "mean per-class accuracy, % (inside chapter 16's noise)"
    },
    {
     "row": "its random-place control",
     "label": "",
     "method_id": "c_f_ror",
     "test": "sardet_chip_mpc",
     "values": [
      81.9,
      91.6,
      96.7
     ],
     "metric": "mean per-class accuracy, % (inside chapter 16's noise)"
    },
    {
     "row": "SARMAE finder from the tiles",
     "label": "",
     "method_id": "c_f_rot",
     "test": "sardet_chip_mpc",
     "values": [
      81.0,
      91.0,
      97.0
     ],
     "metric": "mean per-class accuracy, % (inside chapter 16's noise)"
    },
    {
     "row": "the SARMAE finder's random-place control",
     "label": "",
     "method_id": "c_f_rotr",
     "test": "sardet_chip_mpc",
     "values": [
      81.5,
      91.7,
      96.8
     ],
     "metric": "mean per-class accuracy, % (inside chapter 16's noise)"
    },
    {
     "row": "what a random training window contains: wide windows with no bright structure, SARDet-100K",
     "label": "",
     "test": "diagnostic",
     "values": [
      27.0,
      null,
      null
     ],
     "metric": "% of wide windows (one value); small windows 42.3 %; near-empty pictures 9.5 %; median bright share of a picture 15 %; wide windows holding an annotated object 32 %"
    },
    {
     "row": "what a random training window contains: wide windows with no bright structure, FAIR-CSAR",
     "label": "",
     "test": "diagnostic",
     "values": [
      13.4,
      null,
      null
     ],
     "metric": "% of wide windows (one value); small windows 19.8 %; near-empty pictures 7.3 %; median bright share of a picture 68 %; wide windows holding an annotated object 9.7 %"
    }
   ],
   "per_split": "Plain DINO from the tiles beats the start on all 9 comparisons; object-window training beats plain DINO on all 9 and its control on all 9 (18 of 18 with chapter 11's nine on this test); the SARMAE finder ties the rule and beats its own control on all 9; the tiles beat SARDet-100K for plain DINO on all 9; on the SARDet-100K chips no difference is found (a null).",
   "why": "Measured: whether plain scene training helps or hurts depends on the archive. Measured: the archives differ in how often a random training window holds any bright structure (27 / 42 % empty against 13 / 20 %), not in how often it holds an annotated object (SARDet-100K has more: 32 % against 10 %). That suggested a mechanism, tested directly in chapter 22 and not supported; the view statistics remain a true difference between the archives but at most a minor part of the cause. Measured: object-window training is the best cross-dataset result from both archives and beats its control on 18 of 18 comparisons on this test, so placement carries a real part of the gain on both, larger from the archive where plain DINO fails.",
   "concluded": "'Scene training transfers worse than the ImageNet start' holds for SARDet-100K but not for FAIR-CSAR; what the archive contains decides whether plain scene training helps or hurts; object-window training is above the start from both archives and removes that dependence. The finder tie repeats here.",
   "caveats": "Tile networks had 500 passes on 19k tiles, SARDet-100K networks 100 passes on 94k scenes: steps matched (148,500 against 146,900), repetitions per picture not, and the tile networks' warm-up was shorter (2,970 against 14,690 steps). Same-dataset training on the chips (34.0 at 1 %) is still 7 points above the best cross-dataset result. The +0.5 at 10 % for object windows over DINO is inside noise. A third archive would make 'the archive decides' a general claim. The mechanism proposed here was not supported by chapter 22.",
   "internal_names": "In our files these are the XF rows (arm F): XF DINO on FAIR-CSAR (tracker id xf_dino), XF RegionDINO object-only (xf_ro), random windows (xf_ror), teacher regions (xf_rot), teacher-size random windows (xf_rotr); chip rows fair_*_tiles500 (c_f_*); view diagnostic RegionSSL/pool_hit_rate.py (pool_hit_rate_sardet.json, pool_hit_rate_fair_tiles.json).",
   "prior_work": [
    {
     "name": "The 2025 AFRL status report",
     "what_they_showed": "the composition of the self-supervised pile, not the training objective, drives chip accuracy",
     "link": "https://arxiv.org/html/2509.21722"
    },
    {
     "name": "Agrawal et al. 2026; VHR-Bench",
     "what_they_showed": "resolution mismatch and object density as candidate explanations for scene-pretraining failures on small-object tasks",
     "link": "https://arxiv.org/html/2611.13849"
    },
    {
     "name": "SARATR-X, SARATR-X-v2, XuanJian-DINOSAR, SARMAE",
     "what_they_showed": "every radar foundation model pools chips and scenes and never ablates the mix",
     "link": "https://arxiv.org/html/2607.23238v4"
    }
   ],
   "links": [
    {
     "text": "classification table",
     "href": "classification.html"
    },
    {
     "text": "SARDet-100K chip table",
     "href": "chips.html"
    },
    {
     "text": "conclusions",
     "href": "conclusions.html"
    }
   ],
   "figures": [
    "story/img/sardet_scenes.jpg",
    "story/img/fair_tiles.jpg",
    "/file/TeacherRegions/outputs/regions_cls_fair_tiles/regions_fair_tiles_preview.png"
   ]
  },
  {
   "id": "content-map-finder-ties-the-rule",
   "chapter_id": "ch21-content-map",
   "conclusion_ids": [
    "c14"
   ],
   "colour": "yellow",
   "colour_note": "yellow because the finder itself is DINOSAR's published component; the three-finder comparison inside it is new (green badges)",
   "badges": [
    {
     "claim": "A brightness-change content map as a chooser of training views",
     "colour": "red",
     "note": "DINOSAR's published component, ported"
    },
    {
     "claim": "Three label-free finders (a pixel rule, a foundation model's attention, the content map) tie within about two points on every test that can separate methods, while each beats its own same-size random windows on the ATRNet-STAR chips from both archives",
     "colour": "green"
    },
    {
     "claim": "The published content map works no better than a pixel rule inside our view policy, so the view policy (object-sized windows, no whole-scene views, size-matched control) carries the result",
     "colour": "green"
    }
   ],
   "plain_title": "The published content map from the DINOSAR paper, used as the region finder inside our recipe, ties the cheap brightness rule within about two points on every test that can tell, while beating its own random-place control on all 27 comparisons of those tests: a third finder, the same conclusion.",
   "one_line_why_colour": "The DINOSAR content-map finder itself is DINOSAR's published component, so it is not ours; running it head to head with the brightness rule and the SARMAE finder inside one pipeline with same-size random controls is new, and the three-way tie says the gain comes from putting object-sized windows on label-free bright structure, not from how precisely the finder points at objects.",
   "status": "established (3 repetitions, 3 budgets, two piles, four tests); closed as a finder question",
   "date": "2026-11-27",
   "datasets": {
    "ssl_pool": "SARDet-100K scene pile (94,034 scenes, 100 passes) and the FAIR-CSAR tile pile (19,036 tiles, 500 passes), with regions from a port of the published content map (only the map was ported, with stated deviations; the paper's own way of choosing where to look and how to cut views was not used; the map goes through the same map-to-box rule as the SARMAE finder: top 2 % of the map, touching bright pixels merged into blobs of at least 12 pixels, at most 20 boxes per picture; on SARDet-100K 10.6 regions per scene before the usable-size filter, median extent 21 pixels, 95 % below about 102 pixels; the brightness rule's boxes come from a segmentation of bright blobs with no cap); its own size-matched random control; twelve self-supervised runs in all (finder and control, three repetitions, two piles)",
    "finetune_set": "ATRNet-STAR labeled sets (both piles), FAIR-CSAR labeled chips (tile pile) and the easy-chip labeled sets (both piles)",
    "test_set": "ATRNet-STAR official test set (29,284 chips), the clean FAIR-CSAR test chips (22 classes) and the 24,000 clean easy-test chips (6 classes)"
   },
   "purpose": "A reviewer will ask whether our brightness-rule blobs are a worse version of the published content map. Same self-supervised recipe; only the file of region boxes changes.",
   "compared": [
    {
     "a": "content-map windows",
     "b": "brightness-rule windows of the same pile and test",
     "why_fair": "identical views, optimizer and number of steps; only the region file differs, and the box rule differs between the rule and the two map-based finders"
    },
    {
     "a": "content-map windows",
     "b": "random windows with the content-map region sizes",
     "why_fair": "its own size-matched control, because its regions are larger with a long size tail"
    },
    {
     "a": "content-map windows",
     "b": "plain DINO of the same pile",
     "why_fair": "same pile and test"
    },
    {
     "a": "content-map windows (FAIR-CSAR chips)",
     "b": "no self-supervised training",
     "why_fair": "every self-supervised result is compared with the ImageNet start"
    }
   ],
   "results": [
    {
     "row": "content-map windows, from SARDet-100K",
     "label": "",
     "method_id": "xa_rog",
     "test": "atrnet_acc",
     "values": [
      26.6,
      49.9,
      74.2
     ],
     "metric": "accuracy, %",
     "splits": "1 %: 27.5 / 25.1 / 27.2"
    },
    {
     "row": "brightness-rule windows, from SARDet-100K",
     "label": "",
     "method_id": "xa_ro",
     "test": "atrnet_acc",
     "values": [
      27.2,
      49.0,
      73.7
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "the content map's random-place control, from SARDet-100K",
     "label": "",
     "method_id": "xa_rogr",
     "test": "atrnet_acc",
     "values": [
      20.1,
      44.5,
      72.3
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "plain DINO on SARDet-100K",
     "label": "",
     "method_id": "xa_dino",
     "test": "atrnet_acc",
     "values": [
      17.8,
      41.8,
      72.3
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "content-map windows",
     "label": "minus brightness-rule windows (SARDet-100K)",
     "test": "atrnet_acc",
     "values": [
      -0.6,
      1.0,
      0.5
     ],
     "metric": "paired difference, points",
     "splits": "1 %: -0.1 / -2.2 / +0.6; 3 %: +0.7 / +0.9 / +1.3; 10 %: +0.7 / +0.2 / +0.5",
     "sign_count": "7 of 9: no difference detected at 1 % (with three repetitions the mean could be anywhere from about -4 to +3); at 3 % ahead on all three repetitions by about one point and at 10 % by half a point, both under the two-point floor between differently trained networks, so not counted; not repeated on the other tests"
    },
    {
     "row": "content-map windows",
     "label": "minus their own random-place control (SARDet-100K)",
     "test": "atrnet_acc",
     "values": [
      6.5,
      5.5,
      1.9
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +7.9 / +5.0 / +6.6; 3 %: +5.2 / +5.2 / +6.0; 10 %: +1.5 / +0.9 / +3.4",
     "sign_count": "positive on every repetition at every budget (9 of 9); the 10 % gap of about 2 points is within noise"
    },
    {
     "row": "content-map windows",
     "label": "minus plain DINO (SARDet-100K)",
     "test": "atrnet_acc",
     "values": [
      8.9,
      8.1,
      1.9
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +10.4 / +7.1 / +9.1; 3 %: +8.1 / +8.4 / +7.8; 10 %: +2.8 / +1.2 / +1.6",
     "sign_count": "positive on every repetition at every budget (9 of 9)"
    },
    {
     "row": "content-map windows, from the FAIR-CSAR tiles",
     "label": "",
     "method_id": "xf_rog",
     "test": "atrnet_acc",
     "values": [
      27.6,
      49.9,
      74.5
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "brightness-rule windows, from the FAIR-CSAR tiles",
     "label": "",
     "method_id": "xf_ro",
     "test": "atrnet_acc",
     "values": [
      26.8,
      49.9,
      74.7
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "the content map's random-place control, from the FAIR-CSAR tiles",
     "label": "",
     "method_id": "xf_rogr",
     "test": "atrnet_acc",
     "values": [
      23.5,
      47.3,
      73.8
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "plain DINO on the FAIR-CSAR tiles",
     "label": "",
     "method_id": "xf_dino",
     "test": "atrnet_acc",
     "values": [
      22.6,
      47.5,
      74.2
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "content-map windows",
     "label": "minus brightness-rule windows (FAIR-CSAR tiles)",
     "test": "atrnet_acc",
     "values": [
      0.8,
      -0.1,
      -0.1
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +1.0 / +1.9 / -0.4; 3 %: +0.3 / -0.7 / +0.2; 10 %: -0.2 / -0.6 / +0.4",
     "sign_count": "5 of 9: a tie (the 3 % mean sits between 0.0 and -0.1 depending on rounding; the result table prints -0.0)"
    },
    {
     "row": "content-map windows",
     "label": "minus their own random-place control (FAIR-CSAR tiles)",
     "test": "atrnet_acc",
     "values": [
      4.1,
      2.6,
      0.7
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +4.2 / +4.8 / +3.4; 3 %: +1.8 / +3.6 / +2.2; 10 %: +0.5 / +0.4 / +1.3",
     "sign_count": "positive on every repetition at every budget (9 of 9)"
    },
    {
     "row": "content-map windows",
     "label": "minus plain DINO (FAIR-CSAR tiles)",
     "test": "atrnet_acc",
     "values": [
      5.0,
      2.4,
      0.4
     ],
     "metric": "paired difference, points",
     "sign_count": "8 of 9"
    },
    {
     "row": "content-map windows, 500 passes on the tiles",
     "label": "",
     "method_id": "f_rog_t5",
     "test": "fair_chip_mpc",
     "values": [
      28.9,
      34.0,
      44.7
     ],
     "metric": "mean per-class accuracy, %",
     "splits": "overall accuracy 49.3 / 56.4 / 64.9"
    },
    {
     "row": "brightness-rule windows, 500 passes on the tiles",
     "label": "",
     "method_id": "f_ro_t5",
     "test": "fair_chip_mpc",
     "values": [
      28.6,
      34.0,
      43.7
     ],
     "metric": "mean per-class accuracy, %",
     "splits": "overall accuracy 48.3 / 55.5 / 63.6"
    },
    {
     "row": "the content map's random-place control, 500 passes on the tiles",
     "label": "",
     "method_id": "f_rogr_t5",
     "test": "fair_chip_mpc",
     "values": [
      26.3,
      31.2,
      41.4
     ],
     "metric": "mean per-class accuracy, %"
    },
    {
     "row": "plain DINO, 500 passes on the tiles",
     "label": "",
     "method_id": "f_dino_t5",
     "test": "fair_chip_mpc",
     "values": [
      27.3,
      32.9,
      43.6
     ],
     "metric": "mean per-class accuracy, %"
    },
    {
     "row": "no self-supervised training",
     "label": "",
     "method_id": "f_base",
     "test": "fair_chip_mpc",
     "values": [
      24.9,
      29.2,
      39.6
     ],
     "metric": "mean per-class accuracy, %"
    },
    {
     "row": "content-map windows",
     "label": "minus brightness-rule windows (FAIR-CSAR chips)",
     "test": "fair_chip_mpc",
     "values": [
      0.3,
      0.0,
      1.0
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +0.8 / +0.1 / 0.0; 3 %: +0.3 / -1.5 / +1.1; 10 %: +3.3 / -1.9 / +1.7",
     "sign_count": "7 of 9: noisy, a tie; tied with the SARMAE finder at 1 and 3 % in overall accuracy, best only at 10 % (by 1.3 over the rule)"
    },
    {
     "row": "content-map windows",
     "label": "minus their own random-place control (FAIR-CSAR chips)",
     "test": "fair_chip_mpc",
     "values": [
      2.6,
      2.8,
      3.3
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +5.1 / +2.1 / +0.6; 3 %: +5.2 / +2.9 / +0.4; 10 %: +3.3 / +3.7 / +3.0",
     "sign_count": "positive on every repetition at every budget (9 of 9), established mainly at 10 % where the three repetitions sit within 0.4 of each other"
    },
    {
     "row": "content-map windows",
     "label": "minus plain DINO (FAIR-CSAR chips)",
     "test": "fair_chip_mpc",
     "values": [
      1.6,
      1.1,
      1.1
     ],
     "metric": "paired difference, points",
     "sign_count": "7 of 9"
    },
    {
     "row": "content-map windows",
     "label": "minus no self-supervised training (FAIR-CSAR chips)",
     "test": "fair_chip_mpc",
     "values": [
      4.0,
      4.8,
      5.1
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +6.0 / +3.0 / +2.9; 3 %: +4.9 / +3.4 / +6.2; 10 %: +4.9 / +3.1 / +7.4",
     "sign_count": "positive on every repetition at every budget (9 of 9)"
    },
    {
     "row": "content-map windows, from SARDet-100K",
     "label": "",
     "method_id": "c_rog",
     "test": "sardet_chip_mpc",
     "values": [
      81.8,
      91.9,
      97.1
     ],
     "metric": "mean per-class accuracy, % (the rule 82.4 / 91.9 / 96.8; the control 81.9 / 91.8 / 96.9)"
    },
    {
     "row": "content-map windows, from the FAIR-CSAR tiles",
     "label": "",
     "method_id": "c_f_rog",
     "test": "sardet_chip_mpc",
     "values": [
      80.6,
      91.2,
      97.0
     ],
     "metric": "mean per-class accuracy, % (the rule 82.5 / 90.6 / 96.7; the control 80.7 / 91.6 / 97.0)"
    },
    {
     "row": "content-map windows",
     "label": "minus brightness-rule windows (SARDet-100K chips, SARDet-100K)",
     "test": "sardet_chip_mpc",
     "values": [
      -0.6,
      0.0,
      0.3
     ],
     "metric": "paired difference, points",
     "sign_count": "3 of 9: a null on a saturated test"
    },
    {
     "row": "content-map windows",
     "label": "minus brightness-rule windows (SARDet-100K chips, FAIR-CSAR tiles)",
     "test": "sardet_chip_mpc",
     "values": [
      -1.9,
      0.5,
      0.2
     ],
     "metric": "paired difference, points",
     "splits": "1 %: -0.6 / -2.1 / -3.0",
     "sign_count": "3 of 9: a null on a test with a 1.6 to 3.9-point repetition spread that carries no signal"
    },
    {
     "row": "finder statistics on 300 annotated scenes of SARDet-100K: box centers on an annotated object, rule / big model / content map",
     "label": "",
     "test": "diagnostic",
     "values": [
      6.2,
      12.3,
      23.0
     ],
     "metric": "% (one value per finder); annotated boxes reached 59.9 / 57.3 / 55.5 %; usable boxes per scene 29.5 / 17.5 / 8.7; extent median 10 / 16 / 21 pixels, 95 % below 70 / 44 / about 102"
    },
    {
     "row": "finder statistics on 300 annotated FAIR-CSAR tiles: box centers on an annotated object, rule / big model / content map",
     "label": "",
     "test": "diagnostic",
     "values": [
      1.6,
      3.8,
      5.1
     ],
     "metric": "% (one value per finder); objects reached 33.8 / 41.5 / 49.8 %; usable boxes per tile 30.0 / 17.8 / 13.7"
    }
   ],
   "per_split": "The three finders together: within about two points of each other on every test that can separate methods. The largest gap is the SARMAE finder 1.9 below the rule at 1 % from SARDet-100K, on all three repetitions; the other exception is the content map 1.9 below the rule on the saturated SARDet-100K chips from the tile pile; every other finder-minus-rule mean is within one point. The content map is, if anything, nominally ahead of the rule (7 of 9 comparisons from SARDet-100K, 5 of 9 from the tiles), the SARMAE finder nominally behind (3 of 9); neither difference exceeds about two points, and a 5-of-9 or 7-of-9 count is absence of evidence for a difference, not evidence of a tie. Against random placement: on the ATRNet-STAR chip test each finder beats its own size-matched control at 1 % from both piles, by 6.3 (rule), 6.9 (big model) and 6.5 (content map) points from SARDet-100K and by 2.8, 3.4 and 4.1 from the tiles, on every repetition. On the FAIR-CSAR chips the content map (+2.6, all three repetitions) and the big model (+3.5, all three) beat their controls at 1 %, the brightness rule does not (-0.2 at 1 %; +1.2 and +2.2 at 3 and 10 %); and on that test the three finders score the same (28.5 to 28.9 at 1 %) while their three random controls differ by up to 3.8 points (28.8 / 25.0 / 26.3) depending on the window sizes they draw, so the size of the placement gain there depends on the control more than on the finder. So the rule's advantage over random placement is pile-and-test dependent, while the content map's holds on all three informative tests: 27 comparisons (3 repetitions x 3 budgets x 3 tests) from six trained networks and their six controls, all positive; the three budgets within a repetition share one self-supervised run, so these are comparisons, not independent trials.",
   "why": "Where placement matters (the ATRNet-STAR chip test, from both piles), the gain comes from putting the small views on bright, label-free structure rather than at random; across the range we tested, a finder that centers on annotated objects four times more often (23 % of its regions against 6 % for the rule on SARDet-100K; 5.1 % against 1.6 % on the tiles) does not transfer better. Because every window is cut with room around the region (1.4 to 2.2 times its extent for the wider views, with magnification capped at 2), exact centering matters little by design; what the window must contain is bright structure with its surroundings. The finders were only compared across 6 to 23 % precision (SARDet-100K) and 1.6 to 5.1 % (tiles); all three key on bright or high-contrast structure (the content map is itself weighted by local brightness); no high-precision finder (windows placed on the annotation boxes, labels used only to place views) was run. Placement is established on the ATRNet-STAR chip test from both piles; it is absent on same-archive detection (chapter 15) and on the SARDet-100K chips, and absent for the brightness rule on the FAIR-CSAR chips at 1 and 3 %. Speculation: any further gain would have to come from the view policy or the pile, not from a better finder.",
   "concluded": "The content map that the published method uses to choose its views, dropped into our pipeline as the region finder (their crop sampler was not used, because our recipe sizes each window from the region it sits on), works no better than a brightness rule. The view policy (object-sized windows, no whole-scene views, size-matched control), not the sophistication of the map, carries the result, and the method stays cheap and teacher-free. Third finder, same conclusion: no label-free finder, cheap or expensive, beats the brightness rule by more than the run-to-run spread. In the paper table the entry is labeled 'DINOSAR content map as region finder', not 'DINOSAR baseline': their crop sampler, network, losses, pile and evaluation all differ, so this is not a comparison with their paper's results. The finder question is closed.",
   "caveats": "With three repetitions and a spread of about two points between differently trained networks (the three random controls, which differ only in window sizes, spread 2.5 points on the ATRNet-STAR chips from SARDet-100K, 20.9 / 18.4 / 20.1, and 3.8 on the FAIR-CSAR chips), a difference of one point or less is 'no difference detected', not proof of equality; a real gap of about 3 points at 1 % labels (and up to 6 points on the FAIR-CSAR chips at 10 %) could have gone unnoticed. The content map's small lead at 3 and 10 % from SARDet-100K is on all three repetitions but inside that spread, so we do not count it (both networks were trained and fine-tuned on the same cluster graphics cards, so it is repetition-to-repetition variation, not hardware noise). On the SARDet-100K detection test only the SARMAE finder was compared with the rule (one repetition: 16.9 / 22.5 / 29.8 against 17.1 / 22.7 / 29.6 mAP points, within 0.2, no repeat); the DINOSAR content-map finder was not run there (optional, one repetition, about 6 graphics-card hours). Finder statistics: 8.7 usable regions per scene is counted on the 300 annotated scenes after the 12-pixel extent filter (the full region file holds 10.6 per scene before it, 15.7 per tile); the 95th-percentile extent is 102 pixels on the full pile (104 on the 300-scene check); the rule's 10 / 70 pixels are full-pile values; on the FAIR-CSAR tiles all three finders sit on an annotated object only 2 to 5 % of the time and still transfer the same.",
   "internal_names": "In our files this is called the GradientRegions study: XA RegionDINO object-only, gradient regions (tracker id xa_rog) and gradient-size random windows (xa_rogr); XF gradient regions (xf_rog / xf_rogr); FAIR chip rows fair_rog_tiles500 / fair_rogr_tiles500 (f_rog_t5 / f_rogr_t5); SARDet chip rows regiondino_o_gradient / _random (c_rog / c_rogr, c_f_rog / c_f_rogr); the map port GradientRegions/content_map.py.",
   "prior_work": [
    {
     "name": "DINOSAR",
     "what_they_showed": "the content-map recipe; random-crop DINO reaches 11.78 to 19.76 nearest-neighbor accuracy on ATRNet-STAR with a small transformer; no same-size control, no comparison against a pixel heuristic",
     "link": "https://github.com/kenanking/DINOSAR"
    },
    {
     "name": "Coarse Is Better; Addepalli et al.",
     "what_they_showed": "proposer precision does not pay: a near-random grid beats ground-truth boxes; a saliency-crop gain vanishes once the saliency model's cost is charged",
     "link": "https://ar5iv.labs.arxiv.org/html/2306.04244"
    }
   ],
   "links": [
    {
     "text": "classification table",
     "href": "classification.html"
    },
    {
     "text": "FAIR-CSAR chip table",
     "href": "fair.html"
    },
    {
     "text": "SARDet-100K chip table",
     "href": "chips.html"
    },
    {
     "text": "conclusions",
     "href": "conclusions.html"
    }
   ],
   "figures": [
    "/file/GradientRegions/outputs/regions_sardet/regions_preview.png",
    "/file/GradientRegions/outputs/regions_fair_tiles/regions_fair_tiles_preview.png"
   ]
  },
  {
   "id": "archive-reselection-does-not-fix-plain-training",
   "chapter_id": "ch22-reselect",
   "conclusion_ids": [
    "c15"
   ],
   "colour": "green",
   "colour_note": "green for the test itself, which nobody had run; the gray badge marks the cause, which stays open",
   "badges": [
    {
     "claim": "The first test that trains on parts of a radar scene archive to see which content matters (an 'ablation'): the structure-rich half, the emptier half, land, sea and a random half, at matched steps and warm-up",
     "colour": "green"
    },
    {
     "claim": "The empty-view explanation does not hold up: cutting the share of empty wide views from 51 % to 2.5 % buys about 1 to 2 points against a 3-to-5-point deficit to the start and a 5-point gap to FAIR-CSAR; the land-only pile, whose view statistics are closest to the tiles', is no better than the sea-only pile",
     "colour": "green",
     "note": "a null on our own hypothesis; what was tested is one concrete way of measuring 'empty' (the share of views where our brightness rule finds nothing)"
    },
    {
     "claim": "Halving the pile is not what matters (a random half with twice the passes matches the whole within about a point; only a 2x range was tested)",
     "colour": "green"
    },
    {
     "claim": "What makes SARDet-100K a poor pile is kept by all five large overlapping parts; the cause is open. The one property every part keeps and FAIR-CSAR lacks: 78 % of its pictures are smaller than 512 pixels (76 % at 256 pixels) and are stretched to 512 before the views are cut (the parts keep 72 to 88 % such pictures: land 71.5 %, sea 88.2 %), while every tile is a native 512-pixel cut",
     "colour": "grey"
    }
   ],
   "plain_title": "Training plain DINO on any of five fixed parts of SARDet-100K (the scenes with more bright structure, the land collections, a random half) leaves it within about two points of the whole-archive run and still below no self-supervised training at 1 % labels: choosing better scenes does not do what cutting better views does.",
   "one_line_why_colour": "No radar paper has split a scene archive by content and trained on each part for the same number of steps to see what makes it a good or bad self-supervised pile; none of our five re-selections lifts the network above the ImageNet start at 1 % labels, so our own 'too many empty-water views' explanation did not survive its direct test, and the claim sharpens: curating the archive does not repair the harm, object windows do.",
   "status": "established null (3 repetitions, 3 budgets, five parts)",
   "date": "2026-11-27",
   "datasets": {
    "ssl_pool": "plain DINO on each of five fixed parts of the 94,034-scene SARDet-100K pile, lists committed, no labels read: the structure-rich half (47,017 scenes above the pile's median label-free bright-area fraction of 15.1 %), the emptier half (47,017 at or below it; the two halves are disjoint and together make the pile), a random half (47,017, the size check), the land collections (57,036 scenes from the five collections the archive calls OGSOD, MSAR, SAR-AIRcraft, SIVED and SADD), the sea collections (36,998 from the four it calls Shipdataset, HRSID, SSDD and AIR_SARShip); trained for the same number of optimizer steps as the whole-archive run (matched to within 0.1 %: 146,800 / 146,800 / 146,800 / 147,015 / 146,812 against 146,900; warm-up matched to within 3 %: 14,680 / 14,256 / 14,450 against 14,690), which is 200 / 200 / 200 / 165 / 254 passes; three repetitions",
    "finetune_set": "ATRNet-STAR labeled sets (652 / 1,961 / 6,542 chips), exactly like the whole-archive run",
    "test_set": "ATRNet-STAR official test set, 29,284 chips"
   },
   "purpose": "The direct test of the explanation proposed after chapter 19: 'plain DINO fails on this archive because too many of its views hold no bright structure'. 'Empty' here means a view in which our brightness rule finds no bright structure (less than 1 % of the window covered by its usable regions).",
   "compared": [
    {
     "a": "each part",
     "b": "plain DINO on the whole archive",
     "why_fair": "same recipe, steps, warm-up, repetitions and labeled sets; only the scene list differs"
    },
    {
     "a": "each part",
     "b": "no self-supervised training",
     "why_fair": "every self-supervised result is compared with the ImageNet start"
    },
    {
     "a": "the structure-rich half",
     "b": "the emptier half",
     "why_fair": "two disjoint halves of equal size, same passes; only the content differs"
    },
    {
     "a": "the land collections",
     "b": "the sea collections",
     "why_fair": "the interpretable division; it also changes picture count, sensors and resolution"
    },
    {
     "a": "the random half",
     "b": "the whole archive and the two halves",
     "why_fair": "what fewer pictures with more passes does on its own"
    },
    {
     "a": "plain DINO on the FAIR-CSAR tiles",
     "b": "the whole archive, the land collections and the structure-rich half",
     "why_fair": "the comparison point the explanation had to reach; same method and test; the tile run is step-matched at 148,500 but had 500 passes over 19,036 tiles and a shorter warm-up of 2,970 steps"
    }
   ],
   "results": [
    {
     "row": "no self-supervised training",
     "label": "",
     "method_id": "a0",
     "test": "atrnet_acc",
     "values": [
      20.7,
      43.4,
      71.7
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "plain DINO, the whole archive (94,034 scenes, 100 passes)",
     "label": "",
     "method_id": "xa_dino",
     "test": "atrnet_acc",
     "values": [
      17.8,
      41.8,
      72.3
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "plain DINO, the structure-rich half",
     "label": "",
     "method_id": "xa_dino_dense",
     "test": "atrnet_acc",
     "values": [
      16.9,
      42.3,
      72.0
     ],
     "metric": "accuracy, %",
     "splits": "1 %: 17.2 / 17.8 / 15.7"
    },
    {
     "row": "plain DINO, the emptier half",
     "label": "",
     "method_id": "xa_dino_sparse",
     "test": "atrnet_acc",
     "values": [
      15.6,
      40.3,
      72.2
     ],
     "metric": "accuracy, %",
     "splits": "1 %: 14.8 / 14.9 / 17.1"
    },
    {
     "row": "plain DINO, a random half (the size check)",
     "label": "",
     "method_id": "xa_dino_random",
     "test": "atrnet_acc",
     "values": [
      17.4,
      42.9,
      72.1
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "plain DINO, the land collections",
     "label": "",
     "method_id": "xa_dino_land",
     "test": "atrnet_acc",
     "values": [
      15.8,
      40.6,
      72.1
     ],
     "metric": "accuracy, %",
     "splits": "3 %: 40.9 / 42.2 / 38.7"
    },
    {
     "row": "plain DINO, the sea collections",
     "label": "",
     "method_id": "xa_dino_sea",
     "test": "atrnet_acc",
     "values": [
      16.4,
      42.5,
      72.0
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "plain DINO on the FAIR-CSAR tiles (chapter 19), for contrast",
     "label": "",
     "method_id": "xf_dino",
     "test": "atrnet_acc",
     "values": [
      22.6,
      47.5,
      74.2
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "object-window training on the whole SARDet-100K (chapter 11), for contrast",
     "label": "",
     "method_id": "xa_ro",
     "test": "atrnet_acc",
     "values": [
      27.2,
      49.0,
      73.7
     ],
     "metric": "accuracy, %"
    },
    {
     "row": "the structure-rich half",
     "label": "minus the whole archive",
     "test": "atrnet_acc",
     "values": [
      -0.9,
      0.4,
      -0.3
     ],
     "metric": "paired difference, points",
     "splits": "1 %: 0.0 / -0.3 / -2.4",
     "sign_count": "4 of 9"
    },
    {
     "row": "the emptier half",
     "label": "minus the whole archive",
     "test": "atrnet_acc",
     "values": [
      -2.2,
      -1.6,
      -0.1
     ],
     "metric": "paired difference, points",
     "sign_count": "1 of 9"
    },
    {
     "row": "a random half",
     "label": "minus the whole archive",
     "test": "atrnet_acc",
     "values": [
      -0.3,
      1.1,
      -0.1
     ],
     "metric": "paired difference, points",
     "splits": "3 %: +0.8 / +1.4 / +1.1",
     "sign_count": "5 of 9: matches within about a point"
    },
    {
     "row": "the land collections",
     "label": "minus the whole archive",
     "test": "atrnet_acc",
     "values": [
      -2.0,
      -1.3,
      -0.2
     ],
     "metric": "paired difference, points",
     "sign_count": "2 of 9"
    },
    {
     "row": "the sea collections",
     "label": "minus the whole archive",
     "test": "atrnet_acc",
     "values": [
      -1.4,
      0.6,
      -0.3
     ],
     "metric": "paired difference, points",
     "sign_count": "3 of 9"
    },
    {
     "row": "the structure-rich half",
     "label": "minus no self-supervised training",
     "method_id": "xa_dino_dense",
     "test": "atrnet_acc",
     "values": [
      -3.9,
      -1.2,
      0.2
     ],
     "metric": "paired difference, points",
     "splits": "1 %: -3.6 / -3.0 / -5.0; 3 %: -0.4 / -0.2 / -2.9; 10 %: +0.7 / +0.1 / -0.1",
     "sign_count": "below the start on every repetition at 1 %; 2 of 9 positive, both at 10 %; at 1 % all 15 comparisons of the five parts are below the start (they share the same three photo-start runs); at 10 % every pile sits within half a point above the start"
    },
    {
     "row": "the emptier half",
     "label": "minus no self-supervised training",
     "method_id": "xa_dino_sparse",
     "test": "atrnet_acc",
     "values": [
      -5.2,
      -3.2,
      0.4
     ],
     "metric": "paired difference, points",
     "splits": "1 %: -5.9 / -6.0 / -3.6; 3 %: -2.9 / -2.1 / -4.5; 10 %: +1.2 / +0.3 / -0.2",
     "sign_count": "below on every repetition at 1 and 3 %; 2 of 9 positive, both at 10 %"
    },
    {
     "row": "a random half",
     "label": "minus no self-supervised training",
     "method_id": "xa_dino_random",
     "test": "atrnet_acc",
     "values": [
      -3.3,
      -0.5,
      0.4
     ],
     "metric": "paired difference, points",
     "splits": "1 %: -3.7 / -3.7 / -2.6; 3 %: -0.6 / +0.2 / -1.2; 10 %: -0.0 / +0.8 / +0.5",
     "sign_count": "below on every repetition at 1 %; 3 of 9 positive"
    },
    {
     "row": "the land collections",
     "label": "minus no self-supervised training",
     "method_id": "xa_dino_land",
     "test": "atrnet_acc",
     "values": [
      -5.0,
      -2.8,
      0.4
     ],
     "metric": "paired difference, points",
     "splits": "1 %: -5.0 / -4.5 / -5.4; 3 %: -1.9 / -0.8 / -5.8; 10 %: +0.9 / +0.5 / -0.3",
     "sign_count": "below on every repetition at 1 and 3 %; 2 of 9 positive"
    },
    {
     "row": "the sea collections",
     "label": "minus no self-supervised training",
     "method_id": "xa_dino_sea",
     "test": "atrnet_acc",
     "values": [
      -4.3,
      -0.9,
      0.3
     ],
     "metric": "paired difference, points",
     "splits": "1 %: -4.2 / -5.3 / -3.6; 3 %: -0.1 / +0.2 / -2.9; 10 %: +0.4 / +0.4 / +0.0",
     "sign_count": "below on every repetition at 1 %; 4 of 9 positive, three of them at 10 %"
    },
    {
     "row": "the structure-rich half",
     "label": "minus the emptier half",
     "test": "atrnet_acc",
     "values": [
      1.3,
      2.0,
      -0.2
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +2.4 / +2.9 / -1.4; 3 %: +2.5 / +1.9 / +1.6; 10 %: -0.5 / -0.2 / +0.1",
     "sign_count": "not detected at 1 %; about 2 points on all three repetitions at 3 %; a tie at 10 %"
    },
    {
     "row": "a random half",
     "label": "minus the emptier half",
     "test": "atrnet_acc",
     "values": [
      1.9,
      2.7,
      null
     ],
     "metric": "paired difference, points (1 and 3 % labels)",
     "sign_count": "positive on all three repetitions at both budgets: the emptier half is worse than a random half"
    },
    {
     "row": "a random half",
     "label": "minus the structure-rich half",
     "test": "atrnet_acc",
     "values": [
      0.6,
      0.7,
      null
     ],
     "metric": "paired difference, points (1 and 3 % labels)",
     "sign_count": "a tie: the structure-rich half equals a random half of the same size, so 'the emptier half is worse', not 'the structure-rich half is better'"
    },
    {
     "row": "the land collections",
     "label": "minus the sea collections",
     "test": "atrnet_acc",
     "values": [
      -0.6,
      -1.9,
      0.1
     ],
     "metric": "paired difference, points",
     "splits": "1 %: -0.9 / +0.7 / -1.8; 3 %: -1.8 / -1.0 / -2.9; 10 %: +0.4 / +0.2 / -0.4",
     "sign_count": "a tie at 1 and 10 %; land below sea on all three repetitions at 3 %: no sign of the predicted land advantage"
    },
    {
     "row": "plain DINO on the FAIR-CSAR tiles",
     "label": "minus the land collections",
     "test": "atrnet_acc",
     "values": [
      6.8,
      6.9,
      2.1
     ],
     "metric": "paired difference, points",
     "sign_count": "positive on every repetition at every budget (9 of 9)"
    },
    {
     "row": "plain DINO on the FAIR-CSAR tiles",
     "label": "minus the whole archive",
     "test": "atrnet_acc",
     "values": [
      4.8,
      5.6,
      1.9
     ],
     "metric": "paired difference, points",
     "splits": "1 %: +5.3 / +4.6 / +4.5",
     "sign_count": "positive on every repetition at every budget (9 of 9): the gap the explanation had to close, seen on every repetition with a paired spread under one point"
    },
    {
     "row": "share of wide training views with no bright structure: whole archive / structure-rich half / emptier half",
     "label": "",
     "test": "diagnostic",
     "values": [
      27.0,
      2.5,
      51.4
     ],
     "metric": "% in that order; small views 42.3 / 11.0 / 73.5 %; near-empty pictures 9.5 / 0.0 / 19.0 %; wide views holding an annotated object 32 / 38 / 27 %"
    },
    {
     "row": "share of wide training views with no bright structure: random half / land collections / sea collections",
     "label": "",
     "test": "diagnostic",
     "values": [
      27.0,
      14.4,
      46.2
     ],
     "metric": "% in that order; small views 42.3 / 27.0 / 65.6 %; near-empty pictures 9.4 / 4.3 / 17.5 %; wide views holding an annotated object 33 / 35 / 30 %"
    },
    {
     "row": "share of wide training views with no bright structure: FAIR-CSAR tiles",
     "label": "",
     "test": "diagnostic",
     "values": [
      13.4,
      null,
      null
     ],
     "metric": "% (one value); small views 19.8 %; near-empty pictures 7.3 %; wide views holding an annotated object 10 %"
    }
   ],
   "per_split": "Every part is below the start at 1 % on every repetition (2.6 to 6.0 points per repetition; means 3.3 to 5.2; 15 of 15 comparisons, which share the same three photo-start runs). At 3 % no part rises above the start: the emptier half is clearly below on every repetition (2.1 to 4.5); the structure-rich half, the random half, land and sea are within one to three points of it and cannot be separated from it at this precision. At 10 % every pile, the whole archive included, sits within half a point above the start (+0.2 to +0.5). The structure-rich half is 3.9 below the start at 1 %, not above it at 3 %, and 5.7 / 5.2 below the tile-trained network at 1 / 3 % on every repetition. Structure-rich minus emptier: about 2 points at 3 % on all three repetitions, not detected at 1 %, a tie at 10 %; the random half sits with the structure-rich half, not the emptier one. Land minus sea: no sign of the predicted land advantage (a tie at 1 and 10 %; at 3 % land is below sea on all three repetitions). Land, whose wide-view statistics look like the tiles' (14 % against 13 % empty; its small-view share, 27 %, is above the tiles' 20 %), is 6.8 / 6.9 / 2.1 points below DINO on the tiles on every repetition. The random half matches the whole archive within about a point (a point above it at 3 % on every repetition, a difference the size of our hardware noise), so halving the pile is not what matters here (only a 2x range was tested). The structure-rich half also matches FAIR-CSAR on the other natural measure, the mean bright fraction per wide view (0.54 against 0.60; whole archive 0.29), so the null does not hinge on the 'no bright structure' threshold. Spread across the six piles: 2.2 / 2.7 / 0.3 points.",
   "why": "The explanation does not hold up in the direct test. The half of the archive whose views almost never lack bright structure (2.5 % of wide views, cleaner than the tiles' 13 %) transfers like the whole archive and like a random half of the same size, and stays 3.9 points below the start at 1 % labels. Whatever makes this archive a poor pile for plain DINO is present in each of the five large parts we tried (each a third to two thirds of the archive, none a single collection). One property every part keeps and FAIR-CSAR lacks: about three quarters of the archive's pictures (73,423 of 94,034; 71,737 at 256 pixels, 795 at 224 pixels) are small pictures stretched to 512 pixels before the views are cut, so a view holds a quarter of the real detail a tile view holds; the parts keep 72 to 88 % such pictures (land 71.5 %, sea 88.2 %), every tile is a native 512-pixel cut at 1 m. Candidates that remain: (a) the sensor and resolution mix (nine collections from 0.1 m airborne imagery to 25 m satellite imagery, a 250-fold spread), weakened but not excluded, because the land part is 97 % two sensors of the same radar band (C-band) at 1 to 3 m and still transfers 5.0 below the start at 1 %; (b) the picture size and upscaling just described; (c) the mixture of four to nine source collections itself, since no single-collection pile was run. Because the collections map almost one-to-one onto object classes, land against sea is also aircraft, bridges and vehicles against ships, so the pile closer in object type to vehicles still did no better.",
   "concluded": "None of five content-based re-selections repaired the harm; object-sized views on bright structure do. Changing where the views are cut inside each picture (+6.4 / +5.5 / +2.0 over the start from the whole archive) did what none of our five re-selections of which pictures are in the pile did (3.3 to 5.2 below the start at 1 % for every part). The paper's claim becomes: whether plain whole-scene self-supervised training helps a compact network depends on the archive and on the training method (from this archive, DINO hurts while SparK helps, +1.9 / +4.6 / +2.2; from FAIR-CSAR, DINO helps); re-selecting the archive's scenes by content does not change DINO's sign; object-sized views on bright structure do. Chapter 19's mechanism sentence is marked 'tested directly here and not supported: the share of views without bright structure explains at most 1 to 2 points'. The archive-level cause stays open.",
   "caveats": "A null at three-repetition precision (differences of about 1 to 2 points are detectable at 3 and 10 %, about 2.5 points at 1 % for the structure-rich and emptier halves, whose paired spread reaches 2.4); one architecture, one target test, one self-supervised method on the parts (plain DINO); the structure-rich / emptier division moves source shares along with content; the five parts are large and overlapping, not single collections; the whole-archive reference was trained with the original DINO code and the parts with the plain mode of our own training program (two versions of the program), which matched the original within about a point on the chip pile (-1.1 / +0.3 / -0.3), so sub-point differences against the whole-archive run are not interpretable either way (comparisons to the start are unaffected; the cleanest same-engine, same-size statement is structure-rich minus random half: -0.5 / -0.6 / -0.1); the tile comparison run is step-matched but not warm-up-matched; at 3 % the start's run on one repetition is 1.5 points above the other two (44.5 against 42.8 / 43.0), which is where the largest 3 % deficits come from; the 1 % comparisons share the same three photo-start runs across the five parts; the land-against-tiles and structure-rich-against-tiles comparisons are not emitted by the comparison script (it compares the parts with the whole archive and with the start) and come from the per-repetition difference file; the pass counts for these runs come from the fine-tune records.",
   "how_sure": "The explanation predicted an effect the size of the gap between the two archives, +4.8 / +5.6 points at 1 / 3 % labels, seen on every repetition with a paired spread under one point. Our runs could have detected an effect about half that size at 1 % and a third of it at 3 %. The largest movement of the two parts the explanation favored (the structure-rich half and the land collections) toward the tile result is +0.4 at 3 %; no part moves more than +1.1 (the random half at 3 %), against the +4.8 / +5.6 the explanation predicted, so the predicted effect is absent, not merely unproven. Cutting the share of empty wide views from 51 % to 2.5 % buys about 1 to 2 points at 1 and 3 % labels, against a 3-to-5-point deficit to the start and a 5-point gap to FAIR-CSAR.",
   "internal_names": "In our files this is called the PoolComposition study and the rows 'XA DINO on SARDet dense / sparse / random half / land / sea' (tracker ids xa_dino_dense / xa_dino_sparse / xa_dino_random / xa_dino_land / xa_dino_sea); pile definitions in RegionSSL/rssl/pools.py; scene lists in PoolComposition/data; view statistics RegionSSL/outputs/pool_hit_rate_sardet_<part>.json; per-repetition differences in story_notes/pair_counts.txt.",
   "prior_work": [
    {
     "name": "The 2025 AFRL status report",
     "what_they_showed": "pile composition matters when chips are added to a scene pile; no ablation of a scene pile's content",
     "link": "https://arxiv.org/html/2509.21722"
    },
    {
     "name": "SARATR-X, SARATR-X-v2, XuanJian-DINOSAR, SARMAE",
     "what_they_showed": "mixed chip-and-scene piles, never ablated",
     "link": "https://arxiv.org/html/2607.23238v4"
    },
    {
     "name": "Agrawal et al. 2026; Lahrichi et al. 2025; VHR-Bench (optical)",
     "what_they_showed": "scene-centric pretraining underperforms the photo start on small-object and high-resolution tasks; resolution mismatch offered as the explanation",
     "link": "https://arxiv.org/html/2611.13849"
    }
   ],
   "links": [
    {
     "text": "classification table",
     "href": "classification.html"
    },
    {
     "text": "conclusions",
     "href": "conclusions.html"
    }
   ],
   "figures": [
    "story/img/sardet_scenes.jpg",
    "story/img/windows_vs_regions.jpg"
   ]
  }
 ],
 "threads": [
  {
   "id": "does-ssl-help-a-small-model",
   "title": "Does self-supervised training help a small network at all?",
   "story": "Start with the simplest test (same chips in, same chips out): yes, hugely at 1 % labels. A metadata trick adds more but needs the sensor's record of the viewing angle. On a hard 22-class dataset the dataset's own scenes help by 2 to 4 points once trained long enough. The detection task shows a modest, consistent gain from small training windows. The SARDet-100K chip test cut from SARDet-100K's own boxes is too easy to show anything.",
   "finding_ids": [
    "ssl-on-own-chips-helps",
    "metadata-centred-side-result",
    "own-scenes-help-on-fair-csar",
    "detection-small-windows-help-placement-does-not",
    "sardet-own-chips-too-easy"
   ]
  },
  {
   "id": "scene-archives-vs-object-chips",
   "title": "Big scene archives versus small object chips: when does scene training hurt?",
   "story": "The realistic setting (a big unlabeled scene archive, a few labeled chips from elsewhere) first gave a loss: two of three methods ended below no self-supervised training, and the maps of where the network looks showed why (attention on backgrounds). SparK was the exception. The same loss repeated on a second chip test. Then a second archive gave a gain instead of a loss, so the archive decides. Re-selecting SARDet-100K's scenes by content did not turn the loss into a gain; the cause stays open.",
   "finding_ids": [
    "scene-archive-training-hurts-on-sardet",
    "where-the-network-looks",
    "masked-image-method-is-the-exception",
    "sardet-to-fair-repeats-the-pattern",
    "second-archive-fair-to-atrnet",
    "archive-reselection-does-not-fix-plain-training"
   ]
  },
  {
   "id": "where-to-cut-the-views",
   "title": "Where to cut the training views: object-sized windows on bright structure",
   "story": "Cutting the views around label-free bright blobs, and dropping the whole-scene views, turned the loss into the best cross-dataset result. Keeping the scene views loses most of it; on a pile that is already chips it does nothing. On detection the window size is the win and placement adds nothing; the size sweep shows the size lever flattening at about a quarter of the scene while placement stays worth five points for chip transfer. From a second archive the placement gain repeats on every repetition.",
   "finding_ids": [
    "object-window-training-fixes-transfer",
    "keeping-scene-views-loses-the-gain",
    "object-windows-do-not-help-on-chip-pool",
    "detection-small-windows-help-placement-does-not",
    "window-size-sweep",
    "second-archive-fair-to-atrnet",
    "sardet-to-fair-repeats-the-pattern"
   ]
  },
  {
   "id": "does-a-smarter-region-finder-help",
   "title": "Does a smarter region finder help?",
   "story": "The brightness rule is crude. A large pretrained radar model's attention and the published content map from a competing paper were each run as the region finder inside the same recipe, with their own size-matched controls. Both tie the rule on every test that can tell, while beating random placement, so what the windows need is bright structure, not precise objects, and the method stays cheap and teacher-free.",
   "finding_ids": [
    "object-window-training-fixes-transfer",
    "foundation-model-finder-ties-the-rule",
    "own-scenes-help-on-fair-csar",
    "second-archive-fair-to-atrnet",
    "content-map-finder-ties-the-rule"
   ]
  },
  {
   "id": "which-archive-and-why",
   "title": "Which archive, and why do the two archives differ?",
   "story": "SARDet-100K hurts plain DINO on two chip tests; FAIR-CSAR helps on the ATRNet-STAR chips. The archives differ in how often a training window holds any bright structure (27 / 42 % empty against 13 / 20 %), but training on the structure-rich or land-only parts of SARDet-100K did not help, so that is at most a minor part of the cause. Open candidates: the mix of nine sensors at 0.1 to 25 m and the 78 % of small upscaled pictures, against one sensor at 1 m. Object-window training is above the start from both archives, which is the practical answer while the cause is open.",
   "finding_ids": [
    "scene-archive-training-hurts-on-sardet",
    "sardet-to-fair-repeats-the-pattern",
    "second-archive-fair-to-atrnet",
    "archive-reselection-does-not-fix-plain-training",
    "object-window-training-fixes-transfer"
   ]
  }
 ],
 "limits": [
  "One network design (about 2.2 million adjustable numbers in the picture-reading part; about 3.5 million with the discarded photo-classification head). Whether the effects survive a larger network is unknown; small-model studies predict they would shrink.",
  "Three repetitions per budget, each with its own self-supervised seed and labeled draw but a fixed fine-tune seed; how much a different random seed alone changes a result is not measured separately. Repetition-to-repetition noise is about one point; between differently trained networks about two points (three random-place controls that differ only in window sizes spread 2.5 points on the ATRNet-STAR chips and 3.8 on the FAIR-CSAR chips); no formal statistical tests for differences under two points; on the FAIR-CSAR chips the placement gain depends on which control is subtracted.",
  "The FAIR-CSAR networks had 500 passes over 19,036 tiles, the SARDet-100K networks 100 passes over 94,034 scenes; the number of training steps is matched (148,500 against 146,900) but repetitions per picture are not, and the FAIR-CSAR warm-up (the opening stretch of training during which the step size is slowly raised) was shorter (2,970 against 14,690 steps); the archive-part runs had 165 to 254 passes.",
  "DINOSAR (Tang et al., accepted 4 November 2026) published content-aware view selection for radar self-supervised training first, on 7 million tiles with a large transformer; our contribution is the controls, the scenes-only piles, the dropped whole-scene views, the compact network and the negative cases. We ran their map, not their recipe.",
  "The negative transfer holds for SARDet-100K, not for FAIR-CSAR, and its cause is open: the empty-view share is at most a minor part; the candidates are the nine collections' sensors and resolutions from 0.1 m to 25 m (weakened, because the land-only part at 1 to 3 m still hurts), the 78 % of the archive's pictures that are smaller than 512 pixels (76 % at 256 pixels) and are stretched to 512 while every tile is native, and the mixture of collections itself.",
  "The archive-part test used one self-supervised method (plain DINO); SparK transfers positively from the same archive, which is unexplained, so 'the archive decides' is a statement about DINO-style whole-scene training.",
  "Only plain DINO was given the object-window recipe; LeJEPA and SparK were not.",
  "The whole-archive reference and the archive parts come from two code paths that agree within about a point, so sub-point differences between them are not interpretable.",
  "The share of the gain that placement explains differs between the ATRNet-STAR chips (two thirds) and the FAIR-CSAR chips (a smaller, noisier share); unexplained.",
  "The where-the-network-looks maps have peak-in-box percentages but no background-only control and no significance test; a reviewer will not accept pictures alone.",
  "No large radar foundation model has been fine-tuned under our 1 / 3 / 10 % protocol, so our 35 % at 1 % labels cannot be placed next to published results; the number of adjustable numbers and the time one picture takes on an ordinary processor are still to be measured.",
  "ATRNet-STAR training chips sit inside the self-supervised piles of several published foundation models; ours exclude the test chips; the paper must state both. The vehicle benchmark's own division into training and test is per picture, so test chips have near-copies in training, which inflates every method equally.",
  "No random-start-then-self-supervised control, so nothing is claimed about the photo start itself.",
  "In the window-size sweep, window size and magnification are bundled; the 32-pixel windows did not reproduce the random-place control; detection for the sweep and for the SARMAE finder is on one repetition; detection with the DINOSAR content-map finder was not run.",
  "The SARDet-100K chip test carries no signal; the FAIR-CSAR chip test has no external comparator yet and needs one published-style number.",
  "The metadata-grouped variant needs the sensor's recording notes (metadata) and was not checked against the literature; on the detection archive it equals its scrambled control.",
  "The two newest findings (chapters 21 and 22) landed on 2026-11-27 and have not yet been through the literature check.",
  "Everything that goes into the paper is to be re-run under one controlled protocol once the story is fixed."
 ],
 "next": [
  "No more finder runs: the finder question is closed.",
  "The archive-level cause, cheapest first: plain DINO on one clean single-collection pile at native size and resolution (SAR-AIRcraft: Gaofen-3, 1 m, native 512-pixel pictures, 13,581 scenes, which matches FAIR-CSAR on all three); then the tiles shrunk to 2 meters per pixel (already built) to test resolution; then the reverse direction (practice on the ATRNet-STAR chips, test on the two archives' chips). None is needed for the method claim.",
  "For the paper: a second compact network design; one public radar foundation model fine-tuned under our protocol with parameter count and processor latency beside the compact network; significance across repetitions for the sub-two-point differences; a background-only control for the attention maps; one published-style number on the FAIR-CSAR chips; the related-work section around DINOSAR.",
  "Optional: detection with the DINOSAR content-map finder (one repetition, about 6 graphics-card hours)."
 ],
 "scale_of_work": {
  "ssl_runs": 129,
  "ssl_runs_detail": "99 on scene or tile piles, 30 on the ATRNet-STAR chip pile",
  "finetunes": 762,
  "finetunes_detail": "351 ATRNet-STAR chip classification, 114 detection, 171 easy-chip classification, 126 hard-chip classification",
  "gpu_hours": 930,
  "finetune_hours": 138,
  "hardware": "nearly all on the university cluster's graphics cards (A100 model)",
  "counting_rule": "counted from the run records on disk on 2026-11-27, quick test runs excluded",
  "footnote": "The status document of 2026-11-26 uses a narrower rule: 87 self-supervised runs, 531 fine-tune results, about 640 graphics-card hours before the two newest studies, which added 27 runs and 135 results."
 },
 "method_ids_used": {
  "classification": [
   "a0",
   "a1",
   "a2",
   "a3",
   "p4",
   "p4perm",
   "p4d",
   "xa_dino",
   "xa_lejepa",
   "xa_spark",
   "xa_rso",
   "xa_rsor",
   "xa_ro",
   "xa_ror",
   "xa_vs32",
   "xa_vs64",
   "xa_vs128",
   "xa_vs256",
   "xa_vs512",
   "xa_rot",
   "xa_rotr",
   "xf_dino",
   "xf_ro",
   "xf_ror",
   "xf_rot",
   "xf_rotr",
   "xa_rog",
   "xa_rogr",
   "xa_dino_land",
   "xa_dino_sea",
   "xa_dino_dense",
   "xa_dino_sparse",
   "xa_dino_random",
   "xf_rog",
   "xf_rogr",
   "xi_dino",
   "xi_rso",
   "xi_rsor",
   "xi_ro",
   "xi_ror"
  ],
  "detection": [
   "d_base",
   "d_dino",
   "d_lejepa",
   "d_spark",
   "d_cond",
   "d_condp",
   "d_ro",
   "d_ror",
   "d_vs32",
   "d_vs64",
   "d_vs128",
   "d_vs256",
   "d_vs512",
   "d_rot",
   "d_rotr",
   "d_rso",
   "d_rsor"
  ],
  "chips": [
   "c_base",
   "c_dino",
   "c_lejepa",
   "c_spark",
   "c_rso",
   "c_rsor",
   "c_ro",
   "c_ror",
   "c_rot",
   "c_rotr",
   "c_rog",
   "c_f_dino",
   "c_f_ro",
   "c_f_ror",
   "c_f_rot",
   "c_f_rotr",
   "c_f_rog"
  ],
  "fair_chips": [
   "f_base",
   "f_dino_t",
   "f_ro_t",
   "f_ror_t",
   "f_dino_t5",
   "f_ro_t5",
   "f_ror_t5",
   "f_rot_t5",
   "f_rotr_t5",
   "f_rog_t5",
   "f_rogr_t5",
   "f_sd_dino",
   "f_sd_ro",
   "f_sd_ror"
  ]
 },
 "_notes": [
  "Written 2026-11-27 by the content writer from story_notes/final_outline.md and data_schema.md; numbers from the compare tables and pair_counts.txt.",
  "Figure 'key' fields quote labels printed on the images (internal names), as data_schema.md allows; 'internal_names' is the only other place internal names appear.",
  "Chapter 23 carries the limits and the what-is-next list as text blocks; STORY.limits and STORY.next hold the same items for a sidebar or the footer; render one of the two in the page body, not both.",
  "Row means typed in 'values' follow the compare tables' printed means (the mean of the unrounded repetition values, rounded once); round-each-repetition-first reproduces them in all but about 25 cells, which differ by 0.1; see story_notes/content_report.md."
 ]
};