import io, os, sys
f = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'story_C_when_why.md')
s = io.open(f, encoding='utf-8').read()
def rep(a, b, count=1):
    global s
    n = s.count(a)
    if n < 1 or (count and n != count):
        print('PROBLEM: %d matches for: %s' % (n, a[:70])); sys.exit(1)
    s = s.replace(a, b)
# speculation ids: avoid the look of internal shorthand
rep('neither is tested [S1, S2]', 'neither is tested [G1, G2]')
rep('**[S1] SPECULATION with indirect support', '**[G1] SPECULATION with indirect support')
rep('**[S2] SPECULATION: geometry', '**[G2] SPECULATION: geometry')
rep('speculations S1 and S2', 'speculations G1 and G2')
rep('| S1, S2 | Speculations about the target condition', '| G1, G2 | Speculations about the target condition')
# brightness vs DINOSAR wording
rep('(0/3 each, DINOSAR map ahead by about half a point)', '(0/3 each, DINOSAR map ahead by 0.5 to 0.7 points)')
rep('SSL on SARDet-100K: 19.3 vs 19.9, 28.6 vs 29.3, 39.1 vs 39.6 (0/3 each); SSL on FAIR-CSAR: 19.8 vs 19.4 (2/3), 28.9 vs 29.0 (1/3), 39.5 vs 39.6 (2/3) | 1 / 3 / 10 % labels | FP (re-run) |',
    'SSL on SARDet-100K: 19.3 vs 19.9, 28.6 vs 29.3, 39.1 vs 39.6 (0/3 each; DINOSAR map ahead by 0.5 to 0.7 points); SSL on FAIR-CSAR: 19.8 vs 19.4 (2/3), 28.9 vs 29.0 (1/3), 39.5 vs 39.6 (2/3) | 1 / 3 / 10 % labels | FP (re-run) |')
rep('within half a point (19.8 vs 19.3, 28.9 vs 28.6, 39.5 vs 39.1) [M6]', 'within 0.5 points (19.8 vs 19.3, 28.9 vs 28.6, 39.5 vs 39.1) [M6]')
rep('brightness rule: 19.8 vs 19.3, 28.9 vs 28.6, 39.5 vs 39.1 | frozen probe, ATRNet-STAR test, 1 / 3 / 10 % labels | FP (re-run) |',
    'brightness rule: 19.8 vs 19.3, 28.9 vs 28.6, 39.5 vs 39.1 (within 0.5 points) | frozen probe, ATRNet-STAR test, 1 / 3 / 10 % labels | FP (re-run) |')
# repeat noise wording
rep('pooled SD of one paired difference 0.5 to 0.6 points |', 'pooled SD of one paired difference 0.5 to 0.6 points, so the smallest difference is about four times the noise |')
# peak-in-box claim
rep('- Rounding edges: SARMAE', '- Rounding edges: SARMAE')
rep('(79.7 % vs 90.8 %, 0/3) (LK, re-run). The response share inside boxes [M1, M2] is the measure that is consistent, so I use only that one.',
    '(79.7 % vs 90.8 %, 0/3) [M3]. The response share inside boxes [M1, M2] is the measure that is consistent, so I use only that one.')
rep('| M4 | Rank correlation (Spearman)',
    '| M3 | Share of ATRNet-STAR test chips where the frozen model\'s strongest response lies inside the vehicle box, brightness rule vs random crops (a measure that is NOT consistent across the sets of SSL images) | SSL on SARDet-100K 69.6 % vs 53.1 % (3/3); SSL on FAIR-CSAR 72.2 % vs 70.8 % (2/3); SSL on ATRNet-STAR 79.7 % vs 90.8 % (0/3) | 1,000 test chips, frozen models | LK (re-run) |\n| M4 | Rank correlation (Spearman)')
# literature deadline claim
rep('| C1 | Unit costs and where the models are',
    '| L6 | IGARSS 2027 submission deadline as listed by third-party sites | around 10 or 11 January 2027 | not checked on the official site | `4_literature.md` section 5 (not opened by me) |\n| C1 | Unit costs and where the models are')
io.open(f, 'w', encoding='utf-8', newline='\n').write(s)
print('patched')
