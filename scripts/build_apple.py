"""Builds the main page, docs/index.html: the CV laid out after Apple's Human Interface Guidelines with Liquid Glass."""
import os, runpy, pathlib, html, hashlib
here = os.path.dirname(__file__)
g = runpy.run_path(os.path.join(here, 'build_html.py'))   # reuses the CV content (and rebuilds the main page)
e = html.escape
NAME, ROLE, PHONE, PHONE_HREF, EMAIL, LINKEDIN = (g[k] for k in ['NAME','ROLE','PHONE','PHONE_HREF','EMAIL','LINKEDIN'])
ABOUT, JOBS, SKILLS, TOOLS, AWARDS, EDU, SCENE, I = (g[k] for k in ['ABOUT','JOBS','SKILLS','TOOLS','AWARDS','EDU','SCENE','I'])
ver = lambda f: hashlib.sha1(open(os.path.join(here, '..', 'docs', 'assets', f), 'rb').read()).hexdigest()[:8]

def glyph(name):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{I[name]}"/></svg>'

def tile(name, color):
    return f'<span class="tile {color}">{glyph(name)}</span>'

def section(title, body, cls='', sid=''):
    idattr = f' id="{sid}"' if sid else ''
    return f'<section class="group {cls}"{idattr}><h2>{e(title)}</h2>{body}</section>'

jobs = []
for logo, title, contract, company, dates, bullets in JOBS:
    kind = ' · Contract via Grid Dynamics' if contract else ''
    lis = ''.join(f'<li>{e(b)}</li>' for b in bullets)
    jobs.append(f'''<li class="job"><img src="../assets/logos/{logo}.svg" alt="{e(company)} logo" width="44" height="44">
<div class="job-body"><div class="job-top"><h3>{e(title)}</h3><span class="secondary">{e(dates)}</span></div>
<div class="secondary">{e(company)}{kind}</div><ul class="bullets">{lis}</ul></div></li>''')

contact = f'''<ul class="list">
<li class="row">{tile('phone','green')}<a href="{PHONE_HREF}">{e(PHONE)}</a></li>
<li class="row">{tile('mail','blue')}<a href="mailto:{EMAIL}">{e(EMAIL)}</a></li>
<li class="row">{tile('place','red')}<span class="tinted">Yerevan, Armenia (remote)</span></li>
<li class="row">{tile('link','indigo')}<a href="{LINKEDIN}">LinkedIn profile</a><span class="chev" aria-hidden="true">›</span></li></ul>'''
skills = '<ul class="list">' + ''.join(f'<li class="row plain">{e(s)}</li>' for s in SKILLS) + '</ul>'
tools = '<div class="inset tags">' + ''.join(f'<span class="tag">{e(t)}</span>' for t in TOOLS) + '</div>'
langs = '<ul class="list"><li class="row plain">English, Russian and Armenian, all fluent</li></ul>'
medal_color = {'silver': 'gray', 'bronze': 'orange'}
awards = '<ul class="list">' + ''.join(f'<li class="row"><span class="tile medal {c} txt">{m}</span><span>{e(t)}</span></li>' for c, m, t in AWARDS) + '</ul>'
def edu_row(a, b, c):
    school, years = c.split(' · ')
    return (f'<li class="row edu">{tile("school","blue")}<div class="edu-body">'
            f'<span class="strong">{e(a)}, {e(b)}</span>'
            f'<div class="edu-sub secondary"><span>{e(school)}</span><span class="when">{e(years)}</span></div></div></li>')
edu = '<ul class="list">' + ''.join(edu_row(a, b, c) for a, b, c in EDU) + '</ul>'
about = '<div class="inset prose">' + ''.join(f'<p>{e(p)}</p>' for p in ABOUT) + '</div>'
scene = SCENE

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{NAME} · CV</title>
<meta name="description" content="{NAME}, {ROLE}. CV and contact details.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23007AFF'/%3E%3Ctext x='32' y='41' text-anchor='middle' font-family='Arial' font-size='24' fill='white'%3EHB%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="../assets/apple.css?v={ver('apple.css')}">
<script defer src="../assets/egg.js?v={ver('egg.js')}"></script>
</head>
<body>
<main class="page">
<header class="hero">
  <img class="avatar" src="../assets/photo.jpg" width="480" height="480" alt="Portrait of {NAME}">
  <div class="id glass-panel">
    <h1>{NAME}</h1>
    <p class="role">{e(ROLE)}</p>
    <p class="print-contact"><a href="{PHONE_HREF}">{e(PHONE)}</a><span class="dot"> · </span><a href="mailto:{EMAIL}">{e(EMAIL)}</a><span class="dot"> · </span><span>Yerevan, Armenia (remote)</span><span class="dot"> · </span><a href="{LINKEDIN}">LinkedIn</a></p>
    <div class="actions">
      <a class="btn filled" href="../Hrachya-Babujyan-CV.pdf" target="_blank">{glyph('download')}Download PDF</a>
    </div>
  </div>
  <button id="theme-toggle" class="theme-toggle" type="button" aria-label="Switch light or dark appearance">{glyph('dark')}</button>
</header>
<div class="layout">
  <div class="main">
    {section('Summary', about, sid='summary')}
    {section('Work Experience', '<ul class="list jobs">' + ''.join(jobs) + '</ul>', sid='work')}
    {section('Education', edu, sid='education')}
  </div>
  <aside class="side">
    {section('Contact', contact, sid='contact')}
    {section('Skills', skills, sid='skills')}
    {section('Tools', tools)}
    {section('Languages', langs)}
    {section('Awards', awards)}
  </aside>
