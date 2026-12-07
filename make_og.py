"""Render the 1200x630 social preview card (og.jpg)."""
import io
import os
import re
import urllib.request

from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
BG = (250, 250, 247)
INK = (20, 18, 15)
GRAY = (92, 88, 82)
GOLD = (184, 146, 90)
RULE = (228, 224, 216)

CSS_URL = "https://fonts.googleapis.com/css?family=Inter:400,700,800"
UA = "Mozilla/4.0"


def fetch(url, ua=None):
    req = urllib.request.Request(url, headers={"User-Agent": ua} if ua else {})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def fonts():
    cache = "/tmp/og-fonts"
    os.makedirs(cache, exist_ok=True)
    out = {}
    want = {"400": "regular", "700": "bold", "800": "extra"}
    css = fetch(CSS_URL, UA).decode()
    blocks = re.findall(r"font-weight:\s*(\d+);.*?src:\s*url\((https://[^)]+)\)", css, re.S)
    for weight, url in blocks:
        if weight not in want or weight in out:
            continue
        path = os.path.join(cache, want[weight] + ".ttf")
        if not os.path.exists(path):
            with open(path, "wb") as f:
                f.write(fetch(url))
        out[weight] = path
    return out


FILES = fonts()
F = lambda w, size: ImageFont.truetype(FILES[w], size)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

d.rectangle([88, 84, 88 + 88, 84 + 7], fill=GOLD)
d.text((84, 112), "Bereket Tadesse", font=F("800", 92), fill=INK)

y = 244
role = "Junior Full Stack Developer"
d.text((88, y), role, font=F("400", 40), fill=GRAY)
w_role = d.textlength(role, font=F("400", 40))
d.text((88 + w_role + 6, y), "\u00b7", font=F("400", 40), fill=GOLD)
d.text((88 + w_role + 44, y), "React & PHP", font=F("700", 40), fill=GOLD)

d.line([88, 330, 1112, 330], fill=RULE, width=2)

y = 362
x = 88
proj_font = F("700", 34)
dot_font = F("700", 34)
for i, name in enumerate(["Archi", "Tactical Godfather", "FlowGuard", "HabeshaCart"]):
    if i:
        d.text((x, y), "\u00b7", font=dot_font, fill=GOLD)
        x += d.textlength("\u00b7", font=dot_font) + 20
    d.text((x, y), name, font=proj_font, fill=INK)
    x += d.textlength(name, font=proj_font) + 20

d.text((88, 424), "React \u00b7 PHP \u00b7 MySQL \u00b7 JavaScript \u00b7 SQL \u00b7 Tailwind \u00b7 Git",
       font=F("400", 27), fill=GRAY)

d.text((88, 546), "Addis Ababa, Ethiopia", font=F("400", 27), fill=GRAY)
site = "bereket-codes.github.io"
site_font = F("700", 27)
sw = d.textlength(site, font=site_font)
d.text((1112 - sw, 546), site, font=site_font, fill=GOLD)

buf = io.BytesIO()
img.save(buf, "JPEG", quality=92, optimize=True, progressive=True)
open("og.jpg", "wb").write(buf.getvalue())
print("wrote og.jpg", len(buf.getvalue()), "bytes")
