from pathlib import Path

p = Path("index.html")
h = p.read_text(encoding="utf-8")

OLD = "<li data-reveal><strong>Built</strong><span>Tactical Godfather and FlowGuard</span></li>"
NEW = "<li data-reveal><strong>Built</strong><span>Archi, Tactical Godfather, FlowGuard and HabeshaCart</span></li>"

if OLD not in h:
    raise SystemExit("anchor missing")
h = h.replace(OLD, NEW, 1)
p.write_text(h, encoding="utf-8")
print("patched", len(h))
