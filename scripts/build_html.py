"""Builds the Material Design version at docs/material/index.html from the CV data below."""
import html, pathlib
import sys, os; sys.path.insert(0, os.path.dirname(__file__)); from pixel_scene import scene_svg; SCENE = scene_svg()
import hashlib; ver = lambda f: hashlib.sha1(open(os.path.join(os.path.dirname(__file__), '..', 'docs', 'assets', f), 'rb').read()).hexdigest()[:8]

I = {
 'download': "M5 20h14v-2H5v2zM19 9h-4V3H9v6H5l7 7 7-7z",
 'mail': "M20 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4l-8 5-8-5V6l8 5 8-5v2z",
 'phone': "M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z",
 'place': "M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5c-1.38 0-2.5-1.12-2.5-2.5s1.12-2.5 2.5-2.5 2.5 1.12 2.5 2.5-1.12 2.5-2.5 2.5z",
 'school': "M5 13.18v4L12 21l7-3.82v-4L12 17l-7-3.82zM12 3L1 9l11 6 9-4.91V17h2V9L12 3z",
 'trophy': "M19 5h-2V3H7v2H5c-1.1 0-2 .9-2 2v1c0 2.55 1.92 4.63 4.39 4.94.63 1.5 1.98 2.63 3.61 2.96V19H7v2h10v-2h-4v-3.1c1.63-.33 2.98-1.46 3.61-2.96C19.08 12.63 21 10.55 21 8V7c0-1.1-.9-2-2-2zM5 8V7h2v3.82C5.84 10.4 5 9.3 5 8zm14 0c0 1.3-.84 2.4-2 2.82V7h2v1z",
 'translate': "M12.87 15.07l-2.54-2.51.03-.03c1.74-1.94 2.98-4.17 3.71-6.53H17V4h-7V2H8v2H1v1.99h11.17C11.5 7.92 10.44 9.75 9 11.35 8.07 10.32 7.3 9.19 6.69 8h-2c.73 1.63 1.73 3.17 2.98 4.56l-5.09 5.02L4 19l5-5 3.11 3.11.76-2.04zM18.5 10h-2L12 22h2l1.12-3h4.75L21 22h2l-4.5-12zm-2.62 7l1.62-4.33L19.12 17h-3.24z",
 'code': "M9.4 16.6L4.8 12l4.6-4.6L8 6l-6 6 6 6 1.4-1.4zm5.2 0l4.6-4.6-4.6-4.6L16 6l6 6-6 6-1.4-1.4z",
 'build': "M22.7 19l-9.1-9.1c.9-2.3.4-5-1.5-6.9-2-2-5-2.4-7.4-1.3L9 6 6 9 1.6 4.7C.4 7.1.9 10.1 2.9 12.1c1.9 1.9 4.6 2.4 6.9 1.5l9.1 9.1c.4.4 1 .4 1.4 0l2.3-2.3c.5-.4.5-1.1.1-1.4z",
 'work': "M20 6h-4V4c0-1.11-.89-2-2-2h-4c-1.11 0-2 .89-2 2v2H4c-1.11 0-1.99.89-1.99 2L2 19c0 1.11.89 2 2 2h16c1.11 0 2-.89 2-2V8c0-1.11-.89-2-2-2zm-6 0h-4V4h4v2z",
 'person': "M12 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm0 2c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z",
 'link': "M3.9 12c0-1.71 1.39-3.1 3.1-3.1h4V7H7c-2.76 0-5 2.24-5 5s2.24 5 5 5h4v-1.9H7c-1.71 0-3.1-1.39-3.1-3.1zM8 13h8v-2H8v2zm9-6h-4v1.9h4c1.71 0 3.1 1.39 3.1 3.1s-1.39 3.1-3.1 3.1h-4V17h4c2.76 0 5-2.24 5-5s-2.24-5-5-5z",
 'contact': "M20 0H4v2h16V0zM4 24h16v-2H4v2zM20 4H4c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm-8 2.75c1.24 0 2.25 1.01 2.25 2.25s-1.01 2.25-2.25 2.25S9.75 10.24 9.75 9 10.76 6.75 12 6.75zM17 17H7v-1.5c0-1.67 3.33-2.5 5-2.5s5 .83 5 2.5V17z",
 'dark': "M12 3c-4.97 0-9 4.03-9 9s4.03 9 9 9 9-4.03 9-9c0-.46-.04-.92-.1-1.36-.98 1.37-2.58 2.26-4.4 2.26-2.98 0-5.4-2.42-5.4-5.4 0-1.81.89-3.42 2.26-4.4-.44-.06-.9-.1-1.36-.1z",
}
def ic(name, slot=None):
    s = f' slot="{slot}"' if slot else ''
    return f'<md-icon{s} aria-hidden="true"><svg viewBox="0 0 24 24"><path d="{I[name]}"/></svg></md-icon>'

