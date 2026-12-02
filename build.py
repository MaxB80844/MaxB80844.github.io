import os, sys
OUT = sys.argv[1]
NAME = "Max Aberinger"
EMAIL = "you@email.com"
LINKEDIN = "https://www.linkedin.com/in/your-handle"

PAGES = [("index.html", "Home"), ("about.html", "About"), ("experience.html", "Experience"),
         ("projects.html", "Projects"), ("contact.html", "Contact")]

def head(title, desc):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0b0c0d">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/img/og.jpg">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' fill='%230b0c0d'/><rect x='9' y='9' width='14' height='14' fill='%23ff5a1f'/></svg>">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
<script>
  // hide animated elements until JS is ready; failsafe reveals everything if the CDN is unreachable
  document.documentElement.classList.add("js");
  setTimeout(function () {{ if (!document.documentElement.classList.contains("ready")) document.documentElement.classList.remove("js"); }}, 3500);
</script>
<script src="https://unpkg.com/lenis@1.1.13/dist/lenis.min.js" defer></script>
<script type="module" src="assets/js/main.js"></script>
</head>
<body>
<div class="grid-bg" aria-hidden="true"></div>
"""

def header(active):
    cur = ' aria-current="page"'
    links = "".join(
        f'<a href="{f}"{cur if f == active else ""} class="mono">{n}</a>'
        for f, n in PAGES[1:])
    mlinks = "".join(f'<a href="{f}">{n}<span class="mono muted">0{i+1}</span></a>' for i, (f, n) in enumerate(PAGES))
    return f"""<header class="site-header">
  <a href="index.html" class="logo" aria-label="Home"><span class="sq"></span>MA/</a>
  <nav class="nav" aria-label="Main">{links}</nav>
  <button class="menu-btn mono" aria-label="Open menu">Menu</button>
</header>
<div class="mobile-menu" aria-label="Menu">
  <button class="close mono" aria-label="Close menu">Close</button>
  {mlinks}
  <p class="mono muted" style="margin-top:28px">Honolulu, Oʻahu · Summer 2027 internship</p>
</div>
"""

def cta():
    return f"""<section class="cta-band">
  <div class="wrap">
    <p class="mono muted" data-reveal>Hiring for Summer 2027 on Oʻahu?</p>
    <a href="contact.html" data-reveal><span class="huge">Let's<br><span class="outline">build.</span></span></a>
  </div>
</section>
"""

def footer():
    return f"""<footer class="site-footer mono muted">
  <span>© 2026 {NAME}</span>
  <span data-hst>HNL --:--:-- HST</span>
  <span><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn ↗</a> &nbsp;·&nbsp; <a href="mailto:{EMAIL}">Email</a> &nbsp;·&nbsp; <a href="assets/resume.pdf" target="_blank">Resume ↗</a></span>
</footer>
</body>
</html>
"""

def photo(cls, fb, src, left, right, extra=""):
    return f"""<figure class="photo {cls}" {extra}>
  <div class="inner" data-parallax="10"><div class="fallback {fb}"></div><div class="img" data-src="assets/img/{src}"></div></div>
  <div class="curtain"></div>
  <figcaption class="mono"><span>{left}</span><span class="muted">{right}</span></figcaption>
</figure>"""

def page_hero(lines, left, right):
    ls = "".join(f'<span class="line"><span>{l}</span></span>' for l in lines)
    return f"""<section class="page-hero"><div class="wrap">
  <h1>{ls}</h1>
  <div class="meta mono muted" data-reveal><span>{left}</span><span>{right}</span></div>
