"""Generate static pages. Run with python3 -B tools/build.py."""
from argparse import ArgumentParser
from html import escape
import json
from urllib.parse import urlsplit
from pathlib import Path
from work import projects, services

ROOT = Path(__file__).resolve().parents[1]
(ROOT / 'projects').mkdir(exist_ok=True)
parser = ArgumentParser(description=__doc__)
parser.add_argument('--base-url', default='https://eigenbitlabs.pages.dev/',
                    help='Public HTTPS site URL, including any path prefix')
BASE = parser.parse_args().base_url.rstrip('/') + '/'
url = urlsplit(BASE)
if url.scheme != 'https' or not url.hostname or url.username or url.query or url.fragment or any(c in BASE for c in '<>"& '):
    parser.error('Expected an HTTPS site URL without credentials, query or fragment')
urls = []
MAIL = 'naeemullahullah29@gmail.com'
GITHUB = 'https://github.com/Naeem5435'
UPWORK = 'https://www.upwork.com/freelancers/~01ac975618ebd7babb'
FIVERR = 'https://www.fiverr.com/naeem_ullah2'
PAGES = dict(Home='index.html', Projects='projects.html', Services='services.html', About='about.html', Contact='contact.html')

def icon(name):
    paths = dict(
        down='M12 4v16m-7-7 7 7 7-7', arrow='M4 12h16m-7-7 7 7-7 7', out='M5 19 19 5M6 5h13v13',
        back='M20 12H4m7-7-7 7 7 7', minus='M5 12h14',
        moon='M20.7 14.2A9 9 0 0 1 9.8 3.3a9 9 0 1 0 10.9 10.9Z',
        sun='M16 12a4 4 0 1 1-8 0 4 4 0 0 1 8 0ZM12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5',
        network='m12 6-7 11m14 0L12 6M8 19h8M14.5 4a2.5 2.5 0 1 1-5 0 2.5 2.5 0 1 1 5 0ZM7 19a2.5 2.5 0 1 1-5 0 2.5 2.5 0 1 1 5 0Zm15 0a2.5 2.5 0 1 1-5 0 2.5 2.5 0 1 1 5 0Z',
        chip='M5 5h14v14H5zM9 9h6v6H9zM2 9h3m-3 6h3m14 0h3m-3-6h3M9 2v3m6-3v3m0 14v3m-6-3v3',
        pcb='M6 3h12q3 0 3 3v12q0 3-3 3H6q-3 0-3-3V6q0-3 3-3ZM8 3v7l6 6v5M3 16h4m9-13v5m5 3h-5m-6 5a1.5 1.5 0 1 1-3 0 1.5 1.5 0 1 1 3 0Zm6-6a1.5 1.5 0 1 1-3 0 1.5 1.5 0 1 1 3 0Z',
        digital='M2 15h4V6h6v9h6V6h4M2 20h20',
        wave='M2 12h4l3-9 5 18 3-9h5',
        paper='M5 2h9l5 5v15H5zM13 2v6h6M9 12h6m-6 4h4',
        menu='M2 7h20M2 17h20', close='M5 5l14 14M5 19 19 5',
        copy='M9 9h12v12H9zM15 5V3H3v12h2', check='m4 12 5 5L20 6',
        refresh='M20 4v6h-6M4 20v-6h6M4.6 9a8 8 0 0 1 14.5-1L20 10M4 14l.9 2a8 8 0 0 0 14.5-1',
        expand='M14 4h6v6M20 4l-7 7m-3 9H4v-6m0 6 7-7'
    )
    return f'<svg class="icon {name}" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{paths[name]}"/></svg>'

arrow, out = icon('arrow'), icon('out')
def brand(prefix):
    return f'<a class="brand" href="{prefix}index.html"><img src="{prefix}assets/mark.svg" width="38" height="38" alt="">Eigenbit Labs</a>'

