"""Rewrite the generic About line and add an in-progress strip under the projects."""
import hashlib, pathlib

p = pathlib.Path('index.html')
t = p.read_text(encoding='utf-8')

old_about = """                        <p class="about-copy about-copy--lead">
                            I'm a <strong>junior full stack developer</strong> in Addis Ababa, and a Computer Science graduate
                            from <strong>Unity University</strong>. React, Next.js and TypeScript on the front end, Node and Supabase behind it.
                        </p>"""
new_about = """                        <p class="about-copy about-copy--lead">
                            I'm a <strong>junior full stack developer</strong> in Addis Ababa, and a Computer Science graduate
                            from <strong>Unity University</strong>. I like owning a feature end to end \u2014 the layout on screen,
                            the states nobody notices until they break, and the database underneath it.
                        </p>"""
assert t.count(old_about) == 1
t = t.replace(old_about, new_about)

css_anchor = '.section-next{'
assert t.count(css_anchor) == 1
css = """.projects-more{display:flex;align-items:center;justify-content:space-between;gap:1.2rem 2rem;flex-wrap:wrap;margin-top:2.3rem;padding:1.3rem 1.6rem;border:1px dashed rgba(200,169,126,.26);border-radius:1.1rem;background:rgba(255,255,255,.015)}
.projects-more-kicker{font-size:.6rem;letter-spacing:.2em;text-transform:uppercase;font-weight:700;color:var(--accent-ink);margin:0 0 .35rem}
.projects-more-copy{margin:0;color:var(--muted);font-size:.92rem;line-height:1.6;max-width:52ch}
.projects-more-link{display:inline-flex;align-items:center;gap:.45rem;font-size:.8rem;font-weight:600;color:var(--text);text-decoration:none;border-bottom:1px solid rgba(200,169,126,.35);padding-bottom:2px;white-space:nowrap;transition:color .35s var(--ease-soft),border-color .35s var(--ease-soft)}
.projects-more-link:hover,.projects-more-link:focus-visible{color:var(--accent-ink);border-color:var(--accent-ink)}
"""
t = t.replace(css_anchor, css + css_anchor)

mark_anchor = '''<div class="section-next" data-reveal style="--d:360ms">
            <a class="btn-hero btn-hero--ghost section-next-btn" href="#contact" data-target="contact">'''
assert t.count(mark_anchor) == 1
strip = """<div class="projects-more" data-reveal style="--d:300ms">
            <div>
                <p class="projects-more-kicker">In progress</p>
                <p class="projects-more-copy">The next builds are underway. Nothing goes up until it is worth looking at \u2014 when it is, it lands here and in the repos first.</p>
            </div>
            <a class="projects-more-link" href="https://github.com/bereket-codes" target="_blank" rel="noopener noreferrer">Watch the repos <i class="fa-brands fa-github" aria-hidden="true"></i></a>
        </div>
        """
t = t.replace(mark_anchor, strip + '        ' + mark_anchor)

old_print = '.site-nav,.scroll-progress,.hero-atmos,.hero-marquee,.hero-visual,.section-next,.skip,footer'
new_print = '.site-nav,.scroll-progress,.hero-atmos,.hero-marquee,.hero-visual,.section-next,.projects-more,.skip,footer'
assert t.count(old_print) == 1
t = t.replace(old_print, new_print)

data = t.encode('utf-8')
print('bytes', len(data), 'blob', hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest())
p.write_bytes(data)
