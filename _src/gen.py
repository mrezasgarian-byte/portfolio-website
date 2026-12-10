import os, shutil, sys, html
sys.path.insert(0,'/tmp/site_src')
from data import P
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
OUT="/tmp/site"
shutil.rmtree(OUT,ignore_errors=True)
os.makedirs(OUT+"/img"); os.makedirs(OUT+"/projekte"); os.makedirs(OUT+"/en/projects"); os.makedirs(OUT+"/cv"); os.makedirs(OUT+"/assets")
DOMAIN="mohammadreza-asgarian.de"
EMAIL="mohammadreza.asgarian@stud.th-owl.de"
BEH="https://www.behance.net/mohamadasgaria2"

# images
def load(src):
    im=Image.open(src)
    if im.mode in ("RGBA","LA","P"):
        im=im.convert("RGBA"); bg=Image.new("RGB",im.size,"white"); bg.paste(im,mask=im.split()[3]); return bg
    return im.convert("RGB")
for p in P:
    d=f"{OUT}/img/{p['slug']}"; os.makedirs(d)
    p['files']=[]
    for i,src in enumerate(p['imgs'],1):
        im=load(src); im.thumbnail((2400,2400),Image.LANCZOS)
        fn=f"{i:02d}.jpg"; im.save(f"{d}/{fn}",quality=84,optimize=True,progressive=True)
        p['files'].append((fn,im.size))
    c=load(p.get('cover_src') or p['imgs'][p.get('cover',0)])
    from PIL import ImageOps
    ImageOps.fit(c,(900,675),Image.LANCZOS).save(f"{d}/cover.jpg",quality=82,optimize=True,progressive=True)
shutil.copy("/tmp/cvbuild/photo.png",f"{OUT}/img/portrait.png")

CSS=r"""
:root{--ink:#161616;--mute:#6b6b6b;--line:#e6e6e6;--acc:#1f3b4d}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;color:var(--ink);background:#fff;line-height:1.6;font-size:17px}
a{color:inherit}
header{display:flex;justify-content:space-between;align-items:center;padding:22px 5vw;border-bottom:1px solid var(--line);position:sticky;top:0;background:rgba(255,255,255,.96);z-index:5}
.brand{font-weight:700;letter-spacing:.06em;text-transform:uppercase;text-decoration:none;font-size:15px}
nav a{margin-left:22px;text-decoration:none;font-size:14px;color:var(--mute)}nav a:hover{color:var(--ink)}
.wrap{max-width:1280px;margin:0 auto;padding:0 5vw}
.hero{padding:9vh 0 6vh;max-width:820px}
.hero h1{font-size:clamp(28px,4vw,44px);line-height:1.2;margin:0 0 18px;font-weight:600}
.hero p{color:var(--mute);margin:0}
h2.sec{font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--mute);font-weight:600;margin:56px 0 18px;border-top:1px solid var(--line);padding-top:22px}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:28px}
@media(max-width:900px){.grid{grid-template-columns:repeat(2,1fr)}}@media(max-width:560px){.grid{grid-template-columns:1fr}nav a{margin-left:12px}}
.card{text-decoration:none;display:block}
.card img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block;background:#f2f2f2;transition:opacity .2s}
.card:hover img{opacity:.85}
.card h3{font-size:17px;margin:12px 0 2px;font-weight:600}.card span{font-size:14px;color:var(--mute)}
.about{display:grid;grid-template-columns:200px 1fr;gap:40px;align-items:start;padding-bottom:20px}
.about img{width:200px;height:auto;border-radius:4px}
@media(max-width:700px){.about{grid-template-columns:1fr}}
.btn{display:inline-block;border:1px solid var(--ink);padding:9px 16px;text-decoration:none;font-size:14px;margin:6px 8px 0 0}
.btn:hover{background:var(--ink);color:#fff}
.proj-head{padding:7vh 0 4vh;display:grid;grid-template-columns:1.3fr 1fr;gap:48px}
@media(max-width:800px){.proj-head{grid-template-columns:1fr}}
.proj-head h1{font-size:clamp(28px,3.6vw,40px);margin:0 0 6px;line-height:1.2}
.meta{color:var(--mute);font-size:15px;margin:0 0 20px}
.facts{font-size:15px}.facts dt{font-weight:600;margin-top:12px}.facts dd{margin:2px 0 0;color:#333}
.gallery img{width:auto;max-width:100%;height:auto;display:block;margin:0 auto 22px}
.back{display:inline-block;margin:10px 0 60px;font-size:14px;color:var(--mute)}
footer{border-top:1px solid var(--line);padding:28px 5vw;color:var(--mute);font-size:13px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;margin-top:60px}
footer a{color:var(--mute);margin-left:14px}
.legal{max-width:760px;padding:6vh 0}
"""
open(f"{OUT}/assets/style.css","w").write(CSS)