e = html.escape
NAME = "Hrachya Babujyan"
ROLE = "Staff Data Scientist"
PHONE = "+374 91 106 446"; PHONE_HREF = "tel:+37491106446"
EMAIL = "babujyan.hrach@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/hrach-babujyan-737682136/"
ABOUT = [
 "Staff Data Scientist with 8 years of taking machine learning from research to production. At 2K I develop graph neural networks that detect coordinated fraud rings, and I build the fraud-alerting pipeline behind them.",
 "Before that, at Apple, I worked on search safety for the App Store and Apple TV, training on-device and large-scale LLMs with reinforcement learning from human feedback (RLHF), IFT and SFT, and building agentic LLM-as-judge evaluation for them. At PicsArt I adapted LoRA fine-tuning for diffusion models, cutting storage by over 70% and making the AI Avatars product viable at scale.",
 "I also design experiments and causal analyses to measure model impact. I enjoy research, both in my ML work and in physics, where I am working on my PhD.",
]
JOBS = [
 ("twok", "Staff Data Scientist, Anti-Fraud", True, "2K Games (NBA 2K)", "Aug 2026 – Present · Remote", [
   "Develop graph neural networks (GNNs) that detect coordinated fraud rings across NBA 2K accounts.",
   "Build the production fraud-alerting pipeline on Databricks, Snowflake and MLflow.",
   "Build large-scale anomaly detection with statistical methods written in pure SQL for speed."]),
 ("levi", "Staff Data Scientist", True, "Levi Strauss & Co.", "Oct 2025 – Aug 2026 · Remote", [
   "Built a causal inference framework that measures the lift of each holiday campaign and steers budget to the highest-ROI promotions.",
   "Engineered holiday-promotion features for demand forecasting, cutting peak-season stockouts by 15%.",
   "Deployed a real-time GCP pipeline (Docker) that feeds a Looker dashboard flagging low-stock anomalies."]),
 ("apple", "Senior Data Scientist", True, "Apple", "Jan 2024 – Oct 2025 · Remote", [
   "Developed on-device and large-scale LLMs for search safety across the App Store and Apple TV.",
   "Led agentic LLM-as-judge workflows that evaluate and debug model behaviour and data quality, improving alignment and reducing hallucinations in safety-critical use cases.",
   "Adapted LLMs to production use cases with reinforcement learning from human feedback (RLHF), instruction fine-tuning (IFT) and supervised fine-tuning (SFT).",
   "Cut model size and inference latency with quantization and knowledge distillation.",
   "Built Daft and Ray pipelines that process multi-terabyte datasets, working with product, data and research teams worldwide."]),
 ("picsart", "Machine Learning Scientist", False, "PicsArt", "Jul 2022 – Nov 2023 · Yerevan", [
   "Adapted LoRA fine-tuning for diffusion models, building on DreamBooth and other personalization methods; it cut storage by over 70% and made the “AI Avatars” product viable at scale.",
   "Shipped segmentation and visual-effects models that reach millions of PicsArt users.",
   "Benchmarked diffusion and segmentation models at scale to decide which ones went to production."]),
 ("dataart", "ML Engineer, Python Developer", False, "DataArt", "Jul 2020 – Jun 2022 · Remote", [
   "Built computer vision, NLP and multimodal models that analyze images and text together.",
   "Built speech-to-text and named-entity recognition (NER) models that add transcripts and tags to videos."]),
 ("moneylion", "Machine Learning Engineer", False, "MoneyLion (formerly HiLearn)", "Sep 2018 – Jun 2020 · Remote", [
   "Developed statistical and ML models for high-frequency trading.",
   "Applied ML to risk assessment and asset allocation; joined MoneyLion when it acquired HiLearn."]),
]
SKILLS = ["Agentic evaluation of large language models (LLM-as-judge)", "LLM fine-tuning and alignment: instruction tuning (IFT), supervised fine-tuning (SFT), reinforcement learning from human feedback (RLHF)", "Experiment design and causal inference",
          "Graph neural networks", "Model compression (quantization, distillation)", "Diffusion models, computer vision, NLP, retrieval-augmented generation (RAG)", "Time-series forecasting"]
