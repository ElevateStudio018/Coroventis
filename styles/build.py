# Genererar 20 stilvarianter av coroventis.se startsida.
# Innehåll och grafisk profil hämtade från coroventis.se:
#   blå #1c75bc, text #383D41, grå #808891, linje #E1E8EE, yta #f7f8f9
#   Roboto, Roboto Condensed, Caveat (accent). Logotypens romb som motiv.
# Kör: python3 build.py
import pathlib

OUT = pathlib.Path(__file__).parent

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link href="https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;500;700;900'
         '&family=Roboto+Condensed:wght@300;400;700&family=Caveat:wght@700&display=swap" rel="stylesheet">')

BASE = """
:root{--blue:#1c75bc;--ink:#383D41;--grey:#808891;--line:#E1E8EE;--paper:#f7f8f9;--white:#fff}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-text-size-adjust:100%}
body{font-family:Roboto,Arial,Helvetica,sans-serif;color:var(--ink);background:#fff;line-height:1.55}
img{display:block;max-width:100%}
a{color:inherit}
.sv{position:fixed;right:12px;bottom:12px;z-index:99;font:500 11px/1 'Roboto Condensed',sans-serif;
 letter-spacing:.08em;text-transform:uppercase;background:#fff;color:#383D41;border:1px solid #E1E8EE;padding:8px 10px;text-decoration:none}
"""

NAV = ["Home", "CoroFlow", "Measurements in depth", "Clinical Data", "About", "Support", "Contact"]

C = dict(
    h1a="Do you see", h1b="the full picture?",
    epi_h="Diagnosis and treatment of epicardial disease",
    epi_p="Within interventional cardiology we are well equipped to diagnose and treat epicardial coronary disease, using tools such as Angio, FFR, IVUS, OCT, stents and balloons.",
    mic_h="Microcirculation",
    mic_p="We are less effective in understanding and treating disease related to the other 95% of the coronary vasculature – the microcirculation.",
    s1n="30–50%", s1="of patients presenting with angina have no obstructive coronary artery disease at angiography", s1r="1",
    s2n="Up to 30%", s2="of patients continue to have angina despite successful stent implantation", s2r="2",
    need_h="The clinical need",
    need_a="Ability to separate epicardial disease…",
    need_b="…from microvascular dysfunction at the point-of-care, in the cath lab.",
    goal="Provide a complete diagnosis with a tailored patient treatment strategy.",
    cta="See the technical solution: CoroFlow",
    ref1="Panza JA. Myocardial ischemia and the pains of the heart. N Engl J Med. 2002;346:1934–1935. doi:10.1056/NEJMp020047.",
    ref2="Arnold SV, Jang JS, Tang F, Graham G, Cohen DJ, Spertus JA. Prediction of residual angina after percutaneous coronary intervention. Eur Heart J Qual Care Clin Outcomes. 2015;1:23–30.",
    about="Coroventis Research is an independent, privately held company based in Uppsala, Sweden, focused on innovative cardiovascular research tools and product/market development.",
    addr="Coroventis AB<br>Ulls väg 29 A<br>756 51 Uppsala<br>Sweden",
    mail="info@coroventis.com",
    copy="© Coroventis Research AB",
)

LOGO = '<img src="assets/logo.png" alt="Coroventis" width="160" height="30" class="logo">'
LOGO_W = '<img src="assets/logo.png" alt="Coroventis" width="160" height="30" class="logo" style="filter:invert(1) hue-rotate(180deg)">'

def nav(cls="nav"):
    return f'<nav class="{cls}">' + "".join(f'<a href="#">{n}</a>' for n in NAV) + "</nav>"

def refs(cls="refs"):
    return f'<ol class="{cls}"><li id="r1">{C["ref1"]}</li><li id="r2">{C["ref2"]}</li></ol>'

def page(n, title, css, body):
    html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Coroventis – {title}</title>{FONTS}<style>{BASE}{css}</style></head>
<body>{body}<a class="sv" href="index.html">{n:02d} · {title} ↩</a></body></html>"""
    (OUT / f"{n:02d}.html").write_text(html, encoding="utf-8")

S = []
def style(title, note):
    def deco(fn):
        S.append((title, note, fn)); return fn
    return deco

# ---------------------------------------------------------------- 01
@style("Klinisk artikel", "Uppbyggd som en vetenskaplig artikel: abstract, två spalter och numrerade referenser.")
def s01():
    css = """
body{background:var(--paper)}
.wrap{max-width:860px;margin:0 auto;background:#fff;padding:48px 56px;border-left:1px solid var(--line);border-right:1px solid var(--line)}
header{display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid var(--ink);padding-bottom:14px}
.nav{display:flex;gap:16px;flex-wrap:wrap;font:400 13px 'Roboto Condensed'}.nav a{text-decoration:none;color:var(--grey)}
.meta{font:400 12px 'Roboto Condensed';letter-spacing:.06em;text-transform:uppercase;color:var(--blue);margin:36px 0 10px}
h1{font:700 44px/1.08 Roboto;letter-spacing:-.01em;text-transform:none}
.abs{margin:24px 0 32px;padding:18px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line);font-size:15px}
.abs b{font:700 12px 'Roboto Condensed';text-transform:uppercase;letter-spacing:.08em;margin-right:8px}
.cols{columns:2;column-gap:40px;font-size:15px}.cols h2{font:700 16px Roboto;margin:0 0 6px;break-after:avoid}.cols p{margin-bottom:16px}
sup a{color:var(--blue);text-decoration:none;font-weight:700}
figure{margin:32px 0;display:grid;grid-template-columns:1.1fr 1fr;gap:12px}figcaption{grid-column:1/-1;font-size:13px;color:var(--grey)}
figure img{width:100%;height:240px;object-fit:cover}
table{width:100%;border-collapse:collapse;margin:8px 0 28px;font-size:14px}td{padding:10px 0;border-bottom:1px solid var(--line);vertical-align:top}
td:first-child{font:700 22px 'Roboto Condensed';color:var(--blue);width:130px}
.refs{font-size:12px;color:var(--grey);padding-left:18px;border-top:2px solid var(--ink);padding-top:14px;margin-top:28px}
footer{font-size:12px;color:var(--grey);margin-top:28px;display:flex;justify-content:space-between;gap:20px}
@media(max-width:700px){.wrap{padding:28px 16px}.nav{display:none}.cols{columns:1}h1{font-size:32px}figure{grid-template-columns:1fr}}
"""
    body = f"""<div class="wrap"><header>{LOGO}{nav()}</header>
<p class="meta">Clinical problem · Coronary physiology</p>
<h1>{C['h1a']} {C['h1b']}</h1>
<div class="abs"><b>Summary</b>{C['need_a']} {C['need_b']} Goal: {C['goal'].lower()}</div>
<div class="cols"><h2>{C['epi_h']}</h2><p>{C['epi_p']}</p><h2>{C['mic_h']}</h2><p>{C['mic_p']}</p></div>
<figure><img src="assets/angio.jpg" alt="Coronary angiogram"><img src="assets/micro.jpg" alt="Cast of coronary microvasculature">
<figcaption>Fig. 1 – Angiography resolves the epicardial arteries (left). The microvascular bed (right) stays below its resolution.</figcaption></figure>
<table><tr><td>{C['s1n']}</td><td>{C['s1']}<sup><a href="#r1">1</a></sup></td></tr><tr><td>{C['s2n']}</td><td>{C['s2']}<sup><a href="#r2">2</a></sup></td></tr></table>
<p><a href="#" style="color:var(--blue);font-weight:500">{C['cta']} →</a></p>
{refs()}
<footer><span>{C['about']}</span><span style="white-space:nowrap">{C['mail']}</span></footer></div>"""
    return css, body

# ---------------------------------------------------------------- 02
@style("Schweizisk grid", "Strikt 12-kolumnsgrid, stor Roboto Condensed i versaler och blå linjer som bär strukturen.")
def s02():
    css = """
