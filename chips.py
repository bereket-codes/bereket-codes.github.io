"""Cap the skill chips so a part-filled row keeps the same chip width as a full row."""
import hashlib, pathlib

p = pathlib.Path('index.html')
t = p.read_text(encoding='utf-8')
old = '.skill-list > li{flex:1 1 228px;max-width:360px;min-width:0}'
new = '.skill-list > li{flex:1 1 228px;max-width:250px;min-width:0}'
assert t.count(old) == 1
t = t.replace(old, new)

data = t.encode('utf-8')
print('bytes', len(data), 'blob', hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest())
p.write_bytes(data)