</div></section>
"""

HERO_SVG = """<svg class="hero-svg" viewBox="0 0 1440 520" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
  <!-- Ko'olau ridge -->
  <path class="stroke draw" d="M0 300 L50 270 L80 285 L120 230 L150 250 L185 190 L215 225 L250 160 L280 200 L320 140 L355 185 L390 130 L425 175 L465 150 L500 200 L540 170 L580 215 L620 195 L660 240 L720 260 L800 255 L880 270 L960 262 L1040 280 L1440 300"/>
  <path class="stroke draw" style="opacity:.35" d="M0 330 L90 300 L160 315 L240 270 L320 290 L400 250 L470 275 L560 245 L640 280 L760 300 L1440 330"/>
  <!-- Le'ahi / Diamond Head -->
  <path class="stroke-accent draw" d="M1020 420 C1080 400 1110 330 1160 318 L1180 300 L1205 312 C1250 300 1290 320 1320 350 C1360 385 1400 405 1440 412"/>
  <!-- Honolulu towers (rise from the waterline) -->
  <g>
    <rect class="tower" x="200" y="300" width="46" height="120"/>
    <rect class="tower lit" x="252" y="250" width="40" height="170"/>
    <rect class="tower" x="300" y="210" width="58" height="210"/>
    <rect class="tower lit" x="366" y="270" width="34" height="150"/>
    <rect class="tower" x="410" y="180" width="52" height="240"/>
    <rect class="tower lit" x="470" y="230" width="44" height="190"/>
    <rect class="tower" x="524" y="150" width="62" height="270"/>
    <rect class="tower lit" x="594" y="240" width="38" height="180"/>
    <rect class="tower" x="640" y="200" width="56" height="220"/>
    <rect class="tower lit" x="706" y="280" width="44" height="140"/>
    <rect class="tower" x="760" y="250" width="36" height="170"/>
    <rect class="tower lit" x="806" y="310" width="60" height="110"/>
    <rect class="tower" x="878" y="290" width="40" height="130"/>
  </g>
  <g>WINDOWS</g>
  <!-- tower crane -->
  <g>
    <path class="crane draw" d="M560 150 L560 70 M553 150 L553 70 M553 80 L560 90 M553 100 L560 110 M553 120 L560 130"/>
    <g class="crane-jib"><path class="crane draw" d="M556 70 L700 70 M556 70 L520 70 M556 70 L556 50 L700 70 M556 50 L520 70 M660 70 L660 100"/><rect x="514" y="70" width="12" height="10" fill="#ff5a1f"/></g>
  </g>
  <!-- waterline -->
  <line class="water draw" x1="0" y1="420" x2="1440" y2="420"/>
  <line class="water" x1="0" y1="440" x2="1440" y2="440" style="opacity:.35"/>
  <line class="water" x1="0" y1="462" x2="1440" y2="462" style="opacity:.2"/>
</svg>"""

import random
random.seed(7)
wins = []
for x, y, w, h in [(300,210,58,210),(410,180,52,240),(524,150,62,270),(640,200,56,220),(252,250,40,170),(470,230,44,190)]:
    for _ in range(5):
        wx = x + 6 + random.randrange(0, max(1, w - 14), 6)
        wy = y + 10 + random.randrange(0, h - 30, 12)
        wins.append(f'<rect class="window" x="{wx}" y="{wy}" width="4" height="4"/>')
HERO_SVG = HERO_SVG.replace("<g>WINDOWS</g>", "<g>" + "".join(wins) + "</g>")

def write(name, html):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(html)

# ================= HOME =================
home = head(f"{NAME} — Construction Management", f"{NAME}: Construction Management student from Hawaiʻi seeking a Summer 2027 internship on Oʻahu.") + header("index.html") + f"""
<div class="loader" aria-hidden="true">
  <div class="loader-top mono muted"><span>Pouring foundation</span><span>21.3069° N / 157.8583° W</span></div>
  <div><div class="count">000</div><div class="bar"><i></i></div></div>
</div>
<main>
<section class="hero">
  {HERO_SVG}
  <h1 class="hero-title" aria-label="Building Hawaiʻi forward">
    <span class="line"><span>Building</span></span>
    <span class="line"><span>Hawai</span><span class="okina">ʻ</span><span>i</span></span>
    <span class="line"><span class="outline">Forward.</span></span>
  </h1>
  <p class="hero-sub" data-reveal><strong>{NAME}</strong> — first-year Construction Management student, born and raised in Hawaiʻi. Looking for a <strong>Summer 2027 internship</strong> on Oʻahu.</p>
  <div class="hero-cta" data-reveal>
    <a class="btn solid" href="experience.html">View experience <span class="arrow">→</span></a>
    <a class="btn" href="assets/resume.pdf" target="_blank">Resume PDF <span class="arrow">↗</span></a>
  </div>
  <div class="hero-meta mono muted" data-reveal>
    <span class="coords">21.3069° N / 157.8583° W</span>
    <span data-hst>HNL --:--:-- HST</span>
    <span>Scroll ↓</span>
  </div>
</section>

<div class="marquee" aria-hidden="true"><div class="marquee-track">
  <span>Safety</span><span>Schedule</span><span>Cost</span><span>Quality</span><span>Community</span><span>Mālama ʻāina</span>