.g{display:grid;grid-template-columns:repeat(12,1fr);gap:0 20px;padding:0 32px}
header{grid-column:1/-1;display:flex;justify-content:space-between;align-items:center;padding:20px 0;border-bottom:4px solid var(--blue)}
.nav{display:flex;gap:18px;font:400 13px 'Roboto Condensed';text-transform:uppercase;letter-spacing:.04em}.nav a{text-decoration:none}
h1{grid-column:1/-1;font:700 clamp(48px,11vw,168px)/.86 'Roboto Condensed';text-transform:uppercase;letter-spacing:-.03em;margin:48px 0 40px}
h1 span{color:var(--blue)}
.lbl{grid-column:span 3;font:700 12px 'Roboto Condensed';text-transform:uppercase;letter-spacing:.1em;padding-top:12px;border-top:1px solid var(--ink)}
.txt{grid-column:span 9;font:300 24px/1.35 Roboto;padding:10px 0 40px;border-top:1px solid var(--ink)}
.n{grid-column:span 6;border-top:1px solid var(--ink);padding:14px 0 40px}
.n b{display:block;font:700 clamp(56px,8vw,120px)/1 'Roboto Condensed';color:var(--blue);letter-spacing:-.02em}
.n p{max-width:36ch;margin-top:10px}
.need{grid-column:1/-1;background:var(--blue);color:#fff;margin:0 -32px;padding:56px 32px;display:grid;grid-template-columns:repeat(12,1fr);gap:20px}
.need h2{grid-column:span 3;font:700 13px 'Roboto Condensed';text-transform:uppercase;letter-spacing:.1em}
.need p{grid-column:span 9;font:300 clamp(26px,3.4vw,44px)/1.15 Roboto}
.need a{grid-column:4/-1;font:700 15px 'Roboto Condensed';text-transform:uppercase;letter-spacing:.06em}
footer{grid-column:1/-1;display:grid;grid-template-columns:repeat(4,1fr);gap:20px;padding:32px 0 60px;font-size:13px}
footer .refs{grid-column:span 2;padding-left:16px;color:var(--grey)}
@media(max-width:760px){.g{padding:0 16px;gap:0}.nav{display:none}.lbl,.txt,.n{grid-column:1/-1}.txt{font-size:19px}.need{margin:0 -16px;padding:40px 16px}.need *{grid-column:1/-1!important}footer{grid-template-columns:1fr}footer .refs{grid-column:auto}}
"""
    body = f"""<div class="g"><header>{LOGO}{nav()}</header>
<h1>{C['h1a']}<br><span>{C['h1b']}</span></h1>
<div class="lbl">Epicardial</div><p class="txt">{C['epi_p']}</p>
<div class="lbl">Microcirculation</div><p class="txt">{C['mic_p']}</p>
<div class="n"><b>{C['s1n']}</b><p>{C['s1']}.<sup>1</sup></p></div>
<div class="n"><b>{C['s2n']}</b><p>{C['s2']}.<sup>2</sup></p></div>
<section class="need"><h2>{C['need_h']}</h2><p>{C['need_a']}<br>{C['need_b']}</p><a href="#">{C['cta']} →</a></section>
<footer><div>{LOGO}</div><div>{C['addr']}<br>{C['mail']}</div>{refs()}</footer></div>"""
    return css, body

# ---------------------------------------------------------------- 03
@style("Angio i mörker", "Angiogrammet inverterat och utfallande över hela ytan, vit typografi på röntgenmörker.")
def s03():
    css = """
body{background:#0d0f11;color:#E1E8EE}
.hero{min-height:100vh;position:relative;display:flex;flex-direction:column;overflow:hidden}
.hero img.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:invert(1) contrast(1.15) brightness(.75);opacity:.65}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#0d0f11 0,rgba(13,15,17,.6) 45%,rgba(13,15,17,0) 80%)}
header,.copy{position:relative;z-index:2}
header{display:flex;justify-content:space-between;align-items:center;padding:24px 40px}
.nav{display:flex;gap:22px;font:400 13px 'Roboto Condensed';letter-spacing:.06em;text-transform:uppercase}.nav a{text-decoration:none;color:#b9c1c8}
.copy{margin-top:auto;padding:0 40px 64px;max-width:760px}
.copy small{font:400 12px 'Roboto Condensed';letter-spacing:.2em;text-transform:uppercase;color:#6fb2e6}
h1{font:300 clamp(44px,7vw,96px)/.98 Roboto;letter-spacing:-.02em;margin:14px 0 24px}h1 b{font-weight:700}
.copy p{font-size:18px;color:#b9c1c8;max-width:52ch}
.band{display:grid;grid-template-columns:1fr 1fr 1fr;border-top:1px solid #23282d}
.band div{padding:40px;border-right:1px solid #23282d}.band div:last-child{border:0}
.band b{display:block;font:700 48px 'Roboto Condensed';color:#fff}.band span{color:#808891;font-size:15px}
.band em{font-style:normal;color:#1c75bc;font:700 12px 'Roboto Condensed';letter-spacing:.15em;text-transform:uppercase;display:block;margin-bottom:14px}
.need{padding:96px 40px;max-width:980px}
.need h2{font:400 12px 'Roboto Condensed';letter-spacing:.2em;text-transform:uppercase;color:#6fb2e6;margin-bottom:24px}
.need p{font:300 clamp(28px,4vw,48px)/1.2 Roboto;color:#fff}.need p+p{color:#808891}
.need a{display:inline-block;margin-top:40px;color:#fff;border-bottom:2px solid #1c75bc;padding-bottom:4px;text-decoration:none;font-weight:500}
footer{padding:40px;border-top:1px solid #23282d;display:flex;gap:40px;font-size:13px;color:#808891;flex-wrap:wrap}.refs{padding-left:16px;max-width:640px}
@media(max-width:760px){header,.copy,.need,footer{padding-left:16px;padding-right:16px}.nav{display:none}.band{grid-template-columns:1fr}.band div{padding:28px 16px;border-right:0;border-bottom:1px solid #23282d}}
"""
    body = f"""<section class="hero"><img class="bg" src="assets/angio.jpg" alt="">
<header>{LOGO_W}{nav()}</header>
<div class="copy"><small>Coronary microcirculation</small><h1>{C['h1a']}<br><b>{C['h1b']}</b></h1><p>{C['mic_p']}</p></div></section>
<div class="band"><div><em>Visible</em><b>5%</b><span>Epicardial arteries – Angio, FFR, IVUS, OCT.</span></div>
<div><em>Unexplained</em><b>{C['s1n']}</b><span>{C['s1']}.<sup>1</sup></span></div>
<div><em>Persistent</em><b>{C['s2n']}</b><span>{C['s2']}.<sup>2</sup></span></div></div>
<section class="need"><h2>{C['need_h']}</h2><p>{C['need_a']}</p><p>{C['need_b']}</p><a href="#">{C['cta']}</a></section>
<footer><div>{C['addr']}<br>{C['mail']}</div>{refs()}</footer>"""
    return css, body

# ---------------------------------------------------------------- 04
@style("Siffrorna först", "Tre tal bär hela sidan. Texten förklarar dem, inget annat konkurrerar.")
def s04():
    css = """
header{display:flex;justify-content:space-between;align-items:center;padding:22px 40px;border-bottom:1px solid var(--line)}
.nav{display:flex;gap:20px;font-size:14px}.nav a{text-decoration:none;color:var(--grey)}
.intro{padding:56px 40px 24px;display:flex;justify-content:space-between;align-items:end;gap:40px;flex-wrap:wrap}
.intro h1{font:500 20px Roboto;max-width:20ch}.intro p{color:var(--grey);max-width:44ch}
.row{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);align-items:end;gap:40px;padding:28px 40px;border-top:1px solid var(--ink)}
.row b{font:700 clamp(96px,19vw,280px)/.8 'Roboto Condensed';letter-spacing:-.04em;color:var(--blue)}
.row b small{font-size:.4em;letter-spacing:0}
.row p{font-size:19px;padding-bottom:12px}.row p sup{color:var(--blue)}
.row:nth-child(even) b{color:var(--ink)}
.need{background:var(--paper);padding:72px 40px;display:grid;grid-template-columns:1fr 1fr;gap:40px}
.need h2{font:700 13px 'Roboto Condensed';letter-spacing:.1em;text-transform:uppercase;color:var(--blue)}
.need p{font-size:24px;line-height:1.3}.need a{color:var(--blue);font-weight:500}
footer{padding:40px;display:flex;gap:48px;flex-wrap:wrap;font-size:13px;color:var(--grey)}.refs{padding-left:16px;flex:1;min-width:260px}
@media(max-width:760px){header,.intro,.row,.need,footer{padding-left:16px;padding-right:16px}.nav{display:none}.row,.need{grid-template-columns:1fr;gap:12px}}
"""
    body = f"""<header>{LOGO}{nav()}</header>
<div class="intro"><h1>{C['h1a']} {C['h1b']}</h1><p>{C['epi_p']}</p></div>
<div class="rows">
<div class="row"><b>95<small>%</small></b><p>of the coronary vasculature is microcirculation – the part we are least able to diagnose and treat.</p></div>
<div class="row"><b>50<small>%</small></b><p>Between 30 and 50% {C['s1']}.<sup>1</sup></p></div>
<div class="row"><b>30<small>%</small></b><p>Up to 30% {C['s2']}.<sup>2</sup></p></div></div>
<section class="need"><h2>{C['need_h']}</h2><div><p>{C['need_a']} {C['need_b']}</p><p style="margin-top:20px;font-size:17px">{C['goal']} <a href="#">{C['cta']} →</a></p></div></section>
<footer><div>{LOGO}<p style="margin-top:12px">{C['addr']}</p></div>{refs()}</footer>"""
    return css, body

# ---------------------------------------------------------------- 05
@style("Redaktionell longread", "Tidskriftsuppslag med anfang, bred spalt och citat i Caveat som marginalanteckning.")
def s05():
    css = """
header{text-align:center;padding:28px 16px 0}.nav{display:flex;justify-content:center;gap:22px;font:400 12px 'Roboto Condensed';letter-spacing:.12em;text-transform:uppercase;padding:18px 0;border-bottom:1px solid var(--line);margin-top:18px;flex-wrap:wrap}.nav a{text-decoration:none}
.lead{max-width:1100px;margin:56px auto 0;padding:0 24px;display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:center}
.kick{font:400 12px 'Roboto Condensed';letter-spacing:.16em;text-transform:uppercase;color:var(--blue)}
h1{font:300 clamp(40px,5.6vw,76px)/1.02 Roboto;letter-spacing:-.02em;margin:14px 0}
.dek{font-size:20px;color:var(--grey)}
.lead img{aspect-ratio:4/5;object-fit:cover;width:100%}
.lead figcaption{font-size:12px;color:var(--grey);margin-top:8px}
article{max-width:660px;margin:72px auto;padding:0 24px;font-size:19px;line-height:1.7;position:relative}
article p{margin-bottom:24px}
article>p:first-of-type::first-letter{float:left;font:700 84px/.78 'Roboto Condensed';color:var(--blue);margin:8px 12px 0 0}
article h2{font:700 14px 'Roboto Condensed';letter-spacing:.12em;text-transform:uppercase;margin:48px 0 14px}
.note{font:700 30px/1.15 Caveat;color:var(--blue);position:absolute;right:-250px;width:210px;transform:rotate(-3deg)}
blockquote{border-left:3px solid var(--blue);padding-left:22px;font:300 28px/1.35 Roboto;margin:40px 0}
.refs{font-size:13px;color:var(--grey);padding-left:18px;line-height:1.5}
footer{border-top:1px solid var(--line);padding:32px 24px;text-align:center;font-size:13px;color:var(--grey)}
@media(max-width:1180px){.note{position:static;width:auto;margin:-8px 0 24px}}
@media(max-width:760px){.lead{grid-template-columns:1fr;gap:24px;margin-top:32px;padding:0 16px}article{padding:0 16px;font-size:17px}}
"""
    body = f"""<header>{LOGO}{nav()}</header>
<section class="lead"><div><p class="kick">The clinical problem</p><h1>{C['h1a']} {C['h1b']}</h1><p class="dek">{C['need_a']} {C['need_b']}</p></div>
<figure><img src="assets/px-7088530.jpg" alt="Physician reviewing images at a workstation"><figcaption>Photo: Pexels</figcaption></figure></section>
<article><p>{C['epi_p']} The tools are mature. The images are sharp. And still, a large share of patients leave the cath lab without an answer.</p>
<p class="note">the other 95% →</p>
<h2>{C['mic_h']}</h2><p>{C['mic_p']}</p>
<blockquote>{C['s1n']} {C['s1']}.<sup>1</sup></blockquote>
<p>And for those who are treated: {C['s2n'].lower()} {C['s2']}.<sup>2</sup></p>
<h2>{C['need_h']}</h2><p>{C['need_a']} {C['need_b']} {C['goal']}</p>
<p><a href="#" style="color:var(--blue)">{C['cta']} →</a></p>{refs()}</article>
<footer>{C['about']}<br>{C['mail']}</footer>"""
    return css, body

# ---------------------------------------------------------------- 06
@style("Romben", "Logotypens blå romb blir systemet: bildmasker, listmarkörer och sektionsbrytare.")
def s06():
    css = """
header{display:flex;justify-content:space-between;align-items:center;padding:22px 40px}
.nav{display:flex;gap:20px;font-size:14px}.nav a{text-decoration:none}
.d{width:10px;height:10px;background:var(--blue);transform:rotate(45deg);display:inline-block;flex:none}
.hero{display:grid;grid-template-columns:1fr 1fr;align-items:center;gap:40px;padding:40px 40px 96px;overflow:hidden}
h1{font:700 clamp(40px,5.4vw,72px)/1.02 Roboto;letter-spacing:-.02em}h1 em{font-style:normal;color:var(--blue)}
.hero p{font-size:18px;color:var(--grey);margin-top:20px;max-width:46ch}
.dia{width:min(88%,460px);aspect-ratio:1;margin:auto;transform:rotate(45deg);overflow:hidden;outline:1px solid var(--line);outline-offset:18px}
.dia img{width:142%;height:142%;max-width:none;object-fit:cover;transform:rotate(-45deg) translate(-15%,0)}
.div{display:flex;align-items:center;gap:16px;padding:0 40px}.div::before,.div::after{content:"";height:1px;background:var(--line);flex:1}
.two{display:grid;grid-template-columns:1fr 1fr;gap:56px;padding:72px 40px}
.two h2{font:700 22px Roboto;margin-bottom:12px;display:flex;gap:14px;align-items:center}
ul.st{list-style:none;padding:40px;display:grid;grid-template-columns:1fr 1fr;gap:40px;background:var(--paper)}
ul.st li{display:flex;gap:18px}ul.st b{font:700 44px/1 'Roboto Condensed';color:var(--blue);display:block;margin-bottom:6px}
.need{padding:88px 40px;text-align:center}.need h2{font:400 13px 'Roboto Condensed';letter-spacing:.14em;text-transform:uppercase;color:var(--blue)}
.need p{font:300 32px/1.25 Roboto;max-width:26ch;margin:18px auto}.need a{display:inline-flex;gap:12px;align-items:center;font-weight:500;color:var(--blue)}
footer{padding:32px 40px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:32px;font-size:13px;color:var(--grey);border-top:1px solid var(--line)}.refs{padding-left:16px;max-width:620px}
@media(max-width:760px){header,.hero,.two,.div,.need,footer{padding-left:16px;padding-right:16px}ul.st{padding:32px 16px}.nav{display:none}.hero,.two,ul.st{grid-template-columns:1fr}.dia{width:70%;margin:40px auto}}
"""
    body = f"""<header>{LOGO}{nav()}</header>
<section class="hero"><div><h1>{C['h1a']}<br><em>{C['h1b']}</em></h1><p>{C['epi_p']}</p></div>
<div class="dia"><img src="assets/micro.jpg" alt="Coronary microvasculature"></div></section>
<div class="div"><span class="d"></span></div>
<section class="two"><div><h2><span class="d"></span>Epicardial disease</h2><p>{C['epi_p']}</p></div><div><h2><span class="d"></span>{C['mic_h']}</h2><p>{C['mic_p']}</p></div></section>
<ul class="st"><li><span class="d" style="margin-top:14px"></span><div><b>{C['s1n']}</b>{C['s1']}.<sup>1</sup></div></li><li><span class="d" style="margin-top:14px"></span><div><b>{C['s2n']}</b>{C['s2']}.<sup>2</sup></div></li></ul>
<section class="need"><h2>{C['need_h']}</h2><p>{C['goal']}</p><a href="#"><span class="d"></span>{C['cta']}</a></section>
<footer><div>{C['addr']}</div>{refs()}</footer>"""
    return css, body

# ---------------------------------------------------------------- 07
@style("Mätkonsol", "Läser som en tryckkonsol i katlab: avläsningar, statusrader och kurvan från FFR-skärmen.")
def s07():
    css = """
body{background:#15181b;color:#cfd6dc;font-family:'Roboto Condensed',sans-serif}
header{display:flex;justify-content:space-between;align-items:center;padding:14px 24px;border-bottom:1px solid #2a3036;font-size:12px;letter-spacing:.1em;text-transform:uppercase}
.nav{display:flex;gap:2px}.nav a{text-decoration:none;padding:6px 10px;background:#1e2226;color:#808891}.nav a:first-child{background:#1c75bc;color:#fff}
.screen{display:grid;grid-template-columns:2fr 1fr;gap:1px;background:#2a3036}
.screen>*{background:#15181b;padding:28px}
.tag{font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:#808891;display:flex;justify-content:space-between}
h1{font:300 clamp(36px,5vw,68px)/1.02 Roboto;color:#fff;margin:22px 0}
.read{display:flex;flex-direction:column;gap:1px;background:#2a3036;padding:0}.read div{background:#15181b;padding:22px 28px;flex:1}
.read b{display:block;font:300 60px/1 'Roboto Condensed';color:#fff;margin:8px 0}.read b.bl{color:#4da3e6}
.read p{font:400 14px Roboto;color:#808891}
.trace{grid-column:1/-1;padding:0}.trace img{width:100%;height:260px;object-fit:cover;object-position:60% 50%;filter:saturate(.8)}
.log{grid-column:1/-1;font:400 15px/1.9 'Roboto Condensed'}.log span{color:#4da3e6;margin-right:16px}
.need{padding:56px 24px;display:grid;grid-template-columns:200px 1fr;gap:24px;border-top:1px solid #2a3036}
.need p{font:300 30px/1.3 Roboto;color:#fff;max-width:30ch}.need a{display:inline-block;margin-top:24px;background:#1c75bc;color:#fff;padding:12px 18px;text-decoration:none;font:700 13px 'Roboto Condensed';letter-spacing:.1em;text-transform:uppercase}
footer{padding:24px;border-top:1px solid #2a3036;font:400 12px/1.6 Roboto;color:#808891;display:flex;gap:40px;flex-wrap:wrap}.refs{padding-left:16px;max-width:680px}
@media(max-width:760px){.screen,.need{grid-template-columns:1fr}.nav{display:none}.screen>*{padding:20px 16px}.need,footer,header{padding-left:16px;padding-right:16px}}
"""
    body = f"""<header>{LOGO_W}{nav()}</header>
<div class="screen"><div><div class="tag"><span>Case review</span><span>Coronary tree · LCA</span></div><h1>{C['h1a']}<br>{C['h1b']}</h1>
<p style="font:400 16px/1.6 Roboto;max-width:52ch">{C['epi_p']}</p></div>
<div class="read"><div><span class="tag">Microcirculation share</span><b class="bl">95%</b><p>of the coronary vasculature.</p></div>
<div><span class="tag">ANOCA [1]</span><b>30–50%</b><p>{C['s1']}.</p></div><div><span class="tag">Residual angina [2]</span><b>≤30%</b><p>{C['s2']}.</p></div></div>
<div class="trace"><img src="assets/ffr.jpg" alt="Pressure tracing from a physiology console"></div>
<div class="log"><span>01</span>Angio · FFR · IVUS · OCT → epicardial: resolved<br><span>02</span>Microvascular function → not assessed<br><span>03</span>Patient leaves with symptoms → unexplained</div></div>
<section class="need"><div class="tag">{C['need_h']}</div><div><p>{C['need_a']} {C['need_b']}</p><a href="#">{C['cta']}</a></div></section>
<footer><div>{C['addr']}</div>{refs()}</footer>"""
    return css, body

# ---------------------------------------------------------------- 08
@style("Ritning", "Teknisk ritning: blått rutnät, måttlinjer och numrerade anvisningar kring angiogrammet.")
def s08():
    css = """
body{background:#fff;background-image:linear-gradient(#e7eef4 1px,transparent 1px),linear-gradient(90deg,#e7eef4 1px,transparent 1px);background-size:24px 24px}
.sheet{max-width:1160px;margin:24px auto;border:2px solid var(--blue);background:rgba(255,255,255,.7)}
header{display:flex;justify-content:space-between;align-items:center;padding:16px 24px;border-bottom:1px solid var(--blue)}
.nav{display:flex;gap:16px;font:400 13px 'Roboto Condensed';text-transform:uppercase;color:var(--blue)}.nav a{text-decoration:none}
.main{display:grid;grid-template-columns:1fr 1fr;border-bottom:1px solid var(--blue)}
.main>div{padding:32px}.main>div+div{border-left:1px solid var(--blue)}
h1{font:700 clamp(34px,4.4vw,58px)/1.02 'Roboto Condensed';text-transform:uppercase;color:var(--ink)}
.dim{display:flex;align-items:center;gap:8px;font:400 12px 'Roboto Condensed';color:var(--blue);margin:22px 0}.dim::before,.dim::after{content:"";flex:1;height:1px;background:var(--blue)}
.fig{position:relative}.fig img{width:100%;filter:grayscale(1) contrast(1.05)}
.pin{position:absolute;width:26px;height:26px;border:1.5px solid var(--blue);border-radius:50%;background:#fff;color:var(--blue);font:700 12px/23px 'Roboto Condensed';text-align:center}
ol.k{list-style:none;counter-reset:k}ol.k li{counter-increment:k;display:grid;grid-template-columns:34px 1fr;gap:8px;padding:12px 0;border-top:1px dashed #9cc3e3}
ol.k li::before{content:counter(k);width:26px;height:26px;border:1.5px solid var(--blue);border-radius:50%;color:var(--blue);font:700 12px/23px 'Roboto Condensed';text-align:center}
ol.k b{display:block;font:700 14px 'Roboto Condensed';text-transform:uppercase}
.tb{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;font:400 12px 'Roboto Condensed'}.tb div{padding:12px 16px;border-right:1px solid var(--blue)}.tb div:last-child{border:0}
.tb small{display:block;color:var(--blue);text-transform:uppercase;letter-spacing:.1em;font-size:10px}
.refs{font-size:12px;color:var(--grey);padding:16px 24px 16px 40px;border-top:1px solid var(--blue)}
@media(max-width:760px){.sheet{margin:0;border-width:0 0 2px}.main{grid-template-columns:1fr}.main>div+div{border-left:0;border-top:1px solid var(--blue)}.main>div{padding:20px 16px}.nav{display:none}.tb{grid-template-columns:1fr 1fr}.tb div{border-bottom:1px solid var(--blue)}}
"""
    body = f"""<div class="sheet"><header>{LOGO}{nav()}</header>
<div class="main"><div><h1>{C['h1a']}<br>{C['h1b']}</h1><div class="dim">100% coronary vasculature</div>
<div style="display:grid;grid-template-columns:1fr 19fr;gap:2px;height:22px"><div style="background:var(--ink)"></div><div style="background:repeating-linear-gradient(90deg,var(--blue) 0 2px,transparent 2px 7px)"></div></div>
<div style="display:flex;justify-content:space-between;font:400 12px 'Roboto Condensed';margin-top:6px"><span>5% epicardial</span><span style="color:var(--blue)">95% microcirculation</span></div>
<ol class="k" style="margin-top:28px"><li><div><b>Epicardial arteries</b>{C['epi_p']}</div></li><li><div><b>Microcirculation</b>{C['mic_p']}</div></li>
<li><div><b>Unexplained angina</b>{C['s1n']} {C['s1']}.<sup>1</sup></div></li><li><div><b>Residual angina</b>{C['s2n']} {C['s2']}.<sup>2</sup></div></li></ol></div>
<div class="fig"><img src="assets/angio.jpg" alt="Coronary angiogram"><span class="pin" style="left:24%;top:20%">1</span><span class="pin" style="left:68%;top:58%">2</span>
<p style="font:400 13px 'Roboto Condensed';margin-top:16px;color:var(--blue)">FIG. A – LEFT CORONARY ARTERY, ANGIOGRAPHIC VIEW. MICROVASCULAR BED NOT RESOLVED.</p>
<div style="margin-top:28px"><b style="font:700 14px 'Roboto Condensed';text-transform:uppercase">{C['need_h']}</b><p style="margin:8px 0 14px">{C['need_a']} {C['need_b']}</p><a href="#" style="color:var(--blue);font-weight:500">{C['cta']} →</a></div></div></div>
<div class="tb"><div><small>Issued by</small>Coroventis Research AB, Uppsala</div><div><small>Sheet</small>Clinical problem</div><div><small>Contact</small>{C['mail']}</div><div><small>Rev</small>A</div></div>
{refs()}</div>"""
    return css, body

# ---------------------------------------------------------------- 09
@style("5 mot 95", "Sidan delad i proportion: en smal kolumn för det vi ser, en bred för det vi missar.")
def s09():
    css = """
body{display:grid;grid-template-columns:5fr 95fr;min-height:100vh}
.l{background:var(--ink);color:#fff;writing-mode:vertical-rl;transform:rotate(180deg);display:flex;align-items:center;justify-content:space-between;padding:24px 0;font:700 13px 'Roboto Condensed';letter-spacing:.14em;text-transform:uppercase;min-width:52px}
.r{min-width:0}
header{display:flex;justify-content:space-between;align-items:center;padding:22px 48px}
.nav{display:flex;gap:20px;font-size:14px}.nav a{text-decoration:none;color:var(--grey)}
.hero{padding:56px 48px;background:var(--blue);color:#fff}
.hero b{font:700 clamp(100px,18vw,240px)/.8 'Roboto Condensed';letter-spacing:-.04em;display:block}
h1{font:300 clamp(30px,3.6vw,48px)/1.1 Roboto;margin-top:24px;max-width:22ch}
.hero p{max-width:56ch;margin-top:18px;opacity:.85;font-size:17px}
.split{display:grid;grid-template-columns:1fr 1fr}.split>div{padding:48px}.split>div+div{background:var(--paper)}
.split h2{font:700 13px 'Roboto Condensed';letter-spacing:.1em;text-transform:uppercase;color:var(--blue);margin-bottom:12px}
.split b{font:700 56px/1 'Roboto Condensed';display:block;margin-bottom:8px}
.need{padding:64px 48px;border-top:1px solid var(--line)}.need p{font:300 30px/1.3 Roboto;max-width:32ch}
.need a{color:var(--blue);font-weight:500;display:inline-block;margin-top:22px}
footer{padding:32px 48px;border-top:1px solid var(--line);display:flex;flex-wrap:wrap;gap:40px;font-size:13px;color:var(--grey)}.refs{padding-left:16px;max-width:620px}
@media(max-width:760px){body{grid-template-columns:28px 1fr}.l{min-width:28px;font-size:10px}header,.hero,.split>div,.need,footer{padding-left:16px;padding-right:16px}.nav{display:none}.split{grid-template-columns:1fr}}
"""
    body = f"""<aside class="l"><span>Epicardial · 5%</span><span>Angio · FFR · IVUS · OCT</span></aside>
<div class="r"><header>{LOGO}{nav()}</header>
<section class="hero"><b>95%</b><h1>{C['h1a']} {C['h1b']}</h1><p>{C['mic_p']}</p></section>
<section class="split"><div><h2>No obstruction found</h2><b>{C['s1n']}</b><p>{C['s1']}.<sup>1</sup></p></div><div><h2>Symptoms remain</h2><b>{C['s2n']}</b><p>{C['s2']}.<sup>2</sup></p></div></section>
<section class="need"><p>{C['need_a']} {C['need_b']}</p><a href="#">{C['cta']} →</a></section>
<footer><div>{LOGO}<p style="margin-top:10px">{C['addr']}</p></div>{refs()}</footer></div>"""
    return css, body

# ---------------------------------------------------------------- 10
@style("Fotoled", "Ett dokumentärt foto från operationssalen bär sidan; texten hålls kort och lugn.")
def s10():
    css = """
header{position:absolute;top:0;left:0;right:0;display:flex;justify-content:space-between;align-items:center;padding:24px 40px;z-index:2;color:#fff}
.nav{display:flex;gap:22px;font-size:14px}.nav a{text-decoration:none}
.hero{height:92vh;min-height:560px;position:relative;color:#fff}
.hero img{width:100%;height:100%;object-fit:cover}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(20,25,30,.78),rgba(20,25,30,.1) 60%)}
.hero div{position:absolute;left:40px;bottom:56px;z-index:2;max-width:720px}
h1{font:700 clamp(40px,6vw,82px)/1 Roboto;letter-spacing:-.02em}
.hero p{font-size:19px;margin-top:16px;opacity:.9;max-width:48ch}
.cap{position:absolute;right:40px;bottom:24px;z-index:2;font-size:11px;opacity:.7}
.body{max-width:1100px;margin:0 auto;padding:88px 40px;display:grid;grid-template-columns:1fr 1fr;gap:72px}
.body h2{font:700 24px Roboto;margin-bottom:12px}.body p{font-size:17px}
.st{display:flex;gap:56px;padding:56px 40px;max-width:1100px;margin:0 auto;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.st div{flex:1}.st b{font:700 52px 'Roboto Condensed';color:var(--blue);display:block}
.need{max-width:1100px;margin:0 auto;padding:88px 40px}.need p{font:300 34px/1.25 Roboto;max-width:28ch}
.btn{display:inline-block;margin-top:28px;background:var(--blue);color:#fff;padding:14px 22px;text-decoration:none;font-weight:500}
footer{background:var(--ink);color:#b9c1c8;padding:40px;font-size:13px;display:flex;gap:48px;flex-wrap:wrap}.refs{padding-left:16px;max-width:640px}
@media(max-width:760px){header,.body,.st,.need,footer{padding-left:16px;padding-right:16px}.nav{display:none}.hero div{left:16px;right:16px}.body{grid-template-columns:1fr;gap:32px;padding-top:56px;padding-bottom:56px}.st{flex-direction:column;gap:24px}}
"""
    body = f"""<header>{LOGO_W}{nav()}</header>
<section class="hero"><img src="assets/px-3376790.jpg" alt="Interventional team during a procedure"><div><h1>{C['h1a']}<br>{C['h1b']}</h1><p>{C['mic_p']}</p></div><span class="cap">Photo: Pexels</span></section>
<section class="body"><div><h2>{C['epi_h']}</h2><p>{C['epi_p']}</p></div><div><h2>{C['mic_h']}</h2><p>{C['mic_p']}</p></div></section>
<section class="st"><div><b>{C['s1n']}</b>{C['s1']}.<sup>1</sup></div><div><b>{C['s2n']}</b>{C['s2']}.<sup>2</sup></div></section>
<section class="need"><p>{C['need_a']} {C['need_b']}</p><a class="btn" href="#">{C['cta']}</a></section>
<footer><div>{LOGO_W}<p style="margin-top:12px">{C['addr']}</p></div>{refs()}</footer>"""
    return css, body

# ---------------------------------------------------------------- 11
@style("Patientens väg", "En vertikal tidslinje genom ett vårdförlopp, från bröstsmärta till frågan som saknar svar.")
def s11():
    css = """
header{display:flex;justify-content:space-between;align-items:center;padding:22px 40px;border-bottom:1px solid var(--line)}
.nav{display:flex;gap:20px;font-size:14px}.nav a{text-decoration:none;color:var(--grey)}
.top{max-width:820px;margin:72px auto 40px;padding:0 24px}
h1{font:700 clamp(36px,5vw,60px)/1.05 Roboto;letter-spacing:-.02em}.top p{font-size:18px;color:var(--grey);margin-top:14px}
.tl{max-width:820px;margin:0 auto;padding:0 24px 40px;list-style:none}
.tl li{display:grid;grid-template-columns:120px 28px 1fr;gap:0 18px;min-height:120px}
.tl .t{font:700 12px 'Roboto Condensed';letter-spacing:.12em;text-transform:uppercase;color:var(--grey);text-align:right;padding-top:2px}
.tl .m{position:relative}.tl .m::before{content:"";position:absolute;left:13px;top:0;bottom:0;width:2px;background:var(--line)}
.tl .m::after{content:"";position:absolute;left:8px;top:4px;width:12px;height:12px;background:var(--blue);transform:rotate(45deg)}
.tl li.q .m::after{background:#fff;border:2px solid var(--blue)}
.tl li.q .m::before{background:repeating-linear-gradient(var(--blue) 0 4px,transparent 4px 9px)}
.tl h2{font:700 19px Roboto}.tl p{color:var(--ink);padding:6px 0 32px}
.tl b.n{font:700 34px 'Roboto Condensed';color:var(--blue);display:block}
.tl img{width:100%;max-width:420px;margin-bottom:32px}
.end{background:var(--blue);color:#fff;padding:72px 24px;text-align:center}.end p{font:300 32px/1.25 Roboto;max-width:26ch;margin:0 auto 24px}.end a{color:#fff;font-weight:500}
footer{max-width:820px;margin:0 auto;padding:40px 24px;font-size:13px;color:var(--grey)}.refs{padding-left:16px;margin-top:16px}
@media(max-width:640px){header{padding:16px}.nav{display:none}.tl li{grid-template-columns:28px 1fr;gap:0 14px}.tl .t{grid-column:2;text-align:left;order:-1}.tl .m{grid-row:1/3;grid-column:1}}
"""
    body = f"""<header>{LOGO}{nav()}</header>
<div class="top"><h1>{C['h1a']} {C['h1b']}</h1><p>Follow one patient through today's diagnostic pathway.</p></div>
<ol class="tl">
<li><span class="t">Presentation</span><span class="m"></span><div><h2>Chest pain, suspected angina</h2><p>Referred to the cath lab for invasive assessment.</p></div></li>
<li><span class="t">Cath lab</span><span class="m"></span><div><h2>Epicardial arteries assessed</h2><p>{C['epi_p']}</p><img src="assets/angio.jpg" alt="Coronary angiogram"></div></li>
<li><span class="t">Result</span><span class="m"></span><div><b class="n">{C['s1n']}</b><p>{C['s1']}.<sup>1</sup></p></div></li>
<li><span class="t">Or, after PCI</span><span class="m"></span><div><b class="n">{C['s2n']}</b><p>{C['s2']}.<sup>2</sup></p></div></li>
<li class="q"><span class="t">Missing step</span><span class="m"></span><div><h2>{C['mic_h']}</h2><p>{C['mic_p']}</p></div></li></ol>
<section class="end"><p>{C['need_a']} {C['need_b']}</p><a href="#">{C['cta']} →</a></section>
<footer>{C['about']}<br>{C['mail']}{refs()}</footer>"""
    return css, body

# ---------------------------------------------------------------- 12
@style("Specifikationsblad", "Produktblad i tabellform, som en bilaga i en upphandling: tätt, sakligt, läsbart.")
def s12():
    css = """
body{background:var(--paper)}
.wrap{max-width:980px;margin:0 auto;padding:40px 24px}
header{display:flex;justify-content:space-between;align-items:center;padding-bottom:20px}
.nav{display:flex;gap:14px;font:400 13px 'Roboto Condensed';flex-wrap:wrap}.nav a{text-decoration:none;color:var(--grey)}
.card{background:#fff;border:1px solid var(--line)}
.hd{display:flex;justify-content:space-between;align-items:end;padding:28px;border-bottom:3px solid var(--blue);gap:24px;flex-wrap:wrap}
.hd small{font:400 12px 'Roboto Condensed';letter-spacing:.1em;text-transform:uppercase;color:var(--grey)}
h1{font:700 32px/1.1 Roboto;margin-top:4px}.hd span{font:700 12px 'Roboto Condensed';color:var(--blue);letter-spacing:.1em;text-transform:uppercase}
dl{display:grid;grid-template-columns:240px 1fr}
dt,dd{padding:16px 28px;border-bottom:1px solid var(--line)}
dt{font:700 13px 'Roboto Condensed';text-transform:uppercase;letter-spacing:.06em;color:var(--grey);background:#fbfcfd}
dd b{font:700 26px 'Roboto Condensed';color:var(--blue);margin-right:10px}
.tools{display:flex;gap:8px;flex-wrap:wrap}.tools span{border:1px solid var(--line);padding:4px 10px;font:400 13px 'Roboto Condensed'}
.imgs{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:var(--line);border-bottom:1px solid var(--line)}.imgs img{width:100%;height:180px;object-fit:cover}
.ft{padding:20px 28px;display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap}
.ft a{background:var(--blue);color:#fff;padding:12px 18px;text-decoration:none;font-weight:500}
.refs{font-size:12px;color:var(--grey);padding:16px 28px 16px 44px;border-top:1px solid var(--line)}
footer{font-size:12px;color:var(--grey);padding:20px 0;display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap}
@media(max-width:640px){.wrap{padding:16px}.nav{display:none}dl{grid-template-columns:1fr}dt{border-bottom:0;padding-bottom:4px}dd{padding-top:4px}.imgs{grid-template-columns:1fr}.hd,.ft{padding:20px 16px}dt,dd{padding-left:16px;padding-right:16px}}
"""
    body = f"""<div class="wrap"><header>{LOGO}{nav()}</header><div class="card">
<div class="hd"><div><small>Clinical problem statement</small><h1>{C['h1a']} {C['h1b']}</h1></div><span>Doc · CP-01</span></div>
<div class="imgs"><img src="assets/ivus.jpg" alt="IVUS cross-section"><img src="assets/oct.jpg" alt="OCT cross-section"><img src="assets/ffr.jpg" alt="Pressure tracing"></div>
<dl><dt>Current tools</dt><dd><div class="tools"><span>Angio</span><span>FFR</span><span>IVUS</span><span>OCT</span><span>Stents</span><span>Balloons</span></div></dd>
<dt>Covers</dt><dd>Epicardial coronary disease – about 5% of the vasculature.</dd>
<dt>Gap</dt><dd>{C['mic_p']}</dd>
<dt>Unexplained angina</dt><dd><b>{C['s1n']}</b>{C['s1']}.<sup>1</sup></dd>
<dt>Residual angina</dt><dd><b>{C['s2n']}</b>{C['s2']}.<sup>2</sup></dd>
<dt>Clinical need</dt><dd>{C['need_a']} {C['need_b']}</dd>
<dt>Goal</dt><dd>{C['goal']}</dd></dl>
<div class="ft"><span style="font-size:14px">Technical solution</span><a href="#">CoroFlow →</a></div>{refs()}</div>
<footer><span>{C['about']}</span><span>{C['mail']}</span></footer></div>"""
    return css, body

# ---------------------------------------------------------------- 13
@style("Kliniska anteckningar", "Angiogrammet med handskrivna markeringar i Caveat, så som en kardiolog ritar på en utskrift.")
def s13():
    css = """
header{display:flex;justify-content:space-between;align-items:center;padding:22px 40px}
.nav{display:flex;gap:20px;font-size:14px}.nav a{text-decoration:none}
.hero{display:grid;grid-template-columns:1fr 1.2fr;gap:48px;padding:40px;align-items:center}
h1{font:700 clamp(38px,5vw,66px)/1.04 Roboto;letter-spacing:-.02em}
.hero>div>p{font-size:18px;color:var(--grey);margin-top:16px}
.ann{position:relative}.ann img{width:100%}
.ann svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.h{font:700 28px/1.05 Caveat;color:var(--blue);position:absolute}
.cols{display:grid;grid-template-columns:repeat(3,1fr);gap:40px;padding:56px 40px;border-top:1px solid var(--line)}
.cols h2{font:700 13px 'Roboto Condensed';letter-spacing:.1em;text-transform:uppercase;margin-bottom:10px}
.cols b{font:700 46px/1 'Roboto Condensed';color:var(--ink);display:block;margin-bottom:8px}
.cols .hw{font:700 26px Caveat;color:var(--blue);display:block;margin-top:8px;transform:rotate(-2deg)}
.need{padding:72px 40px;background:var(--paper)}.need p{font:300 32px/1.25 Roboto;max-width:30ch}
.need .hw{font:700 34px Caveat;color:var(--blue);display:block;margin-top:14px}
.need a{color:var(--blue);font-weight:500;display:inline-block;margin-top:20px}
footer{padding:32px 40px;font-size:13px;color:var(--grey);display:flex;gap:40px;flex-wrap:wrap}.refs{padding-left:16px;max-width:640px}
@media(max-width:760px){header,.hero,.cols,.need,footer{padding-left:16px;padding-right:16px}.nav{display:none}.hero,.cols{grid-template-columns:1fr}.h{font-size:20px}}
"""
    body = f"""<header>{LOGO}{nav()}</header>
<section class="hero"><div><h1>{C['h1a']} {C['h1b']}</h1><p>{C['epi_p']}</p></div>
<div class="ann"><img src="assets/angio.jpg" alt="Coronary angiogram with hand annotations">
<svg viewBox="0 0 753 711" preserveAspectRatio="none"><path d="M160 95 C 250 60, 330 70, 420 160" fill="none" stroke="#1c75bc" stroke-width="4" stroke-linecap="round"/>
<ellipse cx="430" cy="420" rx="230" ry="190" fill="none" stroke="#1c75bc" stroke-width="3.5" stroke-dasharray="2 10" stroke-linecap="round"/></svg>
<span class="h" style="left:44%;top:3%">LAD – clear, no stenosis ✓</span>
<span class="h" style="left:52%;top:84%">…but what happens out here?</span></div></section>
<section class="cols"><div><h2>Epicardial</h2><p>{C['epi_p']}</p><span class="hw">we're good at this</span></div>
<div><h2>No obstruction</h2><b>{C['s1n']}</b><p>{C['s1']}.<sup>1</sup></p></div>
<div><h2>After stenting</h2><b>{C['s2n']}</b><p>{C['s2']}.<sup>2</sup></p><span class="hw">still in pain</span></div></section>
<section class="need"><p>{C['need_a']} {C['need_b']}</p><span class="hw">→ complete diagnosis, tailored treatment</span><a href="#">{C['cta']}</a></section>
<footer><div>{C['addr']}</div>{refs()}</footer>"""
    return css, body

# ---------------------------------------------------------------- 14
@style("Kongressposter", "Upplagd som en vetenskaplig poster: rubrikband, numrerade rutor och slutsats längst ned.")
def s14():
    css = """
body{background:#dfe5ea;padding:24px}
.poster{max-width:1200px;margin:0 auto;background:#fff}
.band{background:var(--blue);color:#fff;padding:28px 32px;display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap}
h1{font:700 clamp(30px,4vw,54px)/1.02 'Roboto Condensed';text-transform:uppercase}
.band p{font:400 14px 'Roboto Condensed';opacity:.85}
.band .lg{background:#fff;padding:10px 14px}
.nav{display:flex;gap:18px;padding:10px 32px;border-bottom:1px solid var(--line);font:400 12px 'Roboto Condensed';text-transform:uppercase;letter-spacing:.06em;flex-wrap:wrap}.nav a{text-decoration:none;color:var(--grey)}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;padding:24px 32px}
.box{border:1px solid var(--line)}.box h2{background:var(--ink);color:#fff;font:700 14px 'Roboto Condensed';letter-spacing:.06em;text-transform:uppercase;padding:8px 14px}
.box h2 span{color:#6fb2e6;margin-right:8px}.box .c{padding:14px;font-size:15px}
.box img{width:100%;height:200px;object-fit:cover}
.big{font:700 54px/1 'Roboto Condensed';color:var(--blue);display:block;margin-bottom:6px}
.wide{grid-column:span 2}
.concl{grid-column:1/-1;border:3px solid var(--blue);padding:20px 24px;display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap}
.concl b{font:700 13px 'Roboto Condensed';text-transform:uppercase;letter-spacing:.1em;color:var(--blue)}.concl p{font:500 22px/1.3 Roboto;max-width:40ch}
.concl a{background:var(--blue);color:#fff;padding:12px 18px;text-decoration:none;font-weight:500}
.foot{display:grid;grid-template-columns:2fr 1fr;gap:20px;padding:0 32px 28px;font-size:12px;color:var(--grey)}.refs{padding-left:16px}
@media(max-width:820px){body{padding:0}.grid{grid-template-columns:1fr;padding:16px}.wide{grid-column:auto}.band,.nav{padding-left:16px;padding-right:16px}.foot{grid-template-columns:1fr;padding:0 16px 24px}}
"""
    body = f"""<div class="poster"><div class="band"><div><h1>{C['h1a']} {C['h1b']}</h1><p>Coroventis Research AB · Uppsala, Sweden</p></div><div class="lg">{LOGO}</div></div>{nav()}
<div class="grid">
<div class="box"><h2><span>1</span>Background</h2><div class="c">{C['epi_p']}</div></div>
<div class="box wide"><h2><span>2</span>Epicardial vs microvascular</h2><div style="display:grid;grid-template-columns:1fr 1fr"><img src="assets/angio.jpg" alt="Angiogram"><img src="assets/micro.jpg" alt="Microvasculature"></div><div class="c">{C['mic_p']}</div></div>
<div class="box"><h2><span>3</span>ANOCA</h2><div class="c"><span class="big">{C['s1n']}</span>{C['s1']}.<sup>1</sup></div></div>
<div class="box"><h2><span>4</span>Residual angina</h2><div class="c"><span class="big">{C['s2n']}</span>{C['s2']}.<sup>2</sup></div></div>
<div class="box"><h2><span>5</span>{C['need_h']}</h2><div class="c">{C['need_a']} {C['need_b']}</div></div>
<div class="concl"><div><b>Conclusion</b><p>{C['goal']}</p></div><a href="#">CoroFlow →</a></div></div>
<div class="foot">{refs()}<div>{C['addr']}<br>{C['mail']}</div></div></div>"""
    return css, body

# ---------------------------------------------------------------- 15
@style("Ren typografi", "En spalt, två färger, inga bilder. Bara hierarki, radlängd och luft.")
def s15():
    css = """
.w{max-width:640px;margin:0 auto;padding:48px 24px 80px}
header{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:120px;gap:20px}
.nav{display:flex;gap:14px;font-size:13px;flex-wrap:wrap;justify-content:flex-end}.nav a{text-decoration:none;color:var(--grey)}
h1{font:300 46px/1.1 Roboto;letter-spacing:-.015em;margin-bottom:56px}h1 span{color:var(--blue)}
h2{font:500 13px Roboto;color:var(--blue);margin:56px 0 10px}
p{font-size:18px;line-height:1.65}
.n{font:300 18px/1.65 Roboto}.n b{font-weight:700;color:var(--blue)}
hr{border:0;height:1px;background:var(--line);margin:56px 0}
.goal{font:300 28px/1.35 Roboto}
a.cta{display:inline-block;margin-top:24px;color:var(--blue);text-decoration:none;border-bottom:1px solid}
.refs{font-size:13px;color:var(--grey);padding-left:18px;margin-top:80px}
footer{font-size:13px;color:var(--grey);margin-top:40px}
@media(max-width:600px){header{flex-direction:column;margin-bottom:64px}h1{font-size:34px}}
"""
    body = f"""<div class="w"><header>{LOGO}{nav()}</header>
<h1>{C['h1a']}<br><span>{C['h1b']}</span></h1>
<p>{C['epi_p']}</p>
<h2>{C['mic_h']}</h2><p>{C['mic_p']}</p>
<h2>What it means</h2><p class="n"><b>{C['s1n']}</b> {C['s1']}.<sup>1</sup></p><p class="n" style="margin-top:12px"><b>{C['s2n']}</b> {C['s2']}.<sup>2</sup></p>
<hr><h2 style="margin-top:0">{C['need_h']}</h2><p class="goal">{C['need_a']} {C['need_b']}</p>
<a class="cta" href="#">{C['cta']}</a>
{refs()}<footer>{C['about']}<br><br>{C['addr']}<br>{C['mail']}</footer></div>"""
    return css, body

# ---------------------------------------------------------------- 16
@style("Uppsala", "Lugn skandinavisk ton: mycket luft, ljusgrå ytor och företagets plats i staden lyfts fram.")
def s16():
    css = """
body{background:var(--paper)}
header{display:flex;justify-content:space-between;align-items:center;padding:28px 56px}
.nav{display:flex;gap:24px;font-size:14px}.nav a{text-decoration:none;color:var(--grey)}
.hero{padding:96px 56px 120px;display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:end}
h1{font:300 clamp(40px,5vw,70px)/1.06 Roboto;letter-spacing:-.02em}
.hero p{font-size:18px;max-width:42ch;color:var(--ink)}
.place{font:400 13px 'Roboto Condensed';letter-spacing:.14em;text-transform:uppercase;color:var(--grey);margin-bottom:28px;display:flex;gap:12px;align-items:center}
.place::before{content:"";width:32px;height:1px;background:var(--grey)}
.pic{margin:0 56px;display:grid;grid-template-columns:2fr 1fr;gap:16px}.pic img{width:100%;height:440px;object-fit:cover}
.pic img+img{filter:grayscale(1)}
.cards{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;padding:96px 56px}
.cards div{background:#fff;padding:28px;min-height:220px;display:flex;flex-direction:column}
.cards h2{font:500 15px Roboto;margin-bottom:auto;padding-bottom:20px}.cards b{font:300 40px 'Roboto Condensed';color:var(--blue)}
.need{background:#fff;padding:96px 56px;display:grid;grid-template-columns:1fr 1fr;gap:56px}
.need p{font:300 28px/1.35 Roboto}.need a{color:var(--blue);display:inline-block;margin-top:20px}
footer{padding:56px;display:grid;grid-template-columns:1fr 1fr 2fr;gap:40px;font-size:13px;color:var(--grey)}.refs{padding-left:16px}
@media(max-width:900px){header,.hero,.cards,.need,footer{padding-left:16px;padding-right:16px}.pic{margin:0 16px;grid-template-columns:1fr}.pic img{height:280px}.nav{display:none}.hero,.need,footer{grid-template-columns:1fr}.cards{grid-template-columns:1fr 1fr}.hero{padding-top:48px;padding-bottom:56px}}
@media(max-width:520px){.cards{grid-template-columns:1fr}}
"""
    body = f"""<header>{LOGO}{nav()}</header>
<section class="hero"><div><p class="place">Uppsala, Sweden</p><h1>{C['h1a']}<br>{C['h1b']}</h1></div><p>{C['about']}</p></section>
<div class="pic"><img src="assets/px-3938022.jpg" alt="Researcher at a microscope"><img src="assets/angio.jpg" alt="Coronary angiogram"></div>
<section class="cards"><div><h2>Epicardial tools</h2><b>Angio · FFR · IVUS · OCT</b></div><div><h2>Share of vasculature that is microcirculation</h2><b>95%</b></div>
<div><h2>Angina without obstruction<sup>1</sup></h2><b>{C['s1n']}</b></div><div><h2>Angina after successful stenting<sup>2</sup></h2><b>{C['s2n']}</b></div></section>
<section class="need"><p>{C['mic_p']}</p><div><p>{C['need_a']} {C['need_b']}</p><a href="#">{C['cta']} →</a></div></section>
<footer><div>{C['addr']}</div><div>{C['mail']}<br><span style="font-size:11px">Photo: Pexels</span></div>{refs()}</footer>"""
    return css, body

# ---------------------------------------------------------------- 17
@style("Zoom", "Tre förstoringssteg från hela kärlträdet ned till mikrocirkulationen, styrt av scrollen.")
def s17():
    css = """
header{display:flex;justify-content:space-between;align-items:center;padding:22px 40px;position:sticky;top:0;background:#fff;z-index:5;border-bottom:1px solid var(--line)}
.nav{display:flex;gap:20px;font-size:14px}.nav a{text-decoration:none;color:var(--grey)}
.intro{padding:72px 40px 40px;max-width:900px}h1{font:700 clamp(38px,5vw,64px)/1.04 Roboto;letter-spacing:-.02em}.intro p{color:var(--grey);font-size:18px;margin-top:14px}
.step{display:grid;grid-template-columns:1.3fr 1fr;gap:48px;padding:40px;align-items:center;border-top:1px solid var(--line)}
.lens{aspect-ratio:1;overflow:hidden;position:relative;background:#000}.lens img{width:100%;height:100%;object-fit:cover}
.lens .sq{position:absolute;border:2px solid #fff;box-shadow:0 0 0 2000px rgba(0,0,0,.35)}
.mag{font:700 13px 'Roboto Condensed';letter-spacing:.12em;text-transform:uppercase;color:var(--blue)}
.step h2{font:700 30px/1.15 Roboto;margin:10px 0 14px}.step p{font-size:17px}
.step b{font:700 44px 'Roboto Condensed';color:var(--blue);display:block;margin-top:20px}
.need{padding:88px 40px;background:var(--ink);color:#fff}.need p{font:300 32px/1.25 Roboto;max-width:30ch}.need a{color:#6fb2e6;display:inline-block;margin-top:22px;font-weight:500}
footer{padding:32px 40px;font-size:13px;color:var(--grey);display:flex;gap:40px;flex-wrap:wrap}.refs{padding-left:16px;max-width:640px}
@media(max-width:760px){header,.intro,.step,.need,footer{padding-left:16px;padding-right:16px}.nav{display:none}.step{grid-template-columns:1fr;gap:20px}}
"""
    body = f"""<header>{LOGO}{nav()}</header>
<div class="intro"><h1>{C['h1a']} {C['h1b']}</h1><p>Three magnifications of the same heart.</p></div>
<section class="step"><div class="lens"><img src="assets/angio.jpg" alt="Full coronary angiogram"><span class="sq" style="left:30%;top:12%;width:24%;height:18%"></span></div>
<div><span class="mag">1× · Angiography</span><h2>{C['epi_h']}</h2><p>{C['epi_p']}</p></div></section>
<section class="step"><div class="lens"><img src="assets/angio.jpg" alt="Magnified angiogram" style="transform:scale(3.6);transform-origin:40% 18%;filter:contrast(1.1)"></div>
<div><span class="mag">4× · Limit of resolution</span><h2>Where the image runs out</h2><p>Small branches blur into background. {C['s1n']} {C['s1']}.<sup>1</sup></p><b>{C['s1n']}</b></div></section>
<section class="step"><div class="lens"><img src="assets/micro.jpg" alt="Coronary microvasculature cast"></div>
<div><span class="mag">∞ · Microcirculation</span><h2>The other 95%</h2><p>{C['mic_p']} {C['s2n']} {C['s2']}.<sup>2</sup></p><b>95%</b></div></section>
<section class="need"><p>{C['need_a']} {C['need_b']}</p><a href="#">{C['cta']} →</a></section>
<footer><div>{C['addr']}</div>{refs()}</footer>"""
    return css, body

# ---------------------------------------------------------------- 18
@style("Jämförelsetabell", "Verktygen ställs mot varandra: vad varje metod ser, och var raden blir tom.")
def s18():
    css = """
header{display:flex;justify-content:space-between;align-items:center;padding:22px 40px;border-bottom:1px solid var(--line)}
.nav{display:flex;gap:20px;font-size:14px}.nav a{text-decoration:none;color:var(--grey)}
.top{padding:64px 40px 40px;display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:end}
h1{font:700 clamp(36px,4.6vw,60px)/1.04 Roboto;letter-spacing:-.02em}.top p{font-size:17px;color:var(--grey)}
.tw{padding:0 40px;overflow-x:auto}
table{width:100%;border-collapse:collapse;min-width:640px;font-size:15px}
th{font:700 12px 'Roboto Condensed';letter-spacing:.1em;text-transform:uppercase;text-align:left;padding:14px 12px;border-bottom:2px solid var(--ink)}
td{padding:16px 12px;border-bottom:1px solid var(--line);vertical-align:middle}
td:first-child{font:700 18px 'Roboto Condensed'}
td img{width:64px;height:48px;object-fit:cover}
.y{color:var(--blue);font-weight:700}.no{color:var(--grey)}
tr.gap td{background:var(--paper)}tr.gap td:first-child{color:var(--blue)}
.st{display:grid;grid-template-columns:1fr 1fr;gap:40px;padding:56px 40px}
.st b{font:700 56px/1 'Roboto Condensed';color:var(--blue);display:block;margin-bottom:8px}
.need{margin:0 40px;padding:40px 0 72px;border-top:2px solid var(--ink);display:grid;grid-template-columns:1fr 1fr;gap:48px}
.need p{font:300 26px/1.35 Roboto}.need a{background:var(--blue);color:#fff;padding:14px 20px;text-decoration:none;font-weight:500;justify-self:start;align-self:start}
footer{padding:32px 40px;background:var(--paper);font-size:13px;color:var(--grey);display:flex;gap:40px;flex-wrap:wrap}.refs{padding-left:16px;max-width:640px}
@media(max-width:760px){header,.top,.tw,.st,footer{padding-left:16px;padding-right:16px}.need{margin:0 16px}.nav{display:none}.top,.st,.need{grid-template-columns:1fr}}
"""
    rows = [("Angio", "angio.jpg", "Lumen of large arteries"), ("FFR", "ffr.jpg", "Pressure drop across a stenosis"),
            ("IVUS", "ivus.jpg", "Vessel wall and plaque"), ("OCT", "oct.jpg", "Vessel wall, high resolution")]
    tr = "".join(f'<tr><td>{a}</td><td><img src="assets/{i}" alt="{a}"></td><td>{d}</td><td class="y">Yes</td><td class="no">No</td></tr>' for a, i, d in rows)
    body = f"""<header>{LOGO}{nav()}</header>
<section class="top"><h1>{C['h1a']} {C['h1b']}</h1><p>{C['epi_p']}</p></section>
<div class="tw"><table><thead><tr><th>Method</th><th>Image</th><th>Shows</th><th>Epicardial</th><th>Microcirculation</th></tr></thead><tbody>{tr}
<tr class="gap"><td>?</td><td></td><td>{C['need_b'][3:].capitalize()}</td><td class="y">Yes</td><td class="y">Needed</td></tr></tbody></table></div>
<section class="st"><div><b>{C['s1n']}</b>{C['s1']}.<sup>1</sup></div><div><b>{C['s2n']}</b>{C['s2']}.<sup>2</sup></div></section>
<section class="need"><p>{C['mic_p']} {C['goal']}</p><a href="#">{C['cta']} →</a></section>
<footer><div>{C['addr']}</div>{refs()}</footer>"""
    return css, body

# ---------------------------------------------------------------- 19
@style("Horisontella paneler", "Sidan läses i sidled, en tanke per panel, med snäpp mellan panelerna.")
def s19():
    css = """
body{overflow:hidden;height:100vh;display:flex;flex-direction:column}
header{display:flex;justify-content:space-between;align-items:center;padding:18px 32px;border-bottom:1px solid var(--line);flex:none}
.nav{display:flex;gap:20px;font-size:14px}.nav a{text-decoration:none;color:var(--grey)}
.track{flex:1;display:flex;overflow-x:auto;scroll-snap-type:x mandatory;overscroll-behavior-x:contain}
.p{flex:0 0 min(86vw,760px);scroll-snap-align:start;padding:48px 40px;border-right:1px solid var(--line);display:flex;flex-direction:column;overflow-y:auto}
.p small{font:700 12px 'Roboto Condensed';letter-spacing:.12em;text-transform:uppercase;color:var(--grey)}
.p h1{font:700 clamp(40px,6vw,80px)/1 Roboto;letter-spacing:-.02em;margin-top:auto}
.p h2{font:700 30px/1.15 Roboto;margin:16px 0 14px}.p p{font-size:18px;max-width:46ch}
.p b{font:700 clamp(80px,12vw,160px)/.85 'Roboto Condensed';color:var(--blue);margin-top:auto;letter-spacing:-.03em}
.p img{width:100%;flex:1;min-height:0;object-fit:cover;margin-top:24px}
.p.bl{background:var(--blue);color:#fff}.p.bl small{color:#cfe3f3}.p.bl a{color:#fff;font-weight:500;margin-top:24px;display:inline-block}
.p.dk{background:var(--ink);color:#E1E8EE}
.refs{font-size:13px;padding-left:16px;margin-top:16px;color:var(--grey)}
.hint{position:fixed;left:32px;bottom:16px;font:400 12px 'Roboto Condensed';letter-spacing:.1em;text-transform:uppercase;color:var(--grey)}
@media(max-width:760px){header{padding:14px 16px}.nav{display:none}.p{padding:32px 16px;flex-basis:92vw}.hint{left:16px}}
"""
    body = f"""<header>{LOGO}{nav()}</header><div class="track">
<section class="p"><small>01 / 07</small><h1>{C['h1a']}<br>{C['h1b']}</h1></section>
<section class="p"><small>02 · Epicardial</small><h2>{C['epi_h']}</h2><p>{C['epi_p']}</p><img src="assets/angio.jpg" alt="Coronary angiogram"></section>
<section class="p dk"><small>03 · {C['mic_h']}</small><h2>{C['mic_p']}</h2><img src="assets/micro.jpg" alt="Microvasculature"></section>
<section class="p"><small>04 · No obstruction</small><b>{C['s1n']}</b><p style="margin-top:20px">{C['s1']}.<sup>1</sup></p></section>
<section class="p"><small>05 · After PCI</small><b>{C['s2n']}</b><p style="margin-top:20px">{C['s2']}.<sup>2</sup></p></section>
<section class="p bl"><small>06 · {C['need_h']}</small><h2 style="margin-top:auto">{C['need_a']}<br>{C['need_b']}</h2><p>{C['goal']}</p><a href="#">{C['cta']} →</a></section>
<section class="p"><small>07 · Coroventis</small><p style="margin-top:auto">{C['about']}</p><p style="margin-top:16px;font-size:15px">{C['addr']}<br>{C['mail']}</p>{refs()}</section>
</div><span class="hint">Scroll sideways →</span>"""
    return css, body

# ---------------------------------------------------------------- 20
@style("Rå och tung", "Brutalistisk men på profil: tjocka blå block, versaler i Roboto Condensed och synlig struktur.")
def s20():
    css = """
body{background:#fff}
header{display:flex;justify-content:space-between;align-items:stretch;border-bottom:6px solid var(--ink)}
header .lg{padding:18px 24px;border-right:6px solid var(--ink);display:flex;align-items:center}
.nav{display:flex;flex-wrap:wrap}.nav a{text-decoration:none;font:700 14px 'Roboto Condensed';text-transform:uppercase;padding:0 18px;display:flex;align-items:center;border-left:2px solid var(--ink)}
.nav a:hover{background:var(--blue);color:#fff}
h1{font:700 clamp(54px,13vw,200px)/.82 'Roboto Condensed';text-transform:uppercase;letter-spacing:-.04em;padding:32px 24px;border-bottom:6px solid var(--ink)}
h1 span{background:var(--blue);color:#fff;padding:0 .08em}
.g{display:grid;grid-template-columns:1fr 1fr 1fr;border-bottom:6px solid var(--ink)}
.g>div{padding:28px 24px;border-right:6px solid var(--ink);font:400 17px/1.5 Roboto}.g>div:last-child{border:0}
.g h2{font:700 20px 'Roboto Condensed';text-transform:uppercase;margin-bottom:10px}
.g img{width:100%;height:100%;object-fit:cover;filter:grayscale(1) contrast(1.3)}
.g .im{padding:0}
.nums{display:grid;grid-template-columns:1fr 1fr;border-bottom:6px solid var(--ink)}
.nums div{padding:24px}.nums div+div{border-left:6px solid var(--ink);background:var(--blue);color:#fff}
.nums b{font:700 clamp(64px,10vw,140px)/.85 'Roboto Condensed';display:block;letter-spacing:-.03em;margin-bottom:14px}
.need{padding:40px 24px;border-bottom:6px solid var(--ink)}.need p{font:700 clamp(26px,3.6vw,48px)/1.05 'Roboto Condensed';text-transform:uppercase;max-width:24ch}
.need a{display:inline-block;margin-top:24px;background:var(--ink);color:#fff;padding:16px 22px;text-decoration:none;font:700 15px 'Roboto Condensed';text-transform:uppercase}
.need a:hover{background:var(--blue)}
footer{display:grid;grid-template-columns:1fr 2fr;font-size:13px}footer>div{padding:24px}footer>div+div{border-left:6px solid var(--ink)}.refs{padding-left:16px}
@media(max-width:760px){header{flex-direction:column}header .lg{border-right:0;border-bottom:2px solid var(--ink)}.nav a{padding:10px 12px;border-left:0;border-right:2px solid var(--ink)}h1{padding:24px 16px}.g,.nums,footer{grid-template-columns:1fr}.g>div,.nums div+div,footer>div+div{border-right:0;border-left:0;border-top:6px solid var(--ink)}.g .im{height:260px}.g>div,.nums div,.need,footer>div{padding-left:16px;padding-right:16px}}
"""
    body = f"""<header><div class="lg">{LOGO}</div>{nav()}</header>
<h1>{C['h1a']}<br><span>{C['h1b']}</span></h1>
<div class="g"><div><h2>Epicardial</h2>{C['epi_p']}</div><div class="im"><img src="assets/px-4226119.jpg" alt="Reviewing scans on a lightbox"></div><div><h2>{C['mic_h']}</h2>{C['mic_p']}</div></div>
<div class="nums"><div><b>{C['s1n']}</b>{C['s1']}.<sup>1</sup></div><div><b>{C['s2n']}</b>{C['s2']}.<sup>2</sup></div></div>
<section class="need"><p>{C['need_a']} {C['need_b']}</p><a href="#">{C['cta']} →</a></section>
<footer><div>{C['addr']}<br>{C['mail']}<br><small>Photo: Pexels</small></div><div>{refs()}</div></footer>"""
    return css, body


def index():
    cards = "".join(
        f'<a href="{i:02d}.html"><span class="n">{i:02d}</span><b>{t}</b><span>{d}</span></a>'
        for i, (t, d, _) in enumerate(S, 1))
    css = """
body{background:var(--paper)}
.w{max-width:1200px;margin:0 auto;padding:40px 24px 80px}
header{display:flex;justify-content:space-between;align-items:end;gap:24px;border-bottom:2px solid var(--ink);padding-bottom:20px;flex-wrap:wrap}
h1{font:700 32px Roboto}header p{color:var(--grey);max-width:56ch;font-size:15px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:1px;background:var(--line);border:1px solid var(--line);margin-top:32px}
.grid a{background:#fff;padding:22px;text-decoration:none;display:flex;flex-direction:column;gap:8px;min-height:170px}
.grid a:hover{background:#fff;outline:2px solid var(--blue);outline-offset:-2px;z-index:1}
.n{font:700 13px 'Roboto Condensed';color:var(--blue);letter-spacing:.1em}.grid b{font:700 19px Roboto}.grid span:last-child{font-size:14px;color:var(--grey)}
.sv{display:none}
"""
    body = f"""<div class="w"><header><div>{LOGO}<h1 style="margin-top:18px">20 stilar · Startsidan</h1></div>
<p>Samma innehåll från coroventis.se i 20 uttryck. Alla följer profilen: blått #1c75bc, grå skala, Roboto / Roboto Condensed, Caveat som accent och logotypens romb.</p></header>
<div class="grid">{cards}</div></div>"""
    (OUT / "index.html").write_text(
        f'<!doctype html><html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Coroventis – 20 stilar</title>{FONTS}<style>{BASE}{css}</style></head><body>{body}</body></html>',
        encoding="utf-8")


if __name__ == "__main__":
    for i, (t, d, fn) in enumerate(S, 1):
        css, body = fn()
        page(i, t, css, body)
    index()
    print(f"{len(S)} pages + index")
