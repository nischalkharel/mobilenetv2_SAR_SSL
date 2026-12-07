# Clean runs: are they comparable? (2026-12-07T15:17:44)

SSL runs finished: 36 of 36

- ATRNet-STAR: 108 of 108 fine-tunes scored
- SARDet-100K: 108 of 108 fine-tunes scored
- FAIR-CSAR: 108 of 108 fine-tunes scored
- SARDet-100K detection: 72 of 108 fine-tunes scored

| check | passed | failed |
|---|---|---|
| SSL: datasets train within 2 % of the same steps | 2 | 0 |
| SSL: datasets use the same settings except dataset and epochs | 2 | 0 |
| SSL: did not collapse | 36 | 0 |
| SSL: every planned step was trained | 36 | 0 |
| SSL: loss finite and lower at the end | 36 | 0 |
| SSL: model file was saved with its fingerprint | 36 | 0 |
| SSL: one finished run per place | 1 | 0 |
| SSL: plain DINO used no spot file | 9 | 0 |
| SSL: repeat number sets the random seed | 36 | 0 |
| SSL: same GPU type | 36 | 0 |
| SSL: same ImageNet start everywhere | 36 | 0 |
| SSL: same pictures for all 4 crop types | 36 | 0 |
| SSL: settings equal plain DINO except the crop positions | 36 | 0 |
| SSL: trained with the measured spot file | 27 | 0 |
| Test: a no-SSL run exists to compare with | 396 | 0 |
| Test: best epoch picked on validation only | 396 | 0 |
| Test: loaded exactly the SSL model it should | 396 | 0 |
| Test: one finished run per place | 396 | 0 |
| Test: same GPU type | 396 | 0 |
| Test: same images as the no-SSL run | 396 | 0 |
| Test: same training settings as the no-SSL run | 396 | 0 |
