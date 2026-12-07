"""Hero pass: tools strip above selected work, a livelier loop, faster assembly,
and the same name-left / drawing-right arrangement on mobile."""
import hashlib, pathlib, re

p = pathlib.Path('index.html')
t = p.read_text(encoding='utf-8')

i = t.index('        <p class="hero-work"')
j = t.index('        <div class="section-next" data-hero style="--hd:1700ms">')
region = t[i:j]

work = re.search(r'<p class="hero-work".*?</p>\n', region, re.S).group(0)
marquee = re.search(r'<div class="hero-marquee".*?\n        </div>\n\n', region, re.S).group(0)

work = work.replace('--hd:1500ms', '--hd:1650ms')
marquee = marquee.replace('--hd:1600ms', '--hd:1450ms')
assert '--hd:1450ms' in marquee and '--hd:1650ms' in work

t = t[:i] + marquee + '        ' + work + '\n        ' + t[j:]

t = t.replace('\n\n<div class="hero-marquee"', '\n\n        <div class="hero-marquee"')
t = t.replace('\n\n                <div class="section-next" data-hero', '\n\n        <div class="section-next" data-hero')

old = '.hero-work{display:flex;align-items:center;justify-content:center;gap:.35rem 1.15rem;flex-wrap:wrap;margin:0 0 clamp(1.7rem,3vw,2.3rem);font-size:.82rem}'
new = '.hero-work{display:flex;align-items:center;justify-content:center;gap:.35rem 1.15rem;flex-wrap:wrap;margin:0 0 clamp(.6rem,1.2vw,.9rem);font-size:.82rem}'
assert t.count(old) == 1
t = t.replace(old, new)

old = '.hero-marquee{position:relative;width:min(100%,900px);overflow:hidden;'
new = '.hero-marquee{position:relative;width:min(100%,900px);overflow:hidden;margin-bottom:clamp(1.15rem,2.1vw,1.6rem);'
assert t.count(old) == 1
t = t.replace(old, new)

assert t.count('3.4s') == 4
t = t.replace('3.4s', '2.6s')

old = '14%{opacity:.45;stroke-dashoffset:0}16%,100%{opacity:0;stroke-dashoffset:0}}'
new = '14%{opacity:.45;stroke-dashoffset:0}16%,100%{opacity:.16;stroke-dashoffset:0}}'
assert t.count(old) == 1
t = t.replace(old, new)

anchor = '@keyframes dotSettle{0%,21%{opacity:0;transform:scale(1.9)}26%,100%{opacity:1;transform:scale(1)}}\n'
assert t.count(anchor) == 1
loop = """/* once the structure is built it keeps a quiet pulse: dashes crawl, the core breathes, the glow drifts */
@media (prefers-reduced-motion:no-preference){
@keyframes bpMarch{from{stroke-dashoffset:0}to{stroke-dashoffset:-120}}
@keyframes dotBreath{0%,100%{opacity:1}50%{opacity:.55}}
@keyframes glowBreath{0%,100%{transform:translate(-50%,-50%) scale(1);opacity:.7}50%{transform:translate(-50%,-50%) scale(1.07);opacity:1}}
.js.hero-ready .schematic-bp{animation:bpFade 2.6s linear var(--bt,0ms) forwards,bpMarch 24s linear 2.6s infinite}
.js.hero-ready .schematic-dot{animation:dotSettle 2.6s linear var(--bt,0ms) forwards,dotBreath 5.4s ease-in-out 2.6s infinite}
.hero-glow{animation:glowBreath 11s ease-in-out infinite}
}
"""
t = t.replace(anchor, anchor + loop)

old_mobile = """.hero-name{font-size:clamp(2.85rem,13vw,4.2rem);letter-spacing:-.025em}
.name-line{display:flex;flex-direction:column;align-items:center;gap:.02em}
.hero-actions{flex-direction:column;align-items:stretch;width:100%;max-width:320px;margin-inline:auto}
.btn-hero{justify-content:center}
.hero-work{gap:.45rem .85rem;font-size:.78rem}
.hero-work-label{flex-basis:100%}
.schematic{width:min(70vw,300px)}
.schematic-bp{display:none}
.hero-marquee{max-width:100%}"""
new_mobile = """.hero-grid{display:grid;grid-template-columns:minmax(0,1fr) clamp(104px,29vw,140px);column-gap:1rem;align-items:center;row-gap:0}
.hero-copy{display:contents}
.hero-name{grid-column:1;grid-row:1;text-align:left;font-size:clamp(2.15rem,9.8vw,3rem);letter-spacing:-.03em;align-self:end}
.name-line{display:flex;flex-direction:column;align-items:flex-start;gap:.02em}
.hero-greet{text-align:left;font-size:.92rem;margin-bottom:.45rem}
.hero-rule{grid-column:1;grid-row:2;margin:.85rem 0 0}
.hero-visual{grid-column:2;grid-row:1/3;margin:0;align-self:center}
.schematic{width:100%}
.schematic-bp{display:none}
.hero-role{grid-column:1/-1;grid-row:3;text-align:left;margin:1.05rem 0 .45rem}
.hero-subtitle{grid-column:1/-1;grid-row:4;text-align:left;margin:0 0 1.3rem;max-width:none}
.hero-actions{grid-column:1/-1;grid-row:5;flex-direction:row;flex-wrap:nowrap;justify-content:flex-start;width:100%;max-width:none;margin:0 0 1.1rem;gap:.6rem}
.btn-hero{justify-content:center;padding:.8rem 1.05rem;font-size:.82rem}
.hero-work{gap:.45rem .85rem;font-size:.78rem}
.hero-work-label{flex-basis:100%}
.hero-marquee{max-width:100%}"""
assert t.count(old_mobile) == 1
t = t.replace(old_mobile, new_mobile)

data = t.encode('utf-8')
print('bytes', len(data), 'blob', hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest())
p.write_bytes(data)
