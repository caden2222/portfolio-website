"""Build the static portfolio from its project content."""
import json
import shutil
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
data = json.loads((ROOT / 'content.json').read_text(encoding='utf-8'))
e = escape

cards = []
for project in data['projects']:
    slug = e(project['slug'])
    stack = ''.join(f'<li>{e(item)}</li>' for item in project['stack'])
    source = f'<a href="{e(project["repository"], quote=True)}">View source ↗</a>' if project.get('repository') else ''
    cards.append(f'''<article class="project" id="project-{slug}">
      <div class="project-number">{e(project['number'])} <span>{e(project['category'])}</span></div>
      <h3>{e(project['title'])}</h3><p>{e(project['short'])}</p>
      <ul class="tags" aria-label="Technologies">{stack}</ul>
      <details><summary>Project details</summary><div class="details"><p><strong>What I worked on.</strong> {e(project['contribution'])}</p><p><strong>Approach.</strong> {e(' '.join(project['approach']))}</p><p><strong>Limitations.</strong> {e(project['limitation'])}</p>{source}</div></details>
    </article>''')

html = f'''<!doctype html>
<html lang="en-SG"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Caden Toh | Portfolio</title><meta name="description" content="Caden Toh's software, AI and data projects."><meta name="theme-color" content="#f8f8f5"><link rel="icon" href="data:,"><link rel="stylesheet" href="portfolio-grades-20261208.css"></head>
<body><a class="skip-link" href="#main-content">Skip to content</a>
<header class="site-header"><nav class="wrap nav" aria-label="Main navigation"><a class="brand" href="#home">Caden Toh<span>.</span></a><div class="nav-links"><a href="#projects">Projects</a><a href="#about">About</a><a href="#experience">Experience</a><a href="#contact">Contact</a></div></nav></header>
<main id="main-content"><section class="hero wrap" id="home"><div><p class="eyebrow">APPLIED AI &amp; ANALYTICS · SINGAPORE</p><h1>Hi, I’m Caden.<br><span>I build and learn.</span></h1><p class="intro">I’m an Applied AI &amp; Analytics student at Singapore Polytechnic, interested in machine learning, backend development and building practical AI applications.</p><div class="actions"><a class="button" href="#projects">Explore my work <span>↘</span></a><a class="text-link" href="{e(data['github'], quote=True)}">GitHub ↗</a></div></div><div class="hero-photo"><img src="assets/images/profile.jpeg" alt="Caden Toh" width="708" height="961"></div></section>
<section class="section wrap" id="projects"><div class="section-head"><div><p class="eyebrow">SELECTED WORK / 01</p><h2>Projects</h2></div><p>A selection of software, AI and data work.</p></div><div class="project-grid">{''.join(cards)}</div></section>
<section class="section wrap about" id="about"><div><p class="eyebrow">A LITTLE ABOUT ME / 02</p><h2>Curious by nature.<br>Practical by choice.</h2></div><div><p>I study Applied AI &amp; Analytics at Singapore Polytechnic. I enjoy working across the AI workflow, from data preparation and model training to evaluation, alongside building backend applications with APIs and databases. I’m particularly interested in intelligent automation and real-world applications of machine learning.</p><p>Outside the classroom, I’m Vice Captain of SP Lifesavers, where I support training and work with fellow members.</p><p class="skills"><strong>Tools &amp; skills</strong><br>Python · scikit-learn · TensorFlow / Keras · JavaScript · Node.js / Express · SQL / MySQL · GitHub</p></div></section>
<section class="section wrap" id="experience"><div class="section-head"><div><p class="eyebrow">BACKGROUND / 03</p><h2>Experience &amp; education</h2></div></div><div class="experience-grid"><article><p class="eyebrow">EDUCATION</p><h3>Singapore Polytechnic</h3><p>Diploma in Applied AI &amp; Analytics<br>GPA 3.91</p><details class="grades"><summary>View academic results</summary><div class="grades-content"><p>Cumulative GPA: <strong>3.91</strong> · As of Year 2 Semester 1</p><details class="semester"><summary>Year 2 · Semester 1 <span>GPA 3.96</span></summary><p class="year">2026/2027</p><table><thead><tr><th scope="col">Module</th><th scope="col">Grade</th></tr></thead><tbody><tr><td>Digital Communication for Impact</td><td>A</td></tr><tr><td>Personal Branding and Career Agility</td><td>A</td></tr><tr><td>Persuasive Communication with Data Storytelling</td><td>B+</td></tr><tr><td>Basic Investment: Technical Analysis</td><td>DIST</td></tr><tr><td>Financial Education 2</td><td>P</td></tr><tr><td>Financial Education 3</td><td>P</td></tr><tr><td>Data Engineering</td><td>A</td></tr><tr><td>Deep Learning</td><td>DIST</td></tr><tr><td>Data Structures and Algorithms (AI)</td><td>DIST</td></tr></tbody></table></details><details class="semester"><summary>Year 1 · Semester 2 <span>GPA 3.84</span></summary><p class="year">2025/2026</p><table><thead><tr><th scope="col">Module</th><th scope="col">Grade</th></tr></thead><tbody><tr><td>Effective Writing for the Workplace</td><td>A</td></tr><tr><td>Data Fluency</td><td>A</td></tr><tr><td>Building Generative AI-Powered Chatbots</td><td>B</td></tr><tr><td>Statistics for Data Science</td><td>DIST</td></tr><tr><td>Back-End Web Development</td><td>DIST</td></tr><tr><td>Programming for Data Analytics</td><td>A</td></tr><tr><td>AI and Machine Learning</td><td>DIST</td></tr></tbody></table></details><details class="semester"><summary>Year 1 · Semester 1 <span>GPA 3.94</span></summary><p class="year">2025/2026</p><table><thead><tr><th scope="col">Module</th><th scope="col">Grade</th></tr></thead><tbody><tr><td>Thinking Critically About the UN SDGs</td><td>A</td></tr><tr><td>Collaboration in the Digital Age</td><td>A</td></tr><tr><td>Artificial Intelligence &amp; Its Impact</td><td>B</td></tr><tr><td>Problem Solving with Creative and Computational Thinking</td><td>B+</td></tr><tr><td>Mathematics</td><td>DIST</td></tr><tr><td>Financial Education 1</td><td>P</td></tr><tr><td>Front-End Web Development</td><td>A</td></tr><tr><td>Fundamentals of Programming</td><td>A</td></tr><tr><td>Fundamentals of Computing</td><td>DIST</td></tr></tbody></table></details><p class="grade-key">DIST = Distinction · P = Pass</p></div></details></article><article><p class="eyebrow">LEADERSHIP</p><h3>SP Lifesavers</h3><p>Vice Captain · Training and team coordination<br>National Lifesaving Championship gold medallist</p></article><article><p class="eyebrow">WORK</p><h3>Customer &amp; team experience</h3><p>Kitchen Crew, OGOG<br>Retail Assistant, Bee Cheng Hiang</p></article></div></section>
<section class="contact wrap" id="contact"><div><p class="eyebrow">GET IN TOUCH / 04</p><h2>Let’s connect.</h2><p>Interested in working together? I’d be glad to hear from you.</p><a class="contact-email" href="mailto:{e(data['email'])}">{e(data['email'])} ↗</a></div><div class="contact-links"><a href="{e(data['github'], quote=True)}">GitHub ↗</a><a href="{e(data['linkedin'], quote=True)}">LinkedIn ↗</a><a id="resume" href="mailto:{e(data['email'])}?subject=Resume%20request">Request resume ↗</a></div></section></main><footer class="wrap footer"><span>© Caden Toh</span><a href="#home">Back to top ↑</a></footer></body></html>'''
(ROOT / 'index.html').write_text(html, encoding='utf-8')

