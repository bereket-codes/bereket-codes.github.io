"""Brighter, slightly larger tool chips now that the strip sits above selected work."""
import hashlib, pathlib

p = pathlib.Path('index.html')
t = p.read_text(encoding='utf-8')
pairs = [
    ('.chip{display:inline-flex;align-items:center;gap:.42rem;padding:.46rem .9rem;border-radius:999px;background:rgba(255,255,255,.02);border:1px solid rgba(255,255,255,.07);font-size:.72rem;font-weight:500;color:#bdb5aa;',
     '.chip{display:inline-flex;align-items:center;gap:.42rem;padding:.46rem .9rem;border-radius:999px;background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.1);font-size:.74rem;font-weight:500;color:#cec7bb;'),
    ('margin-bottom:clamp(1.15rem,2.1vw,1.6rem);', 'margin-bottom:clamp(1.3rem,2.4vw,1.8rem);'),
]
for a, b in pairs:
    assert t.count(a) == 1
    t = t.replace(a, b)

data = t.encode('utf-8')
print('bytes', len(data), 'blob', hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest())
p.write_bytes(data)