</div></div>

<section class="section"><div class="wrap">
  <div class="section-head"><span class="mono muted">01 — Intro</span><h2 class="h">From the<br>ground up</h2></div>
  <p class="lead reveal-words">I grew up watching cranes reshape Kakaʻako and Kapolei. Now I'm learning how the work actually gets done — <em>estimating, scheduling, safety and the people</em> who turn drawings into buildings that respect the ʻāina.</p>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap">
  <div class="stats" data-reveal data-stagger>
    <div class="stat"><span class="mono muted">Year</span><span class="num"><span data-count="1">0</span>st</span><span class="mono">B.S. Construction Mgmt</span></div>
    <div class="stat"><span class="mono muted">GPA</span><span class="num" data-count="3.8">0</span><span class="mono">[ update from resume ]</span></div>
    <div class="stat"><span class="mono muted">Certifications</span><span class="num" data-count="2">0</span><span class="mono">OSHA 10 · [ add ]</span></div>
    <div class="stat"><span class="mono muted">Available</span><span class="num">S27</span><span class="mono">May – Aug 2027 · Oʻahu</span></div>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="section-head"><span class="mono muted">02 — Place</span><h2 class="h">Mauka<br>to makai</h2></div>
  <div class="gallery">
    {photo("g1", "fb-ridge", "koolau.jpg", "Koʻolau Range", "Windward Oʻahu")}
    {photo("g2", "fb-tower", "kakaako.jpg", "Kakaʻako", "Honolulu")}
    {photo("g3", "fb-ocean", "waikiki.jpg", "Waikīkī / Lēʻahi", "South shore")}
    {photo("g4", "fb-concrete", "concrete.jpg", "Board-formed concrete", "Detail")}
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="section-head"><span class="mono muted">03 — Work</span><h2 class="h">Selected<br>projects</h2></div>
  <div class="proj-list">
    <a class="proj" href="projects.html#p1" data-fb="fb-tower" data-img="assets/img/project-1.jpg"><span class="mono muted">01</span><h3>Estimating Study</h3><span class="tags mono muted">Takeoff · Excel</span></a>
    <a class="proj" href="projects.html#p2" data-fb="fb-concrete" data-img="assets/img/project-2.jpg"><span class="mono muted">02</span><h3>Site Schedule</h3><span class="tags mono muted">CPM · Primavera</span></a>
    <a class="proj" href="projects.html#p3" data-fb="fb-ridge" data-img="assets/img/project-3.jpg"><span class="mono muted">03</span><h3>Resilient Housing</h3><span class="tags mono muted">Research · Design</span></a>
  </div>
  <div style="margin-top:36px" data-reveal><a class="btn" href="projects.html">All projects <span class="arrow">→</span></a></div>
</div></section>
</main>
""" + cta() + footer()
write("index.html", home)

# ================= ABOUT =================
about = head(f"About — {NAME}", f"About {NAME}, Construction Management student from Hawaiʻi.") + header("about.html") + page_hero(["Born on", "the rock."], "About", "Oʻahu, Hawaiʻi") + f"""
<main>
<section class="section" style="padding-top:20px"><div class="wrap">
  <div class="about-grid">
    {photo("", "fb-ocean", "portrait.jpg", NAME, "Portrait")}
    <div>
      <p class="lead reveal-words" style="margin-bottom:40px">I want to build the places my community lives, works and gathers in — <em>and build them right.</em></p>
      <p data-reveal>[ Paragraph 1 from your resume / LinkedIn — where you grew up on Oʻahu, high school, what first pulled you toward construction. ]</p>
      <p data-reveal>[ Paragraph 2 — what you're studying now, the classes and skills you're building, any job-site or trades experience. ]</p>
      <p data-reveal>[ Paragraph 3 — why Honolulu: housing, rail, resilience, keeping talent in the islands. What you want to learn in a Summer 2027 internship. ]</p>
      <div class="facts mono" data-reveal data-stagger>
        <div><span class="muted">From</span><br>[ Hometown ], Oʻahu</div>
        <div><span class="muted">School</span><br>[ University ]</div>
        <div><span class="muted">Major</span><br>Construction Management</div>
        <div><span class="muted">Grad</span><br>[ 2030 ]</div>
        <div><span class="muted">Seeking</span><br>Summer 2027 internship</div>
        <div><span class="muted">Outside work</span><br>[ Surf · Hike · Paddle ]</div>
      </div>
    </div>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="section-head"><span class="mono muted">What I bring</span><h2 class="h">Values</h2></div>
  <div class="values" data-reveal data-stagger>
    <div class="value"><span class="mono accent">01</span><div class="big">Kuleana</div><p class="muted">Ownership of my work and responsibility to the people and place it affects.</p></div>
    <div class="value"><span class="mono accent">02</span><div class="big">Safety first</div><p class="muted">Every crew member goes home the same way they came in. No shortcuts.</p></div>
    <div class="value"><span class="mono accent">03</span><div class="big">Show up</div><p class="muted">Early, prepared and ready to learn from the superintendents and trades.</p></div>
  </div>
