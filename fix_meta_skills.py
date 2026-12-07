from pathlib import Path

p = Path("index.html")
h = p.read_text(encoding="utf-8")

OLD_FULL = ("Junior full stack developer in Addis Ababa. React, Next.js and TypeScript on the front end, "
            "Node, Express and Supabase on the server. Open to freelance and full-time roles.")
NEW_FULL = ("Junior full stack developer in Addis Ababa. I build mobile-first interfaces with HTML5, CSS3, "
            "JavaScript and React, backed by PHP, MySQL and SQL. Open to full-time and freelance roles.")
OLD_SHORT = ("Junior full stack developer in Addis Ababa. React, Next.js and TypeScript on the front end, "
             "Node, Express and Supabase on the server.")
NEW_SHORT = ("Junior full stack developer in Addis Ababa. I build mobile-first interfaces with HTML5, CSS3, "
             "JavaScript and React, backed by PHP, MySQL and SQL.")

OLD_LD = ('"knowsAbout":["React","Next.js","TypeScript","JavaScript","Tailwind CSS","Vite","HTML5","CSS3",'
          '"Bootstrap","Node.js","Express","Supabase","REST APIs","SQL","Git","Vercel"]')
NEW_LD = ('"knowsAbout":["React","TypeScript","JavaScript","Tailwind CSS","Vite","HTML5","CSS3","Bootstrap",'
          '"PHP","MySQL","SQL","Supabase","REST APIs","Git","Vercel"]')

OLD_CARD = ('<li class="card-surface skill-card" data-tilt="0" data-reveal><div class="skill-icon">'
            '<i class="fa-brands fa-node-js" aria-hidden="true"></i></div><p class="skill-name">Node + Express</p>'
            '<small>APIs and middleware</small></li>')
NEW_CARD = ('<li class="card-surface skill-card" data-tilt="0" data-reveal><div class="skill-icon">'
            '<i class="fa-brands fa-php" aria-hidden="true"></i></div><p class="skill-name">PHP + MySQL</p>'
            '<small>Server-side pages, PDO</small></li>')

for old, new, count in ((OLD_FULL, NEW_FULL, 1), (OLD_SHORT, NEW_SHORT, 2), (OLD_LD, NEW_LD, 1),
                        (OLD_CARD, NEW_CARD, 1)):
    if h.count(old) < count:
        raise SystemExit("anchor missing: " + old[:60])
    h = h.replace(old, new, count)

OLD_CHIP_A = '<span class="chip"><i class="fa-solid fa-server" aria-hidden="true"></i> Supabase</span>'
NEW_CHIP_A = (OLD_CHIP_A
              + '<span class="chip"><i class="fa-brands fa-php" aria-hidden="true"></i> PHP</span>'
              + '<span class="chip"><i class="fa-solid fa-database" aria-hidden="true"></i> MySQL</span>')
OLD_CHIP_B = '<span class="chip"><i class="fa-solid fa-server"></i> Supabase</span>'
NEW_CHIP_B = (OLD_CHIP_B
              + '<span class="chip"><i class="fa-brands fa-php"></i> PHP</span>'
              + '<span class="chip"><i class="fa-solid fa-database"></i> MySQL</span>')

for old, new in ((OLD_CHIP_A, NEW_CHIP_A), (OLD_CHIP_B, NEW_CHIP_B)):
    if old not in h:
        raise SystemExit("chip anchor missing")
    h = h.replace(old, new, 1)

assert "Node + Express" not in h and "Node.js" not in h and "Express" not in h
assert h.count(" PHP</span>") == 2 and h.count(" MySQL</span>") == 2
p.write_text(h, encoding="utf-8")
print("patched", len(h))
