"""Loosen the hero name tracking and give the last glyph room inside its mask."""
import hashlib, pathlib, sys

p = pathlib.Path('index.html')
t = p.read_text(encoding='utf-8')

subs = [
    ('.hero-name{font-size:clamp(2.9rem,8.4vw,6.2rem);font-weight:800;letter-spacing:-.05em',
     '.hero-name{font-size:clamp(2.9rem,8.4vw,6.2rem);font-weight:800;letter-spacing:-.035em'),
    ('.hero-name{letter-spacing:-.045em}', '.hero-name{letter-spacing:-.03em}'),
    ('.hero-name{font-size:clamp(2.85rem,13vw,4.2rem);letter-spacing:-.04em}',
     '.hero-name{font-size:clamp(2.85rem,13vw,4.2rem);letter-spacing:-.025em}'),
    ('.name-mask{display:inline-block;overflow:hidden;vertical-align:bottom;padding:.02em .06em .16em;margin:-.02em -.06em -.16em}',
     '.name-mask{display:inline-block;overflow:hidden;vertical-align:bottom;padding:.02em .1em .16em;margin:-.02em -.06em -.16em}'),
]
for old, new in subs:
    assert t.count(old) == 1, old
    t = t.replace(old, new)

data = t.encode('utf-8')
print('bytes', len(data), 'blob', hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest())
p.write_bytes(data)
