# Clean runs: are they comparable? (2026-12-04T10:41:22)

SSL runs finished: 24 of 36

- ATRNet-STAR: 72 of 108 fine-tunes scored
- SARDet-100K: 72 of 108 fine-tunes scored
- FAIR-CSAR: 72 of 108 fine-tunes scored
- SARDet-100K detection: 0 of 108 fine-tunes scored

| check | passed | failed |
|---|---|---|
| SSL: datasets train within 2 % of the same steps | 1 | 0 |
| SSL: datasets use the same settings except dataset and epochs | 1 | 0 |
| SSL: did not collapse | 24 | 0 |
| SSL: every planned step was trained | 24 | 0 |
| SSL: loss finite and lower at the end | 24 | 0 |
| SSL: model file was saved with its fingerprint | 24 | 0 |
| SSL: one finished run per place | 1 | 0 |
| SSL: plain DINO used no spot file | 6 | 0 |
| SSL: repeat number sets the random seed | 24 | 0 |
| SSL: same GPU type | 24 | 0 |
| SSL: same ImageNet start everywhere | 24 | 0 |
| SSL: same pictures for all 4 crop types | 24 | 0 |
| SSL: settings equal plain DINO except the crop positions | 24 | 0 |
| SSL: trained with the measured spot file | 18 | 0 |
| Test: a no-SSL run exists to compare with | 216 | 0 |
| Test: best epoch picked on validation only | 216 | 0 |
| Test: loaded exactly the SSL model it should | 216 | 0 |
| Test: one finished run per place | 216 | 0 |
| Test: same GPU type | 216 | 0 |
| Test: same images as the no-SSL run | 216 | 0 |
| Test: same training settings as the no-SSL run | 216 | 0 |
