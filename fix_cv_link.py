"""Repair the LinkedIn annotation rectangle so the CV link box hugs its text."""
import hashlib, pathlib, sys

p = pathlib.Path('cv.pdf')
b = p.read_bytes()
old = b'434.3325 378.1181'
new = b'434.3325 738.1181'
assert b.count(old) == 1, 'annotation not found'
b = b.replace(old, new)
p.write_bytes(b)
sha = hashlib.sha1(b).hexdigest()
print('sha1', sha)
if sha != 'b7294b55ef9fab25a0968eaf5edde985153ba20c':
    sys.exit('unexpected result')
