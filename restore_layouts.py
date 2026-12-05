"""Restore the skills ledger and the three-up projects grid on the live page."""
import hashlib, pathlib, re, sys

LEDGER_CSS = """.skills-ledger{border-bottom:1px solid var(--border)}
.skill-band{display:grid;grid-template-columns:minmax(0,170px) minmax(0,1fr);gap:1rem 2rem;align-items:center;padding:1.55rem 0;border-top:1px solid var(--border)}
.skill-band-head{display:flex;flex-direction:column;gap:.2rem}
.skill-band-index{font-size:.6rem;letter-spacing:.16em;font-weight:700;color:var(--accent-ink);font-variant-numeric:tabular-nums}
.skill-band-title{font-size:1.02rem;font-weight:800;letter-spacing:-.015em;margin:0}
.skill-band-count{font-size:.62rem;letter-spacing:.2em;text-transform:uppercase;font-weight:600;color:var(--muted)}
.skill-list{list-style:none;display:flex;flex-wrap:wrap;justify-content:center;gap:.6rem;margin:0;padding:0}
.skill-list > li{flex:0 1 228px;min-width:0}
.skill-card{width:100%;display:grid;grid-template-columns:auto minmax(0,1fr);grid-template-areas:"icon name" "icon desc";align-items:center;column-gap:.8rem;border-radius:.9rem;padding:.7rem 1rem .7rem .7rem;text-align:left}
.skill-icon{grid-area:icon;width:40px;height:40px;border-radius:11px;display:flex;align-items:center;justify-content:center;margin:0;font-size:1.02rem;color:var(--accent-ink);background:var(--bg);transition:background .4s var(--ease-soft),color .4s var(--ease-soft),transform .6s var(--ease-spring),box-shadow .5s var(--ease-out-expo)}
.skill-name{grid-area:name;font-weight:700;margin:0;font-size:.87rem;line-height:1.3;position:relative;z-index:1}
.skill-card small{grid-area:desc;color:var(--muted);font-size:.72rem;line-height:1.35;position:relative;z-index:1}"""

SMALL_CSS = """.skill-band{grid-template-columns:1fr;gap:.85rem;padding:1.35rem 0}
.skill-band-head{flex-direction:row;align-items:baseline;flex-wrap:wrap;gap:.15rem .65rem}
.skill-band-count{margin-left:auto}
.skill-list{gap:.5rem}
.skill-list > li{flex:1 1 150px}"""

DEAD = ('.skills-group-label{', '.skill-card{height:100%', '.skill-icon{width:50px',
        '.skill-name{font-weight', '.skill-card small{color:var(--muted);font-size:.75rem')

p = pathlib.Path('index.html')
t = p.read_text(encoding='utf-8')
lines = t.split('\n')
out, placed = [], False
for line in lines:
    if line.startswith(DEAD):
        if not placed:
            out.extend(LEDGER_CSS.split('\n'))
            placed = True
        continue
    if line.startswith('.project-image{position:relative;height:265px'):
        line = line.replace('height:265px', 'height:222px')
    out.append(line)
    if line.strip() == '.project-image{height:200px}':
        out.extend(SMALL_CSS.split('\n'))
assert placed, 'base rules not found'
t = '\n'.join(out)

# --- skills markup: groups of cards -> numbered ledger bands
i = t.find('<p class="skills-group-label')
j = t.find('<div class="section-next"', i)
assert i > 0 and j > i
old = t[i:j]
groups = re.findall(
    r'<p class="skills-group-label[^>]*>([^<]+)</p>(.*?)</div>\s*(?=<p class="skills-group-label|<div class="section-next"|$)',
    old, re.S)
assert len(groups) == 3, len(groups)

chips = r'<li class="card-surface skill-card" data-tilt="0" data-reveal><div class="skill-icon">%s</div><p class="skill-name">%s</p><small>%s</small></li>'
bands = []
for n, (label, block) in enumerate(groups, 1):
    cards = re.findall(r'<i class="([^"]+)" aria-hidden="true"></i></div><h3 class="skill-name">([^<]+)</h3><small>([^<]+)</small>', block)
    assert cards, label
    items = '\n'.join('                    ' + (chips % ('<i class="%s" aria-hidden="true"></i>' % c[0], c[1], c[2])) for c in cards)
    bands.append(
        '            <div class="skill-band">\n'
        '                <div class="skill-band-head" data-reveal>\n'
        '                    <span class="skill-band-index">%02d</span>\n'
        '                    <h3 class="skill-band-title">%s</h3>\n'
        '                    <span class="skill-band-count">%d skills</span>\n'
        '                </div>\n'
        '                <ul class="skill-list" data-stagger>\n%s\n'
        '                </ul>\n'
        '            </div>\n' % (n, label.strip(), len(cards), items))

t = t[:i] + '<div class="skills-ledger">\n' + '\n'.join(bands) + '        </div>\n\n        ' + t[j:]

# --- projects: three across on desktop, as designed
a = t.find('id="projects"')
b = t.find('id="contact"')
proj = t[a:b]
proj = proj.replace('<div class="row g-4 justify-content-center" data-stagger>',
                    '<div class="row g-4 justify-content-center align-items-stretch" data-stagger>')
proj = proj.replace('<div class="col-md-6" data-reveal>', '<div class="col-12 col-lg-4" data-reveal>')
t = t[:a] + proj + t[b:]

for needle in ('skills-group-label', 'col-md-6'):
    assert needle not in t, needle
assert t.count('class="skills-ledger"') == 1 and t.count('class="skill-band-title"') == 3

data = t.encode('utf-8')
print('bytes', len(data), 'blob', hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest())
p.write_bytes(data)