TOOLS = ["Python","SQL","PyTorch","TensorFlow","LangChain","Ray","Daft","PySpark","Databricks","Snowflake","MLflow","FastAPI","Docker","PostgreSQL","Qdrant","AWS","GCP","Azure ML"]
AWARDS = [("silver","2nd","Second prize, MAA Putnam"),("silver","Ag","Silver medal, IZhO (Physics)"),("bronze","Br","Bronze medal, IPhO (Physics)")]
EDU = [("PhD candidate","Physics of Beams and Accelerator Technology","CANDLE SRI · 2022 – Present"),
       ("MSc","Theoretical Physics","Yerevan State University · 2020 – 2022"),
       ("BSc","Physics","Yerevan State University · 2016 – 2020")]

def card(icon, title, body, cls="card", extra=""):
    return (f'<section class="{cls}"{extra}><md-elevation></md-elevation>'
            f'<h2 class="card-title md-typescale-title-large">{ic(icon)}{e(title)}</h2>{body}</section>')

jobs_html = []
for i,(logo,title,contract,company,dates,bullets) in enumerate(JOBS):
    if i: jobs_html.append('<md-divider></md-divider>')
    badge = ''
    kind = ' · Contract via Grid Dynamics' if contract else ''
    lis = ''.join(f'<li>{e(b)}</li>' for b in bullets)
    jobs_html.append(f'''<article class="job"><img src="assets/logos/{logo}.svg" alt="{e(company)} logo" width="48" height="48">
<div><div class="job-head"><h3 class="md-typescale-title-medium">{e(title)}{badge}</h3><span class="dates md-typescale-label-medium">{e(dates)}</span></div>
<div class="company md-typescale-label-large">{e(company)}<span class="kind">{kind}</span></div><ul class="md-typescale-body-medium">{lis}</ul></div></article>''')

contact_rows = f'''<div class="rows md-typescale-body-medium">
<div class="row">{ic('phone')}<a href="{PHONE_HREF}">{e(PHONE)}</a></div>
<div class="row">{ic('mail')}<a href="mailto:{EMAIL}">{e(EMAIL)}</a></div>
<div class="row">{ic('place')}<span>Yerevan, Armenia (remote)</span></div>
<div class="row">{ic('link')}<a href="{LINKEDIN}">LinkedIn profile</a></div></div>'''

