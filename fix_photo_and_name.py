"""Shrink the About portrait to its real display size and warm up the hero name."""
import hashlib, pathlib
from PIL import Image

img_path = pathlib.Path('me.jpg')
im = Image.open(img_path)
assert im.size == (1706, 2560), im.size
im = im.convert('RGB')
out = im.resize((800, 1200), Image.LANCZOS)
out.save(img_path, 'JPEG', quality=78, optimize=True, progressive=True)
after = Image.open(img_path)
assert after.size == (800, 1200)
assert img_path.stat().st_size < 130000
print('me.jpg', after.size, round(img_path.stat().st_size / 1024), 'KB')

p = pathlib.Path('index.html')
t = p.read_text(encoding='utf-8')

old_img = '<img src="me.jpg" alt="Bereket Tadesse, full stack developer" width="800" height="1000" decoding="async" data-fallback>'
new_img = '<img src="me.jpg" alt="Bereket Tadesse, full stack developer" width="800" height="1200" decoding="async" data-fallback>'
assert t.count(old_img) == 1
t = t.replace(old_img, new_img)

old_grad = 'linear-gradient(180deg,#fdfbf5 0%,#f8f3e8 42%,#efe6d6 100%)'
new_grad = 'linear-gradient(180deg,#f3efe7 0%,#ecdfc4 52%,#e0bd8b 100%)'
assert t.count(old_grad) == 1
t = t.replace(old_grad, new_grad)

old_rm = '.name-word{background-image:none!important;color:#f7f2e7!important;-webkit-text-fill-color:#f7f2e7!important}'
new_rm = '.name-word{background-image:none!important;color:#ecdcc0!important;-webkit-text-fill-color:#ecdcc0!important}'
assert t.count(old_rm) == 1
t = t.replace(old_rm, new_rm)

data = t.encode('utf-8')
print('html bytes', len(data), 'blob', hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest())
p.write_bytes(data)