T={
"de":dict(work="Arbeiten",about="Über mich",contact="Kontakt",other="EN",
  hero="Architekturvisualisierung und Architektur – fotorealistische Bilder, die Entwürfe verständlich und überzeugend machen.",
  sub="Mohammadreza Asgarian · Architekturvisualisierer und Architekturdesigner in Detmold. Über 150 Visualisierungen für niederländische Wohnungsbauprojekte, Technical Director bei DreamVisuals Studio, Master Integrated Design an der TH OWL.",
  cats=[("viz","Visualisierung"),("arch","Architektur & Wettbewerbe"),("study","Masterstudium TH OWL"),("product","Produktvisualisierung"),("personal","Freie Arbeiten")],
  bio="Ich verbinde ein Architekturstudium mit über fünf Jahren Praxis in der fotorealistischen Visualisierung. Bei DreamVisuals Studio war ich als ArchViz Artist und Technical Director für Bildqualität, Workflows und Teamentwicklung verantwortlich – mit über 150 Visualisierungen für mehr als 30 Projekte in den Niederlanden und über 3.000 Produktrenderings. Zuvor habe ich an realisierten Bauten und Wettbewerben im Iran mitgearbeitet, darunter ein mit dem 1. Preis des National Architect Award 2024 ausgezeichnetes Seniorenwohnheim. Derzeit studiere ich Integrated Design (M.Eng.) an der TH OWL mit Schwerpunkt Computational Design und Holzbau.",
  open="Offen für Festanstellungen in Architekturvisualisierung und Architektur.",
  cv1="Lebenslauf · Visualisierung (PDF)",cv2="Lebenslauf · Architektur (PDF)",
  ctext="Ich freue mich über Ihre Nachricht.",
  role="Meine Rolle",tools="Werkzeuge",credits="Credits",year="Jahr",back="← Alle Arbeiten",
  imp="Impressum",ds="Datenschutz",home="/",proj="/projekte/",lang_attr="de"),
"en":dict(work="Work",about="About",contact="Contact",other="DE",
  hero="Architectural visualization and architecture – photorealistic images that make designs clear and convincing.",
  sub="Mohammadreza Asgarian · architectural visualization artist and architectural designer based in Detmold, Germany. 150+ visualizations for Dutch housing projects, Technical Director at DreamVisuals Studio, M.Eng. Integrated Design at TH OWL.",
  cats=[("viz","Visualization"),("arch","Architecture & Competitions"),("study","Master's studies, TH OWL"),("product","Product visualization"),("personal","Personal work")],
  bio="I combine a degree in architecture with more than five years of photorealistic visualization practice. At DreamVisuals Studio I worked as ArchViz artist and Technical Director, responsible for image quality, workflows and team development, delivering 150+ visualizations for 30+ projects in the Netherlands and 3,000+ product renders. Before that I worked on built projects and competitions in Iran, including an elderly care house that won first prize at the National Architect Award 2024. I am currently studying Integrated Design (M.Eng.) at TH OWL, focusing on computational design and timber construction.",
  open="Open to full-time roles in architectural visualization and architecture.",
  cv1="CV · Visualization (PDF, German)",cv2="CV · Architecture (PDF, German)",
  ctext="I look forward to hearing from you.",
  role="My role",tools="Tools",credits="Credits",year="Year",back="← All work",
  imp="Impressum",ds="Privacy",home="/en/",proj="/en/projects/",lang_attr="en"),
}
def page(lang,title,body,alt_url,desc=""):
    t=T[lang]
    return f"""<!DOCTYPE html><html lang="{t['lang_attr']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc or t['sub'])}">
<link rel="stylesheet" href="/assets/style.css?v=4"><link rel="alternate" hreflang="{'en' if lang=='de' else 'de'}" href="{alt_url}"></head><body>
<header><a class="brand" href="{t['home']}">Mohammadreza Asgarian</a><nav><a href="{t['home']}#work">{t['work']}</a><a href="{t['home']}#about">{t['about']}</a><a href="{t['home']}#contact">{t['contact']}</a><a href="{alt_url}" lang="{'en' if lang=='de' else 'de'}">{t['other']}</a></nav></header>
{body}
<footer><span>© 2026 Mohammadreza Asgarian</span><span><a href="/impressum.html">{t['imp']}</a><a href="/datenschutz.html">{t['ds']}</a></span></footer></body></html>"""

