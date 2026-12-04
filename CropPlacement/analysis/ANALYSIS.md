# When does putting DINO's crops on bright spots help, and why?

Plain DINO cuts its training crops at random places. Our change keeps every crop the same size and the same
number of crops, but places them on bright spots. This folder collects what we need to say **in which situations
that helps, why, and where those situations show up in real use**.

## Three kinds of evidence

| # | What we measure | Tool | Needs training? | Status |
|---|---|---|---|---|
| 1 | What the training crops show (object in the center / at least half an object / less than half / no object) | `../measure.py` | no | done for all three datasets |
| 2 | What the trained model learned: where it looks, and whether its features tell an object from empty ground or from a bright empty patch | `looks.py` | no (uses the finished SSL models) | built, runs on CRC |
| 3 | Where the test score changes: every test split into situations (object size, surroundings, object type, imaging conditions) | `situations.py` | no (uses the saved predictions of every test) | built, runs on the PC |

How they connect: (1) shows plain DINO wastes crops on some datasets, (2) shows whether our crops change what the
model pays attention to, and (3) shows whether that change pays off in the situations where we expect it.

## The situations, and why each one matters in practice

| Situation | How we split the test | Where it matters in practice | Why crop placement should matter |
|---|---|---|---|
| Small object in a big picture | object size in the picture, three equal groups (small / medium / large) | wide-area search: ships in a large sea scene, vehicles in open terrain | random crops mostly miss small objects, so plain DINO rarely trains on them |
| Empty vs busy surroundings | sea sources vs land sources (SARDet-100K); objects alone vs with neighbors | maritime surveillance (open sea) vs port and city monitoring | in empty scenes random crops land on plain water; in busy scenes they hit something anyway |
| Object type | ship, aircraft, car, tank, bridge, harbor; FAIR-CSAR categories; ATRNet-STAR's 40 vehicles | ship tracking, airfield monitoring, ground vehicle recognition, infrastructure checks | compact bright objects are what the rule finds; long or spread-out ones (bridges, harbors) less so |
| Imaging conditions | ATRNet-STAR: radar band, polarization, look-down angle, viewing direction, background scene; FAIR-CSAR: satellite | one model used on images from different sensors and angles | shows whether a gain holds across conditions or comes from one easy case |
| Few labels | 1 %, 3 %, 10 % of the labels | a new sensor or a new target with only a few labeled examples | SSL matters most when labels are scarce |
| Detection | precision for small / medium / large objects, per source | the same applications, but the model must also find the object | finding small objects in big scenes is where wasted crops should hurt most |

## What the predictions say

Written before any of this was run: `../PREDICTIONS_2026-12-04.md` (by dataset), `_note2.md` (crop groups),
`_note3.md` (sources inside SARDet-100K, and what the models look at). They are judged exactly as written.

## Output files

- `../outputs/analysis/situations.json` + `situations.md`: every test, every situation, every label amount;
  scores of plain DINO (random crops) and of each crop finder, both shown, with how many of the 3 repeats agree.
- `../outputs/analysis/looks_per_model.csv`, `looks_per_picture.csv` and `looks.md`: the model checks.