def redirect(target):
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="refresh" content="0;url={target}"><title>Caden Toh — Portfolio</title></head><body><a href="{target}">Continue to Caden’s portfolio</a></body></html>'

for project in data['projects']:
    (ROOT / 'projects' / f"{project['slug']}.html").write_text(redirect(f"../index.html#project-{project['slug']}"), encoding='utf-8')
for slug in ['cnn', 'chatbot', 'prudential', 'vae']:
    (ROOT / 'projects' / f'{slug}.html').write_text(redirect('../index.html#projects'), encoding='utf-8')
for name, target in [('resume.html', 'index.html#resume'), ('motion-study.html', 'index.html#home')]:
    (ROOT / name).write_text(redirect(target), encoding='utf-8')
dist = ROOT / 'dist'
if dist.exists(): shutil.rmtree(dist)
dist.mkdir()
for name in ['index.html', 'resume.html', 'motion-study.html', 'portfolio-grades-20261208.css']:
    shutil.copy2(ROOT / name, dist / name)
shutil.copytree(ROOT / 'projects', dist / 'projects')
(dist / 'assets' / 'images').mkdir(parents=True)
shutil.copy2(ROOT / 'assets' / 'images' / 'profile.jpeg', dist / 'assets' / 'images' / 'profile.jpeg')
(dist / '.nojekyll').touch()
print('Built static portfolio in dist/.')
