from pathlib import Path

p = Path("index.html")
h = p.read_text(encoding="utf-8")

OLD_COL = '<div class="col-12 col-lg-4" data-reveal>'
NEW_COL = '<div class="col-12 col-md-6 col-lg-3" data-reveal>'
if h.count(OLD_COL) != 3:
    raise SystemExit("expected 3 project columns, found %d" % h.count(OLD_COL))
h = h.replace(OLD_COL, NEW_COL)

CARD = '''            <div class="col-12 col-md-6 col-lg-3" data-reveal>
                <article class="card-surface project-card" data-tilt="5">
                    <div class="project-image">
                        <img src="Habeshacart.jpg" alt="HabeshaCart storefront with birr pricing and a live cart total" width="900" height="506" loading="lazy" decoding="async" data-fallback>
                        <div class="placeholder-icon"><i class="fa-solid fa-cart-shopping" aria-hidden="true"></i></div>
                    </div>
                    <div class="project-body">
                        <div class="project-head">
                            <h3 class="project-name">HabeshaCart</h3>
                            <span class="project-date">Nov 2026</span>
                        </div>
                        <p class="project-summary flex-grow-1">A six-product storefront priced in birr, with a cart that recalculates as you add, a free-delivery threshold and a simulated Telebirr checkout — plain HTML, CSS and JavaScript, no backend.</p>
                        <ul class="project-specs">
                            <li>Live cart totals</li>
                            <li>Free-delivery threshold</li>
                            <li>Simulated Telebirr checkout</li>
                        </ul>
                        <div class="project-tags">
                            <span class="project-tag">HTML5</span><span class="project-tag">CSS3</span><span class="project-tag">JavaScript</span><span class="project-tag">ETB pricing</span>
                        </div>
                        <div class="project-links">
                            <a href="https://bereket-codes.github.io/habeshacart/" target="_blank" rel="noopener noreferrer" class="btn-project">Open HabeshaCart <i class="fa-solid fa-arrow-up-right-from-square" aria-hidden="true"></i></a>
                            <a href="https://github.com/bereket-codes/habeshacart" target="_blank" rel="noopener noreferrer" class="link-project">View code <i class="fa-brands fa-github" aria-hidden="true"></i></a>
                        </div>
                    </div>
                </article>
            </div>
'''

ANCHOR = """                </article>
            </div>
        </div>

        <div class="projects-more" data-reveal style="--d:300ms">"""
NEW_ANCHOR = """                </article>
            </div>
""" + CARD + """        </div>

        <div class="projects-more" data-reveal style="--d:300ms">"""
if ANCHOR not in h:
    raise SystemExit("grid end anchor missing")
h = h.replace(ANCHOR, NEW_ANCHOR, 1)

OLD_HERO = '<a href="#projects" data-target="projects">FlowGuard</a>'
NEW_HERO = OLD_HERO + '\n            <a href="#projects" data-target="projects">HabeshaCart</a>'
if OLD_HERO not in h:
    raise SystemExit("hero work link missing")
h = h.replace(OLD_HERO, NEW_HERO, 1)

assert h.count('class="project-name"') == 4
p.write_text(h, encoding="utf-8")
print("patched", len(h))
