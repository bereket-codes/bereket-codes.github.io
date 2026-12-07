from pathlib import Path

p = Path("index.html")
h = p.read_text(encoding="utf-8")

OLD_LINKS = """<g class="schematic-links" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-opacity=".9">
                        <path class="schematic-link" pathLength="1" style="--lt:0ms" d="M86 99L399 102"/>
                        <path class="schematic-link" pathLength="1" style="--lt:80ms" d="M399 102L392 395"/>
                        <path class="schematic-link" pathLength="1" style="--lt:160ms" d="M392 395L90 399"/>
                        <path class="schematic-link" pathLength="1" style="--lt:240ms" d="M90 399L86 99"/>
                        <path class="schematic-link" pathLength="1" style="--lt:140ms" d="M272 89L96 265"/>
                        <path class="schematic-link" pathLength="1" style="--lt:220ms" d="M213 387L380 210"/>
                    </g>"""

NEW_LINKS = """<g class="schematic-links" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-opacity=".9">
                        <path class="schematic-link" pathLength="1" style="--lt:120ms" d="M96 96L384 384"/>
                        <path class="schematic-link" pathLength="1" style="--lt:240ms" d="M384 96L96 384"/>
                    </g>"""

OLD_KF = """@keyframes pieceDrift{0%{opacity:0;transform:translate(var(--sx,0px),var(--sy,0px)) rotate(var(--sr,0deg)) scale(var(--ss,1))}8%{opacity:.55}33%,84%{opacity:1;transform:translate(0,0) rotate(0deg) scale(1)}93%,100%{opacity:0;transform:translate(var(--sx,0px),var(--sy,0px)) rotate(var(--sr,0deg)) scale(var(--ss,1))}}
@keyframes linkCycle{0%,6%{opacity:0;stroke-dashoffset:1}20%{opacity:.45;stroke-dashoffset:.55}33%,84%{opacity:.4;stroke-dashoffset:0}93%,100%{opacity:0;stroke-dashoffset:0}}
@keyframes dotCycle{0%,26%{opacity:0;transform:scale(1.9)}33%{opacity:1;transform:scale(1)}56%{transform:scale(1.06)}64%{transform:scale(1)}84%{opacity:1;transform:scale(1)}93%,100%{opacity:0;transform:scale(1.9)}}"""

NEW_KF = """@keyframes pieceDrift{0%{opacity:0;transform:translate(var(--sx,0px),var(--sy,0px)) rotate(var(--sr,0deg)) scale(var(--ss,1))}3%{opacity:.5}28%,86%{opacity:1;transform:translate(0,0) rotate(0deg) scale(1)}94%,100%{opacity:0;transform:translate(0,0) rotate(0deg) scale(1)}}
@keyframes linkCycle{0%,5%{opacity:0;stroke-dashoffset:1}16%{opacity:.5;stroke-dashoffset:.5}28%,86%{opacity:.34;stroke-dashoffset:0}94%,100%{opacity:0;stroke-dashoffset:0}}
@keyframes dotCycle{0%,21%{opacity:0;transform:scale(1.8)}28%{opacity:1;transform:scale(1)}54%{transform:scale(1.06)}62%{transform:scale(1)}86%{opacity:1;transform:scale(1)}94%,100%{opacity:0;transform:scale(1.8)}}"""

for old, new in ((OLD_LINKS, NEW_LINKS), (OLD_KF, NEW_KF)):
    if old not in h:
        raise SystemExit("anchor missing")
    h = h.replace(old, new, 1)

assert 'd="M96 96L384 384"' in h and "M86 99" not in h
p.write_text(h, encoding="utf-8")
print("patched", len(h))
