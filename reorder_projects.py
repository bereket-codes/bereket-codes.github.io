"""Lead the projects grid with Archi and lighten the hero name to match the page headings."""
import hashlib, pathlib, re, sys

p = pathlib.Path('index.html')
t = p.read_text(encoding='utf-8')

# 1. hero name: gold-to-tan gradient -> light warm cream like the section headings
old_grad = 'linear-gradient(180deg,#fdf4e3 0%,#f4e2c2 38%,#e5c9a0 70%,#d0b184 100%)'
new_grad = 'linear-gradient(180deg,#fdfbf5 0%,#f8f3e8 42%,#efe6d6 100%)'
assert t.count(old_grad) == 1
t = t.replace(old_grad, new_grad)

old_rm = '.name-word{background-image:none!important;color:var(--accent-ink)!important;-webkit-text-fill-color:var(--accent-ink)!important}'
new_rm = '.name-word{background-image:none!important;color:#f7f2e7!important;-webkit-text-fill-color:#f7f2e7!important}'
assert t.count(old_rm) == 1
t = t.replace(old_rm, new_rm)

# 2. projects: Archi leads the grid
a = t.find('id="projects"')
b = t.find('id="contact"')
assert a > 0 and b > a
proj = t[a:b]

marker = '            <div class="col-12 col-lg-4" data-reveal>'
card = re.compile(re.escape(marker) + r'(.*?\n                </article>\n            </div>\n)', re.S)
matches = list(card.finditer(proj))
assert len(matches) == 3, len(matches)

blocks = [m.group(0) for m in matches]
order = sorted(blocks, key=lambda blk: 0 if 'project-name">Archi' in blk else 1)
assert 'project-name">Archi' in order[0]
assert order[0] != blocks[0], 'Archi already first'

start, end = matches[0].start(), matches[-1].end()
proj = proj[:start] + ''.join(order) + proj[end:]
t = t[:a] + proj + t[b:]

# dates must stay newest-first once Archi leads
dates = re.findall(r'project-name">([^<]+)</h3>\s*<span class="project-date">([^<]+)</span>', t[a:t.find('id="contact"')])
print('order:', dates)

data = t.encode('utf-8')
print('bytes', len(data), 'blob', hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest())
p.write_bytes(data)