</div></section>
</main>
""" + cta() + footer()
write("about.html", about)

# ================= EXPERIENCE =================
def t_item(when, where, title, org, bullets):
    lis = "".join(f"<li>{b}</li>" for b in bullets)
    return f"""<div class="t-item" data-reveal>
  <div class="when mono muted">{when}<br><span class="accent">{where}</span></div>
  <div class="body"><h3>{title}</h3><span class="mono muted">{org}</span><ul>{lis}</ul></div>
</div>"""

exp = head(f"Experience — {NAME}", f"Experience, education and skills of {NAME}.") + header("experience.html") + page_hero(["Experi-", "ence."], "Work · Education · Skills", '<a href="assets/resume.pdf" target="_blank" class="accent">Download resume ↗</a>') + f"""
<main>
<section class="section" style="padding-top:20px"><div class="wrap">
  <div class="section-head"><span class="mono muted">01 — Timeline</span><h2 class="h">Work &amp;<br>school</h2></div>
  <div class="timeline"><div class="progress"></div>
    {t_item("2026 — Now", "Student", "Construction Management", "[ University ] · B.S. expected [ 2030 ]", ["Coursework: [ Intro to Construction, Materials &amp; Methods, Plan Reading ]", "[ Club — e.g. Associated Schools of Construction / AGC student chapter ]", "[ Honors, scholarships, GPA ]"])}
    {t_item("[ 2025 ]", "Oʻahu", "[ Job title ]", "[ Company ] · [ City ]", ["[ What you did — action verb + result ]", "[ Tools, numbers, team size ]", "[ Something you learned ]"])}
    {t_item("[ 2024 ]", "Oʻahu", "[ Job / volunteer role ]", "[ Organization ]", ["[ e.g. Habitat for Humanity build days ]", "[ Responsibility you held ]"])}
    {t_item("[ 2022 — 2026 ]", "High school", "[ High School ]", "[ City ], Hawaiʻi", ["[ Activities, sports, leadership ]", "[ Construction / engineering classes or academy ]"])}
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="section-head"><span class="mono muted">02 — Toolbox</span><h2 class="h">Skills</h2></div>
  <div class="skills" data-reveal data-stagger>
    <div class="skill"><span class="mono accent">A</span><h4>Project controls</h4><div class="chips"><span class="chip">Estimating</span><span class="chip">Takeoffs</span><span class="chip">Scheduling</span><span class="chip">Budget tracking</span></div></div>
    <div class="skill"><span class="mono accent">B</span><h4>Software</h4><div class="chips"><span class="chip">Excel</span><span class="chip">Procore</span><span class="chip">Bluebeam</span><span class="chip">AutoCAD</span><span class="chip">[ add ]</span></div></div>
    <div class="skill"><span class="mono accent">C</span><h4>Field</h4><div class="chips"><span class="chip">OSHA 10</span><span class="chip">Plan reading</span><span class="chip">Site safety</span><span class="chip">[ add ]</span></div></div>
    <div class="skill"><span class="mono accent">D</span><h4>People</h4><div class="chips"><span class="chip">Communication</span><span class="chip">Teamwork</span><span class="chip">Leadership</span></div></div>
    <div class="skill"><span class="mono accent">E</span><h4>Languages</h4><div class="chips"><span class="chip">English</span><span class="chip">[ add ]</span></div></div>
    <div class="skill"><span class="mono accent">F</span><h4>Interests</h4><div class="chips"><span class="chip">Resilient design</span><span class="chip">Affordable housing</span><span class="chip">Sustainability</span></div></div>
  </div>