def page(section, title, description, body, project=None):
    prefix = '../' if project else ''
    location = f'projects/{project.slug}.html' if project else PAGES[section]
    current = ' aria-current="page"'
    nav = ''.join(f'<a href="{prefix}{url}"{current if k==section and not project else ""} class="{"active" if k==section else ""}">{k}</a>' for k,url in PAGES.items() if k != 'Contact')
    foot = ''.join(f'<a href="{prefix}{v}">{k}</a>' for k,v in PAGES.items() if k!='Home')
    cta = '' if section=='Contact' else f'''
    <section class="invite wrap">
      <div><h2>Have a project in mind?</h2><p>Tell me what you’re building and where you need help.</p></div>
      <a class="btn primary" href="{prefix}contact.html">Get in touch {arrow}</a>
    </section>'''
    extra = '<script src="js/pca.js" defer></script>' if section=='About' else ''
    title = escape(title) + ' | Eigenbit Labs'
    description = escape(description)
    # Cloudflare redirects .html URLs to their extensionless equivalents.
    path = location if section != 'Home' else ''
    if url.hostname.endswith(('.workers.dev', '.pages.dev')):
        path = path.removesuffix('.html')
    canonical = BASE + path
    if section == 'Home':
        extra += '<meta name="google-site-verification" content="n6IdxW-HWkrzYT8xGvTtJZIpUKVHettW61aMQkZJ9Yg" />\n  '
        extra += '<meta name="google-site-verification" content="DeJibTPtGCbD3gYGyRh1dkGwY5o3t28yZsRBJd2nahE" />\n  '
        schema = {
            '@context': 'https://schema.org',
            '@type': 'WebSite',
            'name': 'Eigenbit Labs',
            'url': BASE,
            'author': {
                '@type': 'Person', 'name': 'Naeem Ullah',
                'jobTitle': 'Electrical Engineer', 'sameAs': [GITHUB],
            },
        }
        extra += f'<script type="application/ld+json">{json.dumps(schema)}</script>'
    urls.append(canonical)
    html = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{canonical}">
  <meta property="og:site_name" content="Eigenbit Labs">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:image" content="{BASE}assets/og.png">
  <meta property="og:url" content="{canonical}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" type="image/svg+xml" href="{prefix}assets/mark.svg">
  <link rel="apple-touch-icon" href="{prefix}assets/apple-touch-icon.png">
  <link rel="preload" href="{prefix}assets/fonts/geist.woff2" as="font" type="font/woff2" crossorigin>
  <script>
    document.documentElement.dataset.theme = matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    try {{
      const mode = localStorage.getItem('eigenbit-theme');
      if (mode === 'dark' || mode === 'light') document.documentElement.dataset.theme = mode;
    }} catch {{}}
  </script>
  <link rel="stylesheet" href="{prefix}css/site.css">
  <script src="{prefix}js/site.js" defer></script>
  {extra}
</head>
<body id="top">
  <a class="skip" href="#main">Skip to content</a>
  <header class="mast">
    <div class="wrap bar">
      {brand(prefix)}
      <nav id="navigation" aria-label="Main">{nav}</nav>
      <div class="nav-tools">
        <button type="button" class="theme" hidden aria-label="Dark mode" aria-pressed="false">{icon('moon')}{icon('sun')}</button>
        <a class="btn dark" href="{prefix}contact.html">Get in touch {arrow}</a>
      </div>
      <button class="toggle" hidden aria-label="Menu" aria-expanded="false" aria-controls="navigation">{icon('menu')}{icon('close')}</button>
    </div>
  </header>
  <main id="main">
    {body}
    {cta}
  </main>
  <footer>
    <div class="wrap">
      <div class="foot-top">{brand(prefix)}<nav aria-label="Footer">{foot}</nav></div>
      <div class="foot-end"><span>© 2026 Naeem Ullah</span><a href="{GITHUB}">GitHub {out}</a><a href="{UPWORK}">Upwork {out}</a><a href="{FIVERR}">Fiverr {out}</a></div>
    </div>
  </footer>
