from pathlib import Path

p = Path("index.html")
h = p.read_text(encoding="utf-8")

LINKS = """                    <g class="schematic-links" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-opacity=".9">
                        <path class="schematic-link" pathLength="1" style="--lt:120ms" d="M96 96L384 384"/>
                        <path class="schematic-link" pathLength="1" style="--lt:240ms" d="M384 96L96 384"/>
                    </g>
"""

OLD_CSS = """.schematic-links{display:none}
.schematic-dot{opacity:1}
.js .schematic-links{display:block}
.js .schematic .piece{opacity:0;transform:translate(var(--sx,0px),var(--sy,0px)) rotate(var(--sr,0deg)) scale(var(--ss,1))}
.js .schematic-link{stroke-dasharray:1;stroke-dashoffset:1;opacity:0}
.js .schematic-dot{opacity:0}
.js.hero-ready .schematic .piece{animation:pieceDrift 13s cubic-bezier(.33,.08,.24,1) var(--pt,0ms) infinite both}
.js.hero-ready .schematic-link{animation:linkCycle 13s ease-in-out var(--lt,0ms) infinite both}
.js.hero-ready .schematic-dot{animation:dotCycle 13s ease-in-out var(--dt,0ms) infinite both}"""

NEW_CSS = """.schematic-dot{opacity:1}
.js .schematic .piece{opacity:0;transform:translate(var(--sx,0px),var(--sy,0px)) rotate(var(--sr,0deg)) scale(var(--ss,1))}
.js .schematic-dot{opacity:0}
.js.hero-ready .schematic .piece{animation:pieceDrift 9s cubic-bezier(.33,.08,.24,1) var(--pt,0ms) infinite both}
.js.hero-ready .schematic-dot{animation:dotCycle 9s ease-in-out var(--dt,0ms) infinite both}"""

OLD_KF = """@keyframes pieceDrift{0%{opacity:0;transform:translate(var(--sx,0px),var(--sy,0px)) rotate(var(--sr,0deg)) scale(var(--ss,1))}3%{opacity:.5}28%,86%{opacity:1;transform:translate(0,0) rotate(0deg) scale(1)}94%,100%{opacity:0;transform:translate(0,0) rotate(0deg) scale(1)}}
@keyframes linkCycle{0%,5%{opacity:0;stroke-dashoffset:1}16%{opacity:.5;stroke-dashoffset:.5}28%,86%{opacity:.34;stroke-dashoffset:0}94%,100%{opacity:0;stroke-dashoffset:0}}
@keyframes dotCycle{0%,21%{opacity:0;transform:scale(1.8)}28%{opacity:1;transform:scale(1)}54%{transform:scale(1.06)}62%{transform:scale(1)}86%{opacity:1;transform:scale(1)}94%,100%{opacity:0;transform:scale(1.8)}}"""

NEW_KF = """@keyframes pieceDrift{0%{opacity:0;transform:translate(var(--sx,0px),var(--sy,0px)) rotate(var(--sr,0deg)) scale(var(--ss,1))}3%{opacity:.5}28%,84%{opacity:1;transform:translate(0,0) rotate(0deg) scale(1)}90%,100%{opacity:0;transform:translate(0,0) rotate(0deg) scale(1)}}
@keyframes dotCycle{0%,21%{opacity:0;transform:scale(1.8)}28%{opacity:1;transform:scale(1)}54%{transform:scale(1.06)}62%{transform:scale(1)}84%{opacity:1;transform:scale(1)}90%,100%{opacity:0;transform:scale(1.8)}}"""

RM = ".schematic-links,.schematic-link,.schematic-noise{display:none!important}\n"

for old, new in ((LINKS, ""), (OLD_CSS, NEW_CSS), (OLD_KF, NEW_KF), (RM, "")):
    if old not in h:
        raise SystemExit("anchor missing")
    h = h.replace(old, new, 1)

assert "schematic-link" not in h and "linkCycle" not in h
assert "pieceDrift 9s" in h
p.write_text(h, encoding="utf-8")
print("patched", len(h))
