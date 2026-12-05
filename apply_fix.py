"""One-off repair for index.html: restore the reveal observer, drop retired code."""
import hashlib, pathlib, re, sys

p = pathlib.Path('index.html')
t = p.read_text(encoding='utf-8')

REVEALS = """    /* reveals */
    var io = ('IntersectionObserver' in window) ? new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
            if (!e.isIntersecting) return;
            e.target.classList.add('is-in');
            io.unobserve(e.target);
        });
    }, { threshold: .12, rootMargin: '0px 0px -6% 0px' }) : null;

    $$('[data-stagger]').forEach(function (g) {
        Array.prototype.forEach.call(g.children, function (c, i) {
            if (c.hasAttribute('data-reveal')) c.style.setProperty('--d', Math.min(i * 70, 420) + 'ms');
        });
    });
    function observeReveals(scope) {
        $$('[data-reveal]', scope || document).forEach(function (el) {
            if (el.classList.contains('is-in')) return;
            if (!io || isReduced()) el.classList.add('is-in');
            else io.observe(el);
        });
    }
    observeReveals();

"""

# 1. the reveal observer the retired hero code took with it
anchor = '    /* tilt + spotlight */'
assert t.count(anchor) == 1
t = t.replace(anchor, REVEALS + anchor)

# 2. the dot-field call left behind
t = t.replace('        requestAnimationFrame(function () { if (dotField) dotField.build(); });\n', '')

# 3. dead rules for the retired skills ledger, the old word-mask heading and unused tokens
out = []
for line in t.split('\n'):
    if line.startswith(('.skill-band', '.skill-list')):
        continue
    if line.startswith('.grad{'):
        continue
    line = line.replace('.wi,.grad,', '')
    line = re.sub(r'--hero-grad:[^;]*;', '', line)
    line = re.sub(r'--field-dot:[^;]*;', '', line)
    out.append(line)
t = '\n'.join(out)

for needle in ('skill-band', 'skill-list', 'dotField', '.wi,', '--hero-grad', '--field-dot'):
    assert needle not in t, needle

data = t.encode('utf-8')
blob = hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest()
print('bytes', len(data), 'blob', blob)
if blob != 'a35fcc1587b1736d7c451c9ebf9f402452b33d45':
    sys.exit('result does not match the verified build')
p.write_bytes(data)