for lang in ("de","en"):
    t=T[lang]; L=lambda p,k: p[f"{lang}_{k}"]
    secs=""
    for cat,label in t['cats']:
        cards="".join(f'<a class="card" href="{t["proj"]}{p["slug"]}.html"><img src="/img/{p["slug"]}/cover.jpg" alt="{html.escape(L(p,"title"))}" loading="lazy"><h3>{html.escape(L(p,"title"))}</h3><span>{html.escape(L(p,"type"))}</span></a>' for p in P if p['cat']==cat)
        secs+=f'<h2 class="sec">{label}</h2><div class="grid">{cards}</div>'
    body=f"""<main class="wrap"><section class="hero"><h1>{t['hero']}</h1><p>{t['sub']}</p></section>
<section id="work">{secs}</section>
<section id="about"><h2 class="sec">{t['about']}</h2><div class="about"><img src="/img/portrait.png" alt="Mohammadreza Asgarian"><div><p>{t['bio']}</p><p><strong>{t['open']}</strong></p>
<a class="btn" href="/cv/Lebenslauf_Mohammadreza_Asgarian_3D-Visualisierung.pdf">{t['cv1']}</a><a class="btn" href="/cv/Lebenslauf_Mohammadreza_Asgarian_Architektur.pdf">{t['cv2']}</a></div></div></section>
<section id="contact"><h2 class="sec">{t['contact']}</h2><p>{t['ctext']}</p><p><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="{BEH}" rel="me">Behance</a> · Detmold, Germany</p></section></main>"""
    alt="/en/" if lang=="de" else "/"
    path=f"{OUT}/index.html" if lang=="de" else f"{OUT}/en/index.html"
    if lang=="en": os.makedirs(f"{OUT}/en",exist_ok=True)
    open(path,"w").write(page(lang,f"Mohammadreza Asgarian – {'Architekturvisualisierung & Architektur' if lang=='de' else 'Architectural Visualization & Architecture'}",body,alt))
    for p in P:
        facts=""
        if p['year']: facts+=f"<dt>{t['year']}</dt><dd>{p['year']}</dd>"
        if L(p,'role'): facts+=f"<dt>{t['role']}</dt><dd>{html.escape(L(p,'role'))}</dd>"
        facts+=f"<dt>{t['tools']}</dt><dd>{html.escape(p['tools'])}</dd>"
        if p['credits']: facts+=f"<dt>{t['credits']}</dt><dd>{html.escape(p['credits'])}</dd>"
        gal="".join(f'<img src="/img/{p["slug"]}/{fn}" width="{w}" height="{h}" alt="{html.escape(L(p,"title"))} {i+1}" loading="{"eager" if i==0 else "lazy"}">' for i,(fn,(w,h)) in enumerate(p['files']))
        body=f"""<main class="wrap"><section class="proj-head"><div><h1>{html.escape(L(p,'title'))}</h1><p class="meta">{html.escape(L(p,'type'))}{(' · '+html.escape(L(p,'place'))) if L(p,'place') else ''}</p><p>{html.escape(L(p,'text'))}</p></div><dl class="facts">{facts}</dl></section>
<section class="gallery">{gal}</section><a class="back" href="{t['home']}#work">{t['back']}</a></main>"""
        alt=(f"/en/projects/{p['slug']}.html" if lang=="de" else f"/projekte/{p['slug']}.html")
        out=(f"{OUT}/projekte/{p['slug']}.html" if lang=="de" else f"{OUT}/en/projects/{p['slug']}.html")
        open(out,"w").write(page(lang,f"{L(p,'title')} – Mohammadreza Asgarian",body,alt,L(p,'text')[:155]))

imp=f"""<main class="wrap legal"><h1>Impressum</h1><p>Angaben gemäß § 5 DDG</p>
<p>Mohammadreza Asgarian<br>Lagesche Straße 6<br>32756 Detmold<br>Deutschland</p>
<p>E-Mail: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p>Verantwortlich für den Inhalt: Mohammadreza Asgarian (Anschrift wie oben)</p>
<p>Die Rechte an den gezeigten Bildern liegen bei den jeweiligen Urhebern bzw. Auftraggebern; Kooperationspartner und Fotografen sind bei den Projekten genannt.</p></main>"""
open(f"{OUT}/impressum.html","w").write(page("de","Impressum – Mohammadreza Asgarian",imp,"/en/"))
ds=f"""<main class="wrap legal"><h1>Datenschutzerklärung</h1>
<h3>Verantwortlicher</h3><p>Mohammadreza Asgarian, Lagesche Straße 6, 32756 Detmold, <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<h3>Hosting</h3><p>Diese Website wird über GitHub Pages (GitHub Inc., 88 Colin P. Kelly Jr. St., San Francisco, CA 94107, USA) bereitgestellt. Beim Aufruf der Seiten verarbeitet GitHub technisch notwendige Daten wie IP-Adresse, Datum und Uhrzeit des Zugriffs und Browserinformationen, um die Website auszuliefern und abzusichern (Art. 6 Abs. 1 lit. f DSGVO). Weitere Informationen: GitHub Privacy Statement.</p>
<h3>Keine Cookies, kein Tracking</h3><p>Diese Website setzt keine Cookies, verwendet keine Analyse- oder Tracking-Werkzeuge und lädt keine externen Schriftarten oder Inhalte.</p>
<h3>Kontakt per E-Mail</h3><p>Wenn Sie mir eine E-Mail schreiben, verarbeite ich Ihre Angaben ausschließlich zur Bearbeitung Ihrer Anfrage (Art. 6 Abs. 1 lit. b bzw. f DSGVO).</p>
<h3>Ihre Rechte</h3><p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Widerspruch sowie Beschwerde bei einer Datenschutzaufsichtsbehörde.</p></main>"""
open(f"{OUT}/datenschutz.html","w").write(page("de","Datenschutz – Mohammadreza Asgarian",ds,"/en/"))
open(f"{OUT}/CNAME","w").write(DOMAIN+"\n")
open(f"{OUT}/robots.txt","w").write("User-agent: *\nAllow: /\n")
open(f"{OUT}/.nojekyll","w").write("")
print("done")
