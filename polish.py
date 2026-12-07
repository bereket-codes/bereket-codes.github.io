"""Layout/colour polish: centre the skill chips, darken the photo caption, lift chip contrast."""
import hashlib, pathlib, sys

p = pathlib.Path('index.html')
t = p.read_text(encoding='utf-8')

subs = [
    ('.skill-list{list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(228px,1fr));gap:.6rem;margin:0;padding:0}',
     '.skill-list{list-style:none;display:flex;flex-wrap:wrap;justify-content:center;gap:.6rem;margin:0;padding:0}'),
    ('.skill-list > li{min-width:0}',
     '.skill-list > li{flex:1 1 228px;max-width:360px;min-width:0}'),
    ('--caption-bg:rgba(255,255,255,.05)', '--caption-bg:rgba(18,17,16,.82)'),
    ('color:#a9a196;white-space:nowrap;transition:border-color .35s var(--ease-soft),color .35s var(--ease-soft)}',
     'color:#bdb5aa;white-space:nowrap;transition:border-color .35s var(--ease-soft),color .35s var(--ease-soft)}'),
]

for old, new in subs:
    assert t.count(old) == 1, old[:60]
    t = t.replace(old, new)

data = t.encode('utf-8')
print('html bytes', len(data), 'blob', hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest())
p.write_bytes(data)