</body>
</html>
'''
    html = '\n'.join(line.rstrip() for line in html.splitlines() if line.strip()) + '\n'
    (ROOT/location).write_text(html,encoding='utf-8')

def card(p, heading="h3"):
    style = " featured" if heading == "h2" and p is projects[0] and len(projects) % 2 else ""
    feature = f'<span class="feature-link">Read case study {arrow}</span>' if heading=="h2" else ""
    return f'''
      <article class="card{style}" data-group="{p.group}">
        <div class="frame"><img src="assets/covers/{p.image}.webp" width="1200" height="675" alt=""></div>
        <div class="card-copy">
          <span class="label">{p.category}</span>
          <{heading}><a href="projects/{p.slug}.html">{p.title} {arrow}</a></{heading}>
          <p>{p.summary}</p>
          <div class="evidence"><strong>{p.metric}</strong><span>{p.metric_description}</span></div>{feature}
        </div>
      </article>'''

def intro(title, subtitle):
    return f'<section class="intro wrap"><h1>{title}<span>.</span></h1><p>{subtitle}</p></section>'

def service_list(full=False):
    items = ''
    for i, (name, description, stack, project) in enumerate(services):
        link = ''
        if project is not None:
            p = projects[project]
            link = f'<a class="text-link" href="projects/{p.slug}.html">{p.title} case study {arrow}</a>'
        symbol = ('network','chip','pcb','digital','wave','paper')[i]
        num = f'<span class="service-icon">{icon(symbol)}</span>'
        if full:
            items += f'<article class="service" id="service-{i}">{num}<h2>{name}</h2><div><p>{description}</p><ul class="tech" aria-label="Tools and topics">{''.join(f'<li>{item}</li>' for item in stack.split(', '))}</ul>{link}</div></article>'
        else:
            items += f'<a href="services.html#service-{i}">{num}{name}{arrow}</a>'
    return items

page('Home','Naeem Ullah · Machine learning and embedded systems',
     'Eigenbit Labs is the engineering portfolio of Naeem Ullah. Explore independent projects in machine learning, language models, wireless systems and electronics.', f'''
    <section class="hero">
      <div class="wrap hero-grid">
        <div class="hero-content">
          <a class="byline" href="about.html"><img src="assets/naeem.jpg" alt="" width="40" height="40"><strong>Naeem Ullah</strong><span>Electrical Engineer</span></a>
          <h1>Machine learning<br>meets <span>hardware.</span></h1>
          <p>I build AI assistants that run locally, train models to identify radio signals, and design embedded systems.</p>
          <div class="actions">
            <a class="btn primary" href="projects.html">View projects {arrow}</a>
            <a class="btn secondary" href="{GITHUB}"><img src="assets/github.svg" width="20" height="20" alt=""> GitHub {out}</a>
          </div>
        </div>
        <div class="hero-art" aria-hidden="true">
          <div class="grid-paper"></div><div class="traces"></div>
          <div class="silicon"></div>
          <i></i><i></i><i></i><i></i>
        </div>
      </div>
    </section>
    <section class="band" id="projects">
      <div class="wrap">
        <div class="heading"><h2>Selected projects</h2><a class="text-link" href="projects.html">View all projects {arrow}</a></div>
        <div class="cards">{''.join(card(p) for p in projects[:3])}</div>
      </div>
    </section>
    <section class="wrap band expertise" id="services">
      <div><h2>Engineering services</h2><p>I can help you choose a model, design a circuit or test a working prototype.</p><a class="text-link" href="services.html">View services {arrow}</a></div>
      <div class="disciplines">{service_list()}</div>
    </section>''')

groups = [('all','All projects'), ('ai','AI &amp; ML'), ('digital','Digital design'), ('embedded','Embedded &amp; PCB')]
buttons = ''.join(f'<button data-filter="{g}" aria-pressed="{"true" if g=="all" else "false"}">{label}</button>' for g,label in groups)
page('Projects', 'Projects', 'Five independent engineering projects by Naeem Ullah, including source code, evaluation results, circuit layouts and diagrams.', f'''
    {intro("Projects","Five engineering case studies with design decisions, test results and limitations.")}
    <section class="wrap gallery" aria-label="All projects">
      <div class="filters" role="group" aria-label="Filter by discipline" hidden>{buttons}</div>
      <div class="sr" role="status" id="result-count"></div>
      <div class="cards">{''.join(card(p, "h2") for p in projects)}</div>
    </section>''')

for j,p in enumerate(projects):
    nxt = projects[(j+1)%len(projects)]
    source = f'<a class="btn secondary" href="{GITHUB}/{p.repo}">View on GitHub {out}</a>' if p.repo else ''
    page('Projects',p.title, p.summary, f'''
    <article class="wrap case">
      <a class="back-link" href="../projects.html">{icon("back")} All projects</a>
      <div class="case-top">
        <div>
          <div class="label">{p.category}</div>
          <h1>{p.title}</h1>
          <p>{p.summary}</p>
          <div class="actions"><a class="btn primary" href="#results">Test results {icon("down")}</a>{source}</div>
        </div>
        <img src="../assets/covers/{p.image}.webp" width="1200" height="675" alt="">
      </div>
      <div class="case-body">
        <aside>
          <div class="metric"><strong>{p.metric}</strong><p>{p.metric_description}</p></div>
          <h2 class="label">Project type</h2>
          <p>Independent {"prototype" if not p.repo else "project"}</p>
          <h2 class="label">Tools</h2><p>{p.stack}</p>
        </aside>
        <div>
          <span class="label">Design</span><h2>{p.question}</h2>
          <p>{p.approach}</p>
          <figure>
            <a href="../assets/projects/{p.figure}" aria-label="Open full-size project figure"><img loading="lazy" src="../assets/projects/{p.figure}" width="{p.size[0]}" height="{p.size[1]}" alt="{p.caption}"><span>View full size {icon("expand")}</span></a>
            <figcaption>{p.caption}</figcaption>
          </figure>
          <span id="results" class="label">Results</span><h2>{p.finding}</h2>
          <p>{p.details}</p>
        </div>
      </div>
      <dialog aria-label="Project figure" class="viewer">
        <div class="viewer-bar"><span>{p.title}</span><button aria-label="Zoom in" class="zoom">{icon('expand')}{icon('minus')}</button><button aria-label="Close figure" class="dismiss">{icon('close')}</button></div>
        <div class="pan" tabindex="0" role="region" aria-label="Scrollable image"><img src="../assets/projects/{p.figure}" loading="lazy" alt="{p.caption}"></div>
      </dialog>
      <a class="next" href="{nxt.slug}.html"><span class="label">Next project</span><img src="../assets/covers/{nxt.image}.webp" width="82" height="50" loading="lazy" alt="">{nxt.title} {arrow}</a>
    </article>''', p)

steps = [
    ('Scope', 'Send the goal, timeline and available data. I’ll reply with a written plan, fixed price and milestones.'),
    ('Build', 'I share progress at each milestone so you can review the work and flag changes early.'),
    ('Test', 'I report what passed, what failed and what still needs testing on hardware.'),
    ('Handover', 'You get the source files, a setup guide and a call to walk through the work together.')
]
page('Services','Engineering services','Machine learning, local AI applications, embedded firmware, PCB layouts, FPGA verification and wireless simulation.',f'''
    {intro("Services","Work directly with me on a prototype, a model evaluation or a hardware design review.")}
    <section class="service-list wrap" aria-label="Engineering services">{service_list(True)}</section>
    <section class="tint band" id="process">
      <div class="wrap"><h2>How we’ll work together</h2>
      <ol class="steps">{''.join(f'<li><h3>{name}</h3><p>{text}</p></li>' for name,text in steps)}</ol></div>
    </section>''')

page('About','About Naeem Ullah','Electrical engineer and founder of Eigenbit Labs. My research at Tianjin University applies machine learning to wireless communications.',f'''
    <section class="wrap bio">
      <img class="portrait" src="assets/naeem.jpg" alt="Naeem Ullah" width="560" height="739">
      <div>
        <p class="label">About me</p>
        <h1>I’m Naeem Ullah<span>.</span></h1>
        <p>I’m the electrical engineer behind Eigenbit Labs. At Tianjin University, I study how machine learning and language models can improve wireless systems.</p>
        <p>I started with circuits and firmware. I designed circuit boards during an internship and built projects with FPGAs, ESP32 boards and Raspberry Pi computers. My software work now includes local AI assistants and reinforcement learning agents.</p>
        <p class="degree">Master’s student in Information and Communication Engineering<br><strong>Tianjin University</strong></p>
        <div class="actions"><a class="btn primary" href="projects.html">View projects {arrow}</a><a class="text-link" href="{GITHUB}">GitHub {out}</a></div>
      </div>
    </section>
    <section class="tint band"><div class="wrap lab">
      <div>
        <h2>Why Eigenbit?</h2>
        <p>Eigenvectors keep turning up in my work, from machine learning to wireless communication. The second half of the name comes from the bits that carry information in digital systems.</p>
        <p>Here’s an example. Each dot represents a simulated radio sample. The arrow shows the direction in which the dots spread out the most. That direction is the first principal component.</p>
        <button type="button" class="btn secondary" id="resample" hidden>{icon("refresh")} Try another batch</button>
      </div>
      <figure class="scope"><noscript><p>Enable JavaScript to try the interactive example.</p></noscript>{(ROOT/"tools/pca.svg").read_text()}<figcaption id="pca-out" role="status"></figcaption></figure>
    </div></section>''')

page('Contact','Get in touch','Contact Naeem Ullah by email, Upwork or Fiverr to discuss a project.',f'''
    <section class="wrap contact">
      <div>
        <h1>Get in touch<span>.</span></h1>
        <p>Tell me what you’re building, which data or hardware you have, and when you need it. I’ll reply with questions or a proposed plan.</p>
        <div class="mail"><a href="mailto:{MAIL}">{MAIL}</a>
          <button type="button" hidden id="copy" aria-label="Copy email address" title="Copy email address">{icon("copy")}{icon("check")}</button>
          <span role="status" id="copy-status"></span>
        </div>
        <a class="btn primary" href="mailto:{MAIL}?subject=Engineering%20project%20inquiry">Email Naeem {out}</a>
      </div>
      <aside>
        <div class="byline"><img src="assets/naeem.jpg" alt="" width="44" height="44"><strong>Naeem Ullah</strong></div>
        <a href="{UPWORK}">Hire me on Upwork {out}</a>
        <a href="{FIVERR}">Hire me on Fiverr {out}</a>
        <a href="{GITHUB}">See my GitHub {out}</a>
      </aside>
    </section>''')

entries = ''.join(f'  <url><loc>{escape(url)}</loc></url>\n' for url in urls)
(ROOT / 'sitemap.xml').write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + entries + '</urlset>\n', encoding='utf-8')

(ROOT / 'robots.txt').write_text(
    f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n', encoding='utf-8')