side = ''.join([
 card('contact','Contact', contact_rows, extra=' data-k="contact"').replace('class="card"','class="card contact-card"',1),
 card('code','Skills', '<ul class="list md-typescale-body-medium">'+''.join(f'<li>{e(s)}</li>' for s in SKILLS)+'</ul>'),
 card('build','Tools', '<div class="chips">'+''.join(f'<span class="chip md-typescale-label-large">{e(t)}</span>' for t in TOOLS)+'</div>'),
 card('translate','Languages', '<p class="md-typescale-body-medium">English, Russian and Armenian, all fluent</p>'),
 card('trophy','Awards', '<div class="rows md-typescale-body-medium">'+''.join(f'<div class="award"><span class="medal {c}" aria-hidden="true">{m}</span><span>{e(t)}</span></div>' for c,m,t in AWARDS)+'</div>'),
])
main = ''.join([
 card('person','Summary', '<div class="about md-typescale-body-large">'+''.join(f'<p>{e(p)}</p>' for p in ABOUT)+'</div>'),
 card('work','Work experience', ''.join(jobs_html)),
 card('school','Education', '<div class="edu-grid">'+''.join(f'<div class="edu"><div class="degree md-typescale-title-small">{e(a)}</div><div class="md-typescale-body-medium">{e(b)}</div><div class="where md-typescale-label-medium">{e(c)}</div></div>' for a,b,c in EDU)+'</div>', cls="card filled"),
])

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{NAME} · CV</title>
<meta name="claude:search" content="A one-page CV for a staff data scientist, laid out as a Material Design 3 web page. It shows a purple header with name and role, a sidebar with contact details, skills, tool chips, languages and awards, and a main column with an about section, six jobs with company logos, and education cards. Also called a resume or curriculum vitae.">
<meta name="description" content="{NAME}, {ROLE}. CV and contact details.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='32' cy='32' r='32' fill='%2330628c'/%3E%3Ctext x='32' y='41' text-anchor='middle' font-family='Arial' font-size='26' fill='white'%3EHB%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="assets/typescale.css?v={ver('typescale.css')}">
<link rel="stylesheet" href="assets/styles.css?v={ver('styles.css')}">
<script type="module" src="assets/md.js?v={ver('md.js')}"></script>
<script defer src="assets/egg.js?v={ver('egg.js')}"></script>
</head>
<body>
<main class="page">
<header class="hero">
{SCENE}  <img class="avatar" src="assets/photo.jpg" width="480" height="480" alt="Portrait of Hrachya Babujyan">
  <div>
    <h1 class="md-typescale-display-small">{NAME}</h1>
    <p class="role md-typescale-title-large">{e(ROLE)}</p>
  </div>
  <div>
    <div class="actions">
      <md-filled-button href="Hrachya-Babujyan-CV.pdf" target="_blank">{ic('download','icon')}Download PDF</md-filled-button>
      <md-outlined-button href="mailto:{EMAIL}">{ic('mail','icon')}Email</md-outlined-button>
      <md-outlined-button href="{LINKEDIN}" target="_blank">{ic('link','icon')}LinkedIn</md-outlined-button>
    </div>
    <div class="hero-contact md-typescale-body-medium">
      <span>{ic('phone')}{e(PHONE)}</span><span>{ic('mail')}<a href="mailto:{EMAIL}">{e(EMAIL)}</a></span>
      <span>{ic('place')}Yerevan, Armenia (remote)</span><span>{ic('link')}<a href="{LINKEDIN}">linkedin.com/in/hrach-babujyan-737682136</a></span>
    </div>
  </div>
  <md-icon-button id="theme-toggle" class="theme-toggle" aria-label="Switch light or dark theme">{ic('dark')}</md-icon-button>
</header>
<div class="layout">
  <div class="main">{main}</div>
  <aside class="side">{side}</aside>
</div>
<footer class="md-typescale-body-small"><button class="flake" type="button" aria-label="Let it snow">❄</button> Built with <a href="https://github.com/material-components/material-web">Material Web</a> and Material Design 3.</footer>
</main>
</body>
</html>
'''
mat = (page.replace('href="assets/', 'href="../assets/').replace('src="assets/', 'src="../assets/')
          .replace('href="Hrachya-Babujyan-CV.pdf"', 'href="../Hrachya-Babujyan-CV.pdf"'))
pathlib.Path('docs/material').mkdir(exist_ok=True)
pathlib.Path('docs/material/index.html').write_text(mat)
print('ok', len(page))
