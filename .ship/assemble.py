import hashlib, pathlib, sys

root = pathlib.Path(__file__).resolve().parent.parent
t = (root / 'index.html').read_text(encoding='utf-8')

def part(name):
    return (root / '.ship' / name).read_text(encoding='utf-8')

def swap(text, start, end, body):
    i = text.index(start)
    j = text.index(end, i)
    return text[:i] + body + text[j:]

t = swap(t, '/* hero */', '/* ============ ABOUT ============ */', part('hero.css'))
t = swap(t, '/* hero entrance */', '@media (max-width:991.98px){', part('entrance.css'))
t = swap(t, '@media (max-width:991.98px){', '@media (prefers-reduced-motion:reduce){', part('media.css'))
t = swap(t, '@media (prefers-reduced-motion:reduce){', '\n\n/* print:', part('rm.css'))
t = swap(t, '/* print: all five tabs', '</style>', part('print.css'))
t = swap(t, '<!-- HOME -->', '<!-- ABOUT -->', part('hero.markup'))

i = t.index("<script>\ndocument.documentElement.classList.add('js');")
j = t.index('</script>', i) + len('</script>')
t = t[:i] + part('boot.script') + t[j:]

i = t.index('    /* hero dot field */')
j = t.index('    /* tilt + spotlight */')
t = t[:i] + t[j:]

data = t.encode('utf-8')
sha = hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest()
print('bytes', len(data), 'blob', sha)
if sha != '109ba1f546549272703ed18206c8e16e1b4165af':
    sys.exit('assembled file does not match the verified build')
(root / 'index.html').write_bytes(data)
print('index.html assembled')