</div></section>
</main>
""" + cta() + footer()
write("experience.html", exp)

# ================= PROJECTS =================
def project(i, fb, img, title, tags, text, role, year):
    return f"""<article id="p{i}" class="section" style="padding-bottom:0"><div class="wrap">
  <div class="section-head"><span class="mono muted">0{i} — {year}</span><h2 class="h">{title}</h2></div>
  <div class="about-grid">
    {photo("", fb, img, title, tags)}
    <div>
      <p class="lead reveal-words" style="margin-bottom:32px">{text}</p>
      <div class="facts mono" data-reveal data-stagger>
        <div><span class="muted">Role</span><br>{role}</div><div><span class="muted">Tools</span><br>{tags}</div>
        <div><span class="muted">Context</span><br>[ Class / job / personal ]</div><div><span class="muted">Outcome</span><br>[ Result or grade ]</div>
      </div>
    </div>
  </div>
</div></article>"""

proj = head(f"Projects — {NAME}", f"Construction management projects by {NAME}.") + header("projects.html") + page_hero(["Proj-", "ects."], "Selected work", "Class · Field · Personal") + f"""
<main>
<section class="wrap" style="padding-bottom:20px">
  <div class="proj-list">
    <a class="proj" href="#p1" data-fb="fb-tower" data-img="assets/img/project-1.jpg"><span class="mono muted">01</span><h3>Estimating Study</h3><span class="tags mono muted">Takeoff · Excel</span></a>
    <a class="proj" href="#p2" data-fb="fb-concrete" data-img="assets/img/project-2.jpg"><span class="mono muted">02</span><h3>Site Schedule</h3><span class="tags mono muted">CPM · Primavera</span></a>
    <a class="proj" href="#p3" data-fb="fb-ridge" data-img="assets/img/project-3.jpg"><span class="mono muted">03</span><h3>Resilient Housing</h3><span class="tags mono muted">Research · Design</span></a>
  </div>
</section>
{project(1, "fb-tower", "project-1.jpg", "Estimating<br>study", "Takeoff · Excel", "[ Describe the project: a quantity takeoff and cost estimate for a small commercial building — what you measured, how you priced it, what you found. ]", "Estimator", "2026")}
{project(2, "fb-concrete", "project-2.jpg", "Site<br>schedule", "CPM · Primavera", "[ Describe it: a critical-path schedule for a multi-family build — activities, sequencing, and how you handled weather or delivery delays. ]", "Scheduler", "2026")}
{project(3, "fb-ridge", "project-3.jpg", "Resilient<br>housing", "Research · Design", "[ Describe it: research on building for hurricanes, sea-level rise or affordable housing in Hawaiʻi — what you proposed and why it matters here. ]", "Researcher", "2026")}
<div style="height:clamp(80px,12vw,160px)"></div>
</main>
""" + cta() + footer()
write("projects.html", proj)

# ================= CONTACT =================
contact = head(f"Contact — {NAME}", f"Contact {NAME} about Summer 2027 construction internships on Oʻahu.") + header("contact.html") + page_hero(["Let's", "talk."], "Open to Summer 2027 internships", "Honolulu · Kapolei · All of Oʻahu") + f"""
<main>
<section class="section" style="padding-top:20px"><div class="wrap">
  <p class="mono muted" data-reveal>Fastest way to reach me</p>
  <a class="contact-big" href="mailto:{EMAIL}" data-reveal>{EMAIL}</a>
  <div class="contact-rows" data-reveal data-stagger>
    <a class="contact-row" href="{LINKEDIN}" target="_blank" rel="noopener"><span class="mono muted">LinkedIn</span><span>Connect with me</span><span class="arrow">↗</span></a>
    <a class="contact-row" href="assets/resume.pdf" target="_blank"><span class="mono muted">Resume</span><span>Download PDF</span><span class="arrow">↗</span></a>
    <a class="contact-row" href="tel:+18080000000"><span class="mono muted">Phone</span><span>(808) 000-0000</span><span class="arrow">↗</span></a>
    <div class="contact-row"><span class="mono muted">Based in</span><span>Honolulu, Oʻahu, Hawaiʻi</span><span class="mono" data-hst></span></div>
  </div>
</div></section>
</main>
""" + footer()
write("contact.html", contact)

# ================= 404 =================
nf = head(f"Not found — {NAME}", "Page not found.") + header("") + page_hero(["404.", "No permit."], "This page hasn't been built yet", '<a href="index.html" class="accent">Back to home →</a>') + footer()
write("404.html", nf)
print("ok")
