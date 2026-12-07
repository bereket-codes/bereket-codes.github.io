from pathlib import Path

p = Path("index.html")
h = p.read_text(encoding="utf-8")

OLD = """@media (max-width:575.98px){
.hero-marquee{display:none}
.schematic{width:min(68vw,260px)}"""

NEW = """@media (max-width:575.98px){
.hero-marquee{width:100%;margin-bottom:1.1rem}
.schematic{width:min(68vw,260px)}"""

if OLD not in h:
    raise SystemExit("anchor missing")
h = h.replace(OLD, NEW, 1)
assert ".hero-marquee{display:none}" not in h
p.write_text(h, encoding="utf-8")
print("patched", len(h))