</div>
<footer><button class="flake" type="button" aria-label="Let it snow">❄</button></footer>
</main>
<nav class="tabbar" aria-label="Sections">
  <span class="tab-indicator" aria-hidden="true"></span>
  <a href="#contact" class="tab active">{glyph('contact')}<span>Contact</span></a>
  <a href="#summary" class="tab">{glyph('person')}<span>Summary</span></a>
  <a href="#work" class="tab">{glyph('work')}<span>Experience</span></a>
  <a href="#education" class="tab">{glyph('school')}<span>Education</span></a>
</nav>
<script>
(() => {{
  const r = document.documentElement, k = 'cv-theme', s = localStorage.getItem(k);
  // follow the system appearance until a theme is picked with the toggle
  const sys = matchMedia('(prefers-color-scheme: dark)');
  if (s) r.dataset.theme = s; else r.dataset.theme = sys.matches ? 'dark' : 'light';
  sys.addEventListener('change', e => {{ if (!localStorage.getItem(k)) r.dataset.theme = e.matches ? 'dark' : 'light'; }});
  document.getElementById('theme-toggle').addEventListener('click', () => {{
    const dark = r.dataset.theme ? r.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
    r.dataset.theme = dark ? 'light' : 'dark'; localStorage.setItem(k, r.dataset.theme);
  }});
  // tab bar: highlight the section in view
  const tabs = [...document.querySelectorAll('.tab')];
  const ids = ['summary','work','education','contact'];
  const ind = document.querySelector('.tab-indicator'); let current = null, locked = false;
  const place = (tab, animate) => {{
    if (!tab) return;
    ind.style.width = tab.offsetWidth + 'px'; ind.style.transform = `translateX(${{tab.offsetLeft}}px)`;
    tabs.forEach(t => t.classList.toggle('active', t === tab));
    if (animate) {{ ind.classList.remove('moving'); void ind.offsetWidth; ind.classList.add('moving'); }}
  }};
  const setActive = (id, animate = true) => {{
    if (id === current) return; current = id;
    place(tabs.find(t => t.getAttribute('href') === '#' + id), animate);
  }};
  const pick = () => {{
    if (locked) return;
    // the section under a reading line near the top of the screen wins
    const line = innerHeight * 0.25;
    let best = null, fallback = 'contact', fbTop = -Infinity;
    for (const id of ids) {{
      const el = document.getElementById(id); if (!el) continue;
      const r = el.getBoundingClientRect();
      if (r.top <= line && r.bottom > line) {{ best = id; break; }}
      if (r.top <= line && r.top > fbTop) {{ fallback = id; fbTop = r.top; }}
    }}
    // on wide screens Education is the last thing on the page, so the bottom of the page selects it
    if (innerWidth > 860 && scrollY + innerHeight >= document.documentElement.scrollHeight - 4) best = 'education';
    // at the very top of the page Contact is selected
    if (scrollY < 24) best = 'contact';
    setActive(best || fallback);
  }};
  // a tapped tab stays selected until you scroll by hand again
  tabs.forEach(t => t.addEventListener('click', () => {{ locked = true; setActive(t.getAttribute('href').slice(1)); }}));
  // the Contact tab always goes to the very top of the page
  const contactTab = tabs.find(t => t.getAttribute('href') === '#contact');
  contactTab.addEventListener('click', ev => {{
    ev.preventDefault(); scrollTo({{ top: 0, behavior: 'smooth' }}); history.replaceState(null, '', '#contact');
  }});
  ['wheel', 'touchmove', 'keydown'].forEach(ev => addEventListener(ev, () => {{ locked = false; }}, {{ passive: true }}));
  addEventListener('resize', () => {{ const a = tabs.find(t => t.classList.contains('active')); ind.classList.add('instant'); place(a, false); requestAnimationFrame(() => ind.classList.remove('instant')); }});
  ind.classList.add('instant'); pick(); requestAnimationFrame(() => requestAnimationFrame(() => ind.classList.remove('instant')));
  // on phones the bar shows while you scroll and tucks away when you stop
  const bar = document.querySelector('.tabbar'); let idle;
  const wake = () => {{ bar.classList.remove('idle'); clearTimeout(idle); idle = setTimeout(() => bar.classList.add('idle'), 1400); }};
  addEventListener('scroll', () => {{ pick(); wake(); }}, {{ passive: true }}); wake();
  // touching the page (to stop a scroll or tap something) tucks the bar away at once;
  // after tapping a tab it hides once the jump has finished
  const hideNow = () => {{ clearTimeout(idle); bar.classList.add('idle'); }};
  addEventListener('pointerdown', ev => {{ if (!bar.contains(ev.target)) hideNow(); }}, {{ passive: true }});
  tabs.forEach(t => t.addEventListener('click', wake));
}})();
</script>
</body>
</html>
'''
main = page.replace('../assets/', 'assets/').replace('../Hrachya-Babujyan-CV.pdf', 'Hrachya-Babujyan-CV.pdf').replace('href="../"', 'href="./"')
pathlib.Path(here, '..', 'docs', 'index.html').write_text(main)
out = pathlib.Path(here, '..', 'docs', 'apple'); out.mkdir(exist_ok=True)
(out / 'index.html').write_text('<!DOCTYPE html><meta charset="utf-8"><title>Moved</title><meta http-equiv="refresh" content="0; url=../"><link rel="canonical" href="../"><a href="../">Hrachya Babujyan · CV</a>')
print('apple ok', len(page))
