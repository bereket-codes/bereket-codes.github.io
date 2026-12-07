import re
from pathlib import Path

p = Path("index.html")
h = p.read_text(encoding="utf-8")

CSS = """/* the loop: fragments scattered all over the frame drift in, lock into one structure, hold, then drift back out */
.schematic .piece{transform-box:view-box;transform-origin:var(--ox,240px) var(--oy,240px);opacity:1}
.schematic-pieces{filter:drop-shadow(0 0 9px rgba(200,169,126,.34))}
.schematic-links{display:none}
.schematic-dot{opacity:1}
.js .schematic-links{display:block}
.js .schematic .piece{opacity:0;transform:translate(var(--sx,0px),var(--sy,0px)) rotate(var(--sr,0deg)) scale(var(--ss,1))}
.js .schematic-link{stroke-dasharray:1;stroke-dashoffset:1;opacity:0}
.js .schematic-dot{opacity:0}
.js.hero-ready .schematic .piece{animation:pieceDrift 13s cubic-bezier(.33,.08,.24,1) var(--pt,0ms) infinite both}
.js.hero-ready .schematic-link{animation:linkCycle 13s ease-in-out var(--lt,0ms) infinite both}
.js.hero-ready .schematic-dot{animation:dotCycle 13s ease-in-out var(--dt,0ms) infinite both}
.schematic-dot{transform-box:view-box;transform-origin:240px 240px;filter:drop-shadow(0 0 6px rgba(200,169,126,.65))}
@keyframes pieceDrift{0%{opacity:0;transform:translate(var(--sx,0px),var(--sy,0px)) rotate(var(--sr,0deg)) scale(var(--ss,1))}8%{opacity:.55}33%,84%{opacity:1;transform:translate(0,0) rotate(0deg) scale(1)}93%,100%{opacity:0;transform:translate(var(--sx,0px),var(--sy,0px)) rotate(var(--sr,0deg)) scale(var(--ss,1))}}
@keyframes linkCycle{0%,6%{opacity:0;stroke-dashoffset:1}20%{opacity:.45;stroke-dashoffset:.55}33%,84%{opacity:.4;stroke-dashoffset:0}93%,100%{opacity:0;stroke-dashoffset:0}}
@keyframes dotCycle{0%,26%{opacity:0;transform:scale(1.9)}33%{opacity:1;transform:scale(1)}56%{transform:scale(1.06)}64%{transform:scale(1)}84%{opacity:1;transform:scale(1)}93%,100%{opacity:0;transform:scale(1.9)}}
@media (prefers-reduced-motion:no-preference){
@keyframes glowBreath{0%,100%{transform:translate(-50%,-50%) scale(1);opacity:.7}50%{transform:translate(-50%,-50%) scale(1.07);opacity:1}}
.hero-glow{animation:glowBreath 11s ease-in-out infinite}
}

"""

i = h.index("/* the assembly")
j = h.index("/* the name is the centrepiece")
h = h[:i] + CSS + h[j:]

h = re.sub(r'\n\s*<g class="schematic-bp".*?</g>', "", h, count=1, flags=re.S)

h = h.replace(
    '<g class="schematic-links" fill="none" stroke="currentColor" stroke-width="1">',
    '<g class="schematic-links" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-opacity=".9">',
)

ROWS = [
    (152, 152, -108, -86, -17, 0, "M96 208V96H208"),
    (328, 152, 112, -98, 19, 90, "M272 96H384V208"),
    (328, 328, 104, 110, -15, 150, "M384 272V384H272"),
    (152, 328, -100, 116, 16, 60, "M208 384H96V272"),
    (240, 153, 74, -122, 26, 210, "M240 204V114M234 102H246V114H234Z"),
    (240, 327, -82, 118, -22, 120, "M240 276V366M234 366H246V378H234Z"),
    (153, 240, -118, 64, 20, 180, "M204 240H114M102 234V246H114V234Z"),
    (327, 240, 120, -70, -24, 240, "M276 240H366M366 234H378V246H366Z"),
]

group = '<g class="schematic-pieces" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="square">\n'
for ox, oy, sx, sy, sr, pt, d in ROWS:
    group += " " * 24 + (
        '<path class="piece" style="--ox:%dpx;--oy:%dpx;--sx:%dpx;--sy:%dpx;--sr:%ddeg;--pt:%dms" d="%s"/>\n'
        % (ox, oy, sx, sy, sr, pt, d)
    )
group += " " * 24 + '<rect class="piece" style="--ox:240px;--oy:240px;--sx:38px;--sy:-56px;--sr:78deg;--ss:.55;--pt:270ms" x="210" y="210" width="60" height="60"/>\n'
group += " " * 20 + "</g>"

k = h.index('<g class="schematic-pieces"')
e = h.index("</g>", k) + 4
h = h[:k] + group + h[e:]

h = h.replace('style="--bo:1;--bt:200ms"', 'style="--dt:60ms"')
h = h.replace(".schematic-bp{opacity:var(--bo,.3)!important;animation:none!important}\n", "")
h = h.replace(".schematic{width:100%}\n.schematic-bp{display:none}\n", ".schematic{width:100%}\n")

OLD1 = """I'm a <strong>junior full stack developer</strong> in Addis Ababa, and a Computer Science graduate
                            from <strong>Unity University</strong>. I like owning a feature end to end — the layout on screen,
                            the states nobody notices until they break, and the database underneath it."""
NEW1 = """I'm a <strong>junior full stack developer</strong> in Addis Ababa, and a Computer Science graduate
                            from <strong>Unity University</strong>. I like coding because it helps me fix real problems — mine,
                            or someone else's — in a way that makes their life a little easier."""
OLD2 = """I like the part where something isn't working and I have to find out why. Most of what I know came
                            from that — building a project, breaking it, and staying with it until it made sense."""
NEW2 = """My favourite part is a real problem I have to get deep into: understanding it, working out what
                            needs to happen, and staying with it until it works. That's where most of what I know came from —
                            building something, breaking it, and fixing it until it made sense."""

for old, new in ((OLD1, NEW1), (OLD2, NEW2)):
    if old not in h:
        raise SystemExit("about copy anchor missing")
    h = h.replace(old, new, 1)

assert "schematic-bp" not in h
assert "pieceDrift" in h and "linkCycle" in h and "dotCycle" in h
p.write_text(h, encoding="utf-8")
print("patched", len(h))
