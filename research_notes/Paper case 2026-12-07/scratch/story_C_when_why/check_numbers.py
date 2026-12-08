"""Every number in the story body must also appear in the claims table. Prints the ones that do not."""
import io, os, re
f = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'story_C_when_why.md')
s = io.open(f, encoding='utf-8').read()
body, rest = s.split('## CLAIMS TABLE', 1)
table = rest.split('## Checks I ran', 1)[0]
tail = rest.split('## Checks I ran', 1)[1]
num = re.compile(r'(?<![A-Za-z_\[])[+-]?\d[\d,]*(?:\.\d+)?')
def toks(t):
    out = []
    for line in t.splitlines():
        line2 = re.sub(r'\[[A-Z]\d+[^\]]*\]', ' ', line)        # claim ids
        line2 = re.sub(r'`[^`]*`', ' ', line2)                    # code / paths
        line2 = re.sub(r'\b[A-Z]\d+[ab]?\b', ' ', line2)          # P1, E3, W4 ...
        for m in num.finditer(line2):
            v = m.group(0).rstrip(',').lstrip('+')
            out.append((v, line.strip()[:110]))
    return out
tt = set(v for v, _ in toks(table)) | set(v.lstrip('-') for v, _ in toks(table))
skip = set()
missing = {}
for part, name in [(body, 'body'), (tail, 'tail')]:
    for v, line in toks(part):
        if v in tt or v.lstrip('-') in tt: continue
        missing.setdefault(v, []).append((name, line))
for v in sorted(missing, key=lambda x: (len(x), x)):
    print(v, '|', len(missing[v]), '|', missing[v][0][1])
