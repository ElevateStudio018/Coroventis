# Coroventis – 20 stilvarianter av startsidan, modern biotech.
# Allt innehåll kommer från coroventis.se (start, CoroFlow, Measurements in depth,
# Clinical Data, About, Support). Profil: #1c75bc + grå skala, Roboto-familjen, Caveat.
# Kör: python3 build.py
import math
import pathlib
import random

OUT = pathlib.Path(__file__).parent

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;500;700;900&family=Roboto+Condensed:wght@300;400;600;700;800'
         '&family=Roboto+Mono:wght@400;500&family=Roboto+Serif:opsz,wght@8..144,300;8..144,400;8..144,600&display=swap" rel="stylesheet">')

# ------------------------------------------------------------------ content
REFS = [
    "Panza JA. Myocardial ischemia and the pains of the heart. N Engl J Med. 2002;346:1934–1935.",
    "Arnold SV et al. Prediction of residual angina after percutaneous coronary intervention. Eur Heart J Qual Care Clin Outcomes. 2015;1:23–30.",
    "Pijls NHJ et al. Coronary thermodilution to assess flow reserve: validation in humans. Circulation. 2002;105:2482–2486.",
    "Fearon WF et al. Novel index for invasively assessing the coronary microcirculation. Circulation. 2003;107:3129–3132.",
    "Ford TJ et al. Stratified medical therapy using invasive coronary function testing in angina: the CorMicA trial. JACC. 2018. doi:10.1016/j.jacc.2018.09.006.",
    "Knuuti J et al. 2019 ESC Guidelines for the diagnosis and management of chronic coronary syndromes. Eur Heart J. 2020;41:407–477.",
    "Berry C. CorMicA 1-year outcome. American Heart Association Scientific Sessions, 2019.",
]
INDICES = [
    ("FFR", "Fractional flow reserve", "Epicardial"), ("Pd/Pa", "Resting pressure ratio", "Epicardial"),
    ("RFR", "Resting full-cycle ratio", "Epicardial"), ("PB-CFR", "Pressure-bounded CFR", "Epicardial"),
    ("CFR", "Coronary flow reserve", "Microvascular"), ("IMR", "Index of microcirculatory resistance", "Microvascular"),
    ("RRR", "Resistive reserve ratio", "Microvascular"), ("Q · R", "Absolute flow & resistance", "Microvascular"),
    ("dP/dt", "Contractility", "Ventricle"), ("EDP", "End-diastolic pressure", "Ventricle"), ("Tau", "Diastolic relaxation", "Ventricle"),
]
NAV = [("Platform", "#platform"), ("Method", "#method"), ("Evidence", "#evidence"), ("Integration", "#integration"), ("About", "#about"), ("Support", "#support")]

LOGO = '<img src="assets/logo.png" alt="Coroventis" width="150" height="28" class="logo">'
H_TXT = "Assess both epicardial and microvascular physiology – wirelessly, in the cath lab, with one platform."


# ------------------------------------------------------------------ svg generators
def vessel_tree(seed=7, w=800, h=800, x=None, y=None, ang=-90, length=None, depth=9, width=14, cls="tree"):
    """Deterministic branching vessel network; each segment is drawn in by CSS."""
    rnd = random.Random(seed)
    x = w / 2 if x is None else x
    y = h if y is None else y
    length = h * .24 if length is None else length
    segs = []

    def br(x, y, a, L, d, wd, lvl):
        if d == 0 or L < 3:
            return
        a2 = a + rnd.uniform(-18, 18)
        x2 = x + L * math.cos(math.radians(a2))
        y2 = y + L * math.sin(math.radians(a2))
        cx = x + L * .5 * math.cos(math.radians(a)) + rnd.uniform(-L * .12, L * .12)
        cy = y + L * .5 * math.sin(math.radians(a)) + rnd.uniform(-L * .12, L * .12)
        segs.append((lvl, f"M{x:.1f} {y:.1f}Q{cx:.1f} {cy:.1f} {x2:.1f} {y2:.1f}", max(wd, .6)))
        n = 2 if rnd.random() > .18 else 3
        spread = rnd.uniform(22, 42)
        for i in range(n):
            na = a2 + (i - (n - 1) / 2) * spread * (1.3 if n == 2 else 1) + rnd.uniform(-8, 8)
            br(x2, y2, na, L * rnd.uniform(.66, .8), d - 1, wd * rnd.uniform(.6, .74), lvl + 1)

    br(x, y, ang, length, depth, width, 0)
    paths = "".join(f'<path d="{d}" stroke-width="{sw:.2f}" pathLength="1" style="--d:{lvl * .16:.2f}s"/>' for lvl, d, sw in segs)
    return f'<svg class="{cls}" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><g fill="none" stroke-linecap="round">{paths}</g></svg>'


def thermo_svg(cls="thermo"):
    """Schematic thermodilution curves: proximal and distal temperature after a saline bolus."""
    W, H = 640, 260

    def curve(t0, a, b, amp):
        pts = []
        for i in range(321):
            t = i / 320 * 12
            v = 0 if t <= t0 else amp * ((t - t0) ** a) * math.exp(-(t - t0) / b)
            pts.append((t, v))
        m = max(v for _, v in pts) or 1
        pts = [(40 + t / 12 * (W - 60), 40 + v / m * amp) for t, v in pts]
        return "M" + " L".join(f"{px:.1f} {py:.1f}" for px, py in pts)

    p1 = curve(.8, 2.2, .45, 150)
    p2 = curve(1.6, 2.4, .8, 70)
    grid = "".join(f'<line x1="{40 + i * (W - 60) / 12:.0f}" y1="30" x2="{40 + i * (W - 60) / 12:.0f}" y2="{H - 30}"/>' for i in range(13))
    xa, xb = 40 + 1.6 / 12 * (W - 60), 40 + 3.9 / 12 * (W - 60)
    return f'''<svg class="{cls}" viewBox="0 0 {W} {H}" role="img" aria-label="Schematic thermodilution curves">
<g class="tg">{grid}<line x1="40" y1="40" x2="{W - 20}" y2="40"/></g>
<path class="tp1" d="{p1}" pathLength="1"/><path class="tp2" d="{p2}" pathLength="1"/>
<line class="tmn" x1="{xa:.0f}" y1="{H - 46}" x2="{xb:.0f}" y2="{H - 46}"/>
<text x="{(xa + xb) / 2:.0f}" y="{H - 54}" text-anchor="middle" class="tl">T<tspan baseline-shift="sub" font-size="70%">mn</tspan></text>
<text x="40" y="22" class="tl">ΔT</text><text x="{W - 20}" y="{H - 8}" text-anchor="end" class="tl">time →</text>
<g class="leg"><line x1="{W - 210}" y1="{H - 104}" x2="{W - 186}" y2="{H - 104}" class="tp1 st"/><text x="{W - 178}" y="{H - 100}">Proximal sensor</text>
<line x1="{W - 210}" y1="{H - 82}" x2="{W - 186}" y2="{H - 82}" class="tp2 st"/><text x="{W - 178}" y="{H - 78}">Distal sensor</text></g></svg>'''


def wire_svg():
    return '''<svg class="wire" viewBox="0 0 900 230" role="img" aria-label="Schematic PressureWire X with three sensors">
<path d="M0 150 C 200 150, 260 60, 460 70 S 760 120, 880 110" class="wb" pathLength="1"/>
<g class="sn"><circle cx="300" cy="80" r="9"/><circle cx="740" cy="111" r="9"/><circle cx="800" cy="112" r="9"/></g>
<g class="lb"><line x1="300" y1="70" x2="300" y2="34"/><text x="300" y="24" text-anchor="middle">Proximal temperature</text>
<line x1="740" y1="121" x2="690" y2="190"/><text x="690" y="212" text-anchor="middle">Distal pressure</text>
<line x1="800" y1="102" x2="820" y2="44"/><text x="820" y="34" text-anchor="middle">Distal temperature</text></g></svg>'''


# ------------------------------------------------------------------ shared CSS / JS
BASE = r"""
:root{--blue:#1c75bc;--bg:#fff;--fg:#1f2326;--mut:#6b737b;--ln:#e3e8ec;--sf:#f4f6f8;--ac:#1c75bc;--acf:#fff;--r:14px;
--df:Roboto,Arial,sans-serif;--dw:500;--dt:-.025em;--dc:none;--pad:clamp(72px,10vw,140px);--max:1240px}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{font:400 17px/1.6 Roboto,Arial,sans-serif;color:var(--fg);background:var(--bg);-webkit-font-smoothing:antialiased;overflow-x:hidden}
img,svg{display:block;max-width:100%}
a{color:inherit;text-decoration:none}
sup{font-size:.6em;color:var(--ac);font-weight:700;margin-left:1px}
.c{max-width:var(--max);margin:0 auto;padding:0 32px}
.d{font-family:var(--df);font-weight:var(--dw);letter-spacing:var(--dt);text-transform:var(--dc);line-height:1.02}
.ey{font:500 12px/1.2 'Roboto Mono',monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--ac);display:inline-flex;gap:10px;align-items:center}
.ey::before{content:"";width:7px;height:7px;background:currentColor;transform:rotate(45deg);flex:none}
.mut{color:var(--mut)}
.btn{display:inline-flex;align-items:center;gap:10px;height:48px;padding:0 22px;border-radius:calc(var(--r)*.6);background:var(--ac);color:var(--acf);font-weight:500;font-size:15px;transition:transform .2s,box-shadow .2s;white-space:nowrap}
.btn:hover{transform:translateY(-1px)}
.btn.gh{background:transparent;color:var(--fg);box-shadow:inset 0 0 0 1px var(--ln)}.btn.gh:hover{box-shadow:inset 0 0 0 1px var(--fg)}
.btn i{font-style:normal;transition:transform .2s}.btn:hover i{transform:translateX(3px)}
.top{position:sticky;top:0;z-index:50;background:var(--navbg,var(--bg));border-bottom:1px solid var(--ln)}
.top .c{display:flex;align-items:center;justify-content:space-between;height:68px;gap:24px}
.top nav{display:flex;gap:28px;font-size:14px}.top nav a{color:var(--mut);transition:color .2s}.top nav a:hover{color:var(--fg)}
.top .btn{height:38px;padding:0 16px;font-size:14px}
.dark .logo{filter:brightness(0) invert(1)}
section.s{padding:var(--pad) 0;border-top:1px solid var(--ln)}
.sh{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:end;margin-bottom:56px}
.sh h2{font-size:clamp(34px,4.4vw,60px)}
.sh p{color:var(--mut);font-size:18px;max-width:52ch}
.trust{border-bottom:1px solid var(--ln)}
.trust .c{display:grid;grid-template-columns:repeat(4,1fr)}
.trust div{padding:22px 0;font:400 13px/1.3 'Roboto Mono',monospace;color:var(--mut);display:flex;flex-direction:column;gap:4px}
.trust b{color:var(--fg);font:500 15px Roboto}
.trust div+div{padding-left:24px;border-left:1px solid var(--ln)}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.stat{padding:32px;border-radius:var(--r);background:var(--sf);display:flex;flex-direction:column;min-height:300px}
.stat b{font:var(--nw,600) clamp(56px,6vw,88px)/1 var(--nf,var(--df));letter-spacing:-.03em;color:var(--fg)}
.stat b em{font-style:normal;color:var(--ac)}
.stat p{margin-top:auto;padding-top:28px;color:var(--mut)}
.stat .ey{margin-bottom:28px}
.prob-rows .stats{grid-template-columns:1fr;gap:0}
.prob-rows .stat{background:none;border-radius:0;border-top:1px solid var(--ln);min-height:0;flex-direction:row;align-items:baseline;gap:40px;padding:28px 0}
.prob-rows .stat .ey{width:180px;flex:none;margin:0}.prob-rows .stat b{width:38%;flex:none}.prob-rows .stat p{margin:0;padding:0;max-width:44ch}
.prob-line .stat{background:none;border-left:2px solid var(--ac);border-radius:0;padding:0 0 0 24px;min-height:220px}
.see{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.see figure{position:relative;border-radius:var(--r);overflow:hidden;background:#000;aspect-ratio:4/3.4}
.see img{width:100%;height:100%;object-fit:cover}
.see figure.a img{filter:grayscale(1) contrast(1.1)}
.see figcaption{position:absolute;left:0;right:0;bottom:0;padding:22px 24px;background:linear-gradient(transparent,rgba(0,0,0,.78));color:#fff}
.see figcaption b{display:block;font:500 22px/1.2 Roboto;margin:8px 0 4px}.see figcaption span{font-size:14px;opacity:.85}
.see figcaption .ey{color:#9fd0f5;opacity:1}
.need{margin-top:20px;border-radius:var(--r);padding:40px;background:var(--ac);color:var(--acf);display:grid;grid-template-columns:1.2fr 1fr;gap:40px;align-items:end}
.need p.d{font-size:clamp(26px,3vw,40px)}.need .ey{color:inherit;opacity:.8;margin-bottom:18px}
.plat{display:grid;grid-template-columns:1.1fr 1fr;gap:20px}
.plat .img{border-radius:var(--r);background:#fff;display:flex;align-items:center;justify-content:center;padding:32px;overflow:hidden;position:relative;min-height:420px;border:1px solid var(--ln)}
.plat .img img{width:100%;max-width:640px;mix-blend-mode:multiply}
.plat .img .tag{position:absolute;left:24px;top:22px;font:500 12px 'Roboto Mono';color:#6b737b}
.idx{border-radius:var(--r);border:1px solid var(--ln);overflow:hidden}
.idx .g{padding:22px 24px;border-top:1px solid var(--ln)}.idx .g:first-child{border-top:0}
.idx .g h3{font:500 12px 'Roboto Mono';letter-spacing:.06em;text-transform:uppercase;color:var(--mut);margin-bottom:12px}
.idx .row{display:flex;flex-wrap:wrap;gap:8px}
.chip{display:inline-flex;gap:8px;align-items:baseline;padding:8px 12px;border-radius:999px;background:var(--sf);font-size:14px}
.chip b{font:600 15px Roboto;color:var(--fg)}.chip span{color:var(--mut);font-size:13px}
.plat-list .plat{grid-template-columns:1fr}.plat-list .idx{display:grid;grid-template-columns:repeat(3,1fr)}.plat-list .idx .g{border-top:0;border-left:1px solid var(--ln)}.plat-list .idx .g:first-child{border-left:0}
.plat-list .plat .img{min-height:0;padding:48px}
.meth{display:grid;grid-template-columns:1.25fr 1fr;gap:20px}
.panel{border-radius:var(--r);background:var(--sf);padding:32px;position:relative;overflow:hidden}
.thermo{width:100%;height:auto;overflow:visible}
.thermo .tg line{stroke:var(--ln);stroke-width:1}
.thermo path{fill:none;stroke-width:3;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1}
.thermo .tp1{stroke:var(--ac)}.thermo .tp2{stroke:var(--fg);opacity:.7}
.thermo .st{stroke-width:3}.thermo .leg text,.thermo .tl{font:500 13px 'Roboto Mono';fill:var(--mut)}
.thermo .tmn{stroke:var(--ac);stroke-width:1.5;stroke-dasharray:4 4}
.in .thermo path{animation:draw 2.4s cubic-bezier(.4,0,.2,1) forwards}.in .thermo .tp2{animation-delay:.5s}
.nojs .thermo path{stroke-dashoffset:0}
@keyframes draw{to{stroke-dashoffset:0}}
.form{display:grid;gap:20px}
.fx{border-radius:var(--r);border:1px solid var(--ln);padding:28px}
.fx .eq{font:400 clamp(24px,2.6vw,34px)/1.2 'Roboto Mono',monospace;letter-spacing:-.02em;margin:14px 0 12px}
.fx .eq var{font-style:normal;color:var(--ac)}.fx .eq small{font-size:.45em;color:var(--mut);margin-left:2px}
.fx .nv{display:inline-block;font:500 13px 'Roboto Mono';padding:5px 10px;border-radius:6px;background:var(--sf);color:var(--fg)}
.fx p{font-size:15px;color:var(--mut);margin-top:12px}
.steps3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:20px}
.steps3 div{padding-top:20px;border-top:1px solid var(--ln)}.steps3 b{font:500 13px 'Roboto Mono';color:var(--ac);display:block;margin-bottom:8px}.steps3 p{font-size:15px;color:var(--mut)}
.ev{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.bars{display:grid;gap:22px;margin-top:28px}
.bar{display:grid;grid-template-columns:150px 1fr;gap:16px;align-items:center;font-size:14px}
.bar .tr{position:relative;height:36px;background:linear-gradient(90deg,var(--ln) 1px,transparent 1px) 0 0/20% 100%}
.bar .fl{position:absolute;left:0;top:6px;bottom:6px;width:calc(var(--v)/25*100%);background:var(--ac);border-radius:4px;transform-origin:left;transform:scaleX(0);transition:transform 1.4s cubic-bezier(.2,.7,.2,1)}
.in .bar .fl,.nojs .bar .fl{transform:scaleX(1)}
.bar .ci{position:absolute;top:50%;height:1.5px;background:var(--fg);left:calc(var(--lo)/25*100%);width:calc((var(--hi) - var(--lo))/25*100%)}
.bar .ci::before,.bar .ci::after{content:"";position:absolute;top:-6px;width:1.5px;height:13px;background:var(--fg)}.bar .ci::after{right:0}
.bar .vl{position:absolute;right:0;top:50%;transform:translateY(-50%);font:500 13px 'Roboto Mono'}
.axis{display:flex;justify-content:space-between;margin:10px 0 0 166px;font:400 11px 'Roboto Mono';color:var(--mut)}
.quote{border-radius:var(--r);padding:40px;background:var(--qbg,var(--fg));color:var(--qfg,var(--bg));display:flex;flex-direction:column}
.quote blockquote{font:var(--qw,400) clamp(22px,2.2vw,30px)/1.35 var(--qf,var(--df));letter-spacing:-.01em;margin:24px 0}
.quote .ey{color:inherit;opacity:.7}.quote cite{margin-top:auto;font:400 13px 'Roboto Mono';opacity:.65;font-style:normal}.quote sup{color:inherit}
.th{display:flex;gap:10px;flex-wrap:wrap;margin-top:8px}.th span{font:500 13px 'Roboto Mono';padding:6px 10px;border-radius:6px;box-shadow:inset 0 0 0 1px currentColor;opacity:.85}
.flow{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;counter-reset:f}
.flow .it{border-radius:var(--r);border:1px solid var(--ln);padding:28px;counter-increment:f;display:flex;flex-direction:column;min-height:240px;background:var(--bg)}
.flow .it::before{content:"0" counter(f);font:500 13px 'Roboto Mono';color:var(--ac)}
.flow h3{font:500 20px/1.25 Roboto;margin:auto 0 8px;padding-top:40px}.flow p{font-size:15px;color:var(--mut)}
.hw{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:20px}
.hw>div{border-radius:var(--r);background:#fff;display:flex;align-items:center;gap:28px;padding:28px;color:#383D41;min-height:220px;border:1px solid var(--ln)}
.hw img{height:180px;width:auto;mix-blend-mode:multiply;flex:none}
.hw b{font:500 20px Roboto;display:block;margin-bottom:6px}.hw p{font-size:15px;color:#6b737b}
.ab{display:grid;grid-template-columns:1fr 1fr;gap:64px}
.ab .big{font-size:clamp(28px,3vw,42px);line-height:1.18}
.pill{display:grid;grid-template-columns:1fr 1fr;gap:1px;background:var(--ln);border-radius:var(--r);overflow:hidden;border:1px solid var(--ln)}
.pill div{background:var(--bg);padding:28px;min-height:170px;display:flex;flex-direction:column}.pill b{font:500 13px 'Roboto Mono';color:var(--ac)}.pill p{margin-top:auto;font-weight:500;font-size:18px;line-height:1.3}
.sup{border-radius:calc(var(--r)*1.4);padding:clamp(32px,6vw,80px);background:var(--sbg,var(--sf));display:grid;grid-template-columns:1.3fr 1fr;gap:48px;align-items:end}
.sup h2{font-size:clamp(32px,4.4vw,60px)}.sup .acts{display:flex;flex-wrap:wrap;gap:12px}
footer.f{padding:72px 0 40px;border-top:1px solid var(--ln);font-size:14px}
.fg{display:grid;grid-template-columns:1.2fr 1fr 1fr 2fr;gap:40px}
.fg h4{font:500 12px 'Roboto Mono';letter-spacing:.06em;text-transform:uppercase;color:var(--mut);margin-bottom:14px}
.fg a{display:block;color:var(--mut);margin-bottom:6px}.fg a:hover{color:var(--fg)}
.fg ol{padding-left:18px;color:var(--mut);font-size:12px;line-height:1.5}.fg li{margin-bottom:6px}
.fb{display:flex;justify-content:space-between;margin-top:56px;padding-top:24px;border-top:1px solid var(--ln);color:var(--mut);font-size:12px;gap:20px;flex-wrap:wrap}
.js .rv{opacity:0;transform:translateY(24px);transition:opacity .9s cubic-bezier(.2,.7,.2,1),transform .9s cubic-bezier(.2,.7,.2,1)}
.js .rv.in{opacity:1;transform:none}
.tree path{stroke:var(--tree,var(--ac));stroke-dasharray:1;stroke-dashoffset:1;animation:draw 1.6s cubic-bezier(.4,0,.2,1) forwards;animation-delay:var(--d)}
.sv{position:fixed;left:12px;bottom:12px;z-index:99;font:500 11px/1 'Roboto Mono',monospace;background:#fff;color:#383D41;border:1px solid #E1E8EE;padding:8px 10px;border-radius:6px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;animation-delay:0s!important;transition-duration:.01ms!important}html{scroll-behavior:auto}}
@media(max-width:960px){.top nav{display:none}.sh,.plat,.meth,.ev,.ab,.sup,.need{grid-template-columns:1fr;gap:24px}.stats,.flow{grid-template-columns:1fr 1fr}
.fg{grid-template-columns:1fr 1fr}.trust .c{grid-template-columns:1fr 1fr}.trust div:nth-child(3){border-left:0;padding-left:0}.trust div:nth-child(n+3){border-top:1px solid var(--ln)}
.plat-list .idx{grid-template-columns:1fr}.plat-list .idx .g{border-left:0;border-top:1px solid var(--ln)}.plat-list .idx .g:first-child{border-top:0}}
@media(max-width:640px){.c{padding:0 16px}body{font-size:16px}.stats,.flow,.see,.hw,.steps3,.pill{grid-template-columns:1fr}.stat{min-height:0}.prob-rows .stat{flex-direction:column;gap:10px}.prob-rows .stat b,.prob-rows .stat .ey{width:auto}
.fg{grid-template-columns:1fr}.trust .c{grid-template-columns:1fr}.trust div+div{border-left:0;padding-left:0;border-top:1px solid var(--ln)}.bar{grid-template-columns:1fr;gap:6px}.axis{margin-left:0}
.hw>div{flex-direction:column;align-items:flex-start}.hw img{height:140px}.panel,.need,.quote,.fx{padding:24px}.sh{margin-bottom:36px}.plat .img{min-height:0;padding:20px}.top .btn{display:none}}
"""

JS = r"""
document.documentElement.classList.replace('nojs','js');
(function(){
 var rm=matchMedia('(prefers-reduced-motion:reduce)').matches;
 function count(el){if(el.dataset.done||rm)return;el.dataset.done=1;var t=+el.dataset.n,s=performance.now(),d=1400;
  (function f(n){var p=Math.min(1,(n-s)/d);el.textContent=Math.round(t*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(f)})(s)}
 var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);
  e.target.querySelectorAll('[data-n]').forEach(count)}})},{threshold:.15});
 document.querySelectorAll('.rv').forEach(function(el){io.observe(el)});
})();
"""


# ------------------------------------------------------------------ sections
def topbar():
    links = "".join(f'<a href="{h}">{t}</a>' for t, h in NAV)
    return f'<header class="top"><div class="c"><a href="#">{LOGO}</a><nav>{links}</nav><a class="btn" href="#support">Contact <i>→</i></a></div></header>'


def trust():
    items = [("Abbott", "Worldwide distributor"), ("PressureWire™ X", "Wireless pressure & temperature"),
             ("ESC 2019", "Guideline-recommended indices"), ("Uppsala", "Developed in Sweden")]
    return '<div class="trust"><div class="c">' + "".join(f'<div><b>{a}</b>{b}</div>' for a, b in items) + "</div></div>"


def problem(v):
    return f'''<section class="s prob-{v}" id="problem"><div class="c">
<div class="sh rv"><h2 class="d">Most of the coronary circulation is still unexamined.</h2>
<p>Within interventional cardiology we are well equipped to diagnose and treat epicardial coronary disease. We are less effective with the other 95% of the coronary vasculature – the microcirculation.</p></div>
<div class="stats rv">
<div class="stat"><span class="ey">Of the vasculature</span><b><span data-n="95">95</span><em>%</em></b><p>is microcirculation – beyond the resolution of angiography.</p></div>
<div class="stat"><span class="ey">No obstruction</span><b>30–<span data-n="50">50</span><em>%</em></b><p>of patients presenting with angina have no obstructive coronary artery disease at angiography.<sup>1</sup></p></div>
<div class="stat"><span class="ey">After PCI</span><b>≤<span data-n="30">30</span><em>%</em></b><p>of patients continue to have angina despite successful stent implantation.<sup>2</sup></p></div>
</div></div></section>'''


def see():
    return '''<section class="s" id="see"><div class="c">
<div class="sh rv"><h2 class="d">Do you see the full picture?</h2><p>Angio, FFR, IVUS and OCT resolve the epicardial arteries in detail. The microvascular bed that feeds the myocardium stays out of view.</p></div>
<div class="see rv"><figure class="a"><img src="assets/angio.jpg" alt="Coronary angiogram of the left coronary artery" loading="lazy"><figcaption><span class="ey">Visible · 5%</span><b>Epicardial arteries</b><span>Diagnosed and treated with mature tools.</span></figcaption></figure>
<figure><img src="assets/micro.jpg" alt="Corrosion cast of the coronary microvasculature" loading="lazy"><figcaption><span class="ey">Hidden · 95%</span><b>Microcirculation</b><span>Where many patients' symptoms originate.</span></figcaption></figure></div>
<div class="need rv"><div><span class="ey">The clinical need</span><p class="d">Separate epicardial disease from microvascular dysfunction – at the point of care, in the cath lab.</p></div>
<div><p style="opacity:.85">Goal: a complete diagnosis with a tailored treatment strategy for each patient.</p></div></div>
</div></section>'''


def platform(v):
    groups = {}
    for a, b, g in INDICES:
        groups.setdefault(g, []).append(f'<span class="chip"><b>{a}</b><span>{b}</span></span>')
    idx = "".join(f'<div class="g"><h3>{g}</h3><div class="row">{"".join(c)}</div></div>' for g, c in groups.items())
    return f'''<section class="s plat-{v}" id="platform"><div class="c">
<div class="sh rv"><div><span class="ey">CoroFlow Cardiovascular System</span><h2 class="d" style="margin-top:18px">One platform for epicardial and microvascular physiology.</h2></div>
<p>Designed to communicate with Abbott's wireless PressureWire™ X, CoroFlow is easy to use in daily clinical practice while providing powerful tools for advanced physiology.</p></div>
<div class="plat rv"><div class="img"><span class="tag">CoroFlow in the cath lab</span><img src="assets/lab.jpg" alt="CoroFlow display mounted beside the catheterisation table" loading="lazy"></div>
<div class="idx">{idx}</div></div></div></section>'''


def method():
    return f'''<section class="s" id="method"><div class="c">
<div class="sh rv"><div><span class="ey">Measurements in depth</span><h2 class="d" style="margin-top:18px">Flow, measured by temperature.</h2></div>
<p>A room-temperature saline bolus travels down the artery. CoroFlow detects it at the proximal and distal sensors of the PressureWire and calculates the transit mean time, T<sub>mn</sub> – inversely proportional to coronary flow.<sup>3</sup></p></div>
<div class="meth rv"><div class="panel">{thermo_svg()}
<div class="steps3"><div><b>01 · Inject</b><p>Bolus of room-temperature saline.</p></div><div><b>02 · Detect</b><p>Proximal and distal temperature curves.</p></div><div><b>03 · Calculate</b><p>Transit mean time and derived indices.</p></div></div></div>
<div class="form"><div class="fx"><span class="ey">Microvascular resistance</span><div class="eq">IMR = <var>P<sub>d</sub></var> × <var>T<sub>mn</sub></var></div><span class="nv">Normal ≤ 25</span><p>Static resistance at maximal hyperaemia.<sup>4</sup></p></div>
<div class="fx"><span class="ey">Flow reserve</span><div class="eq">CFR = <var>T<sub>mn</sub></var><small>rest</small> / <var>T<sub>mn</sub></var><small>hyp</small></div><span class="nv">Normal &gt; 2</span><p>Dynamic change in flow from rest to hyperaemia.<sup>3</sup></p></div></div></div>
</div></section>'''


def evidence():
    bars = [("Summary score", 11.7, 5.0, 18.4), ("Physical limitation", 14.5, 7.3, 21.7), ("Angina frequency", 9.3, .5, 18.1)]
    b = "".join(f'<div class="bar"><span>{n}</span><div class="tr"><span class="fl" style="--v:{v}"></span><span class="ci" style="--lo:{lo};--hi:{hi}"></span><span class="vl">+{v}</span></div></div>' for n, v, lo, hi in bars)
    return f'''<section class="s" id="evidence"><div class="c">
<div class="sh rv"><div><span class="ey">Clinical evidence</span><h2 class="d" style="margin-top:18px">A tailored strategy changes outcome.</h2></div>
<p>The CorMicA trial randomised 151 patients with angina and no obstructive disease to stratified medical therapy guided by CFR, IMR and acetylcholine testing – or to standard care with a sham procedure.<sup>5</sup></p></div>
<div class="ev rv"><div class="panel"><span class="ey">CorMicA · 1-year SAQ, between-group difference</span><div class="bars">{b}</div>
<div class="axis"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span><span>25</span></div>
<p class="mut" style="font-size:13px;margin-top:20px">Bars: mean difference in Seattle Angina Questionnaire units, favouring stratified therapy (p = 0.001, &lt; 0.001, 0.040). Lines: 95% CI. Adapted from Berry, AHA 2019.<sup>7</sup></p></div>
<div class="quote"><span class="ey">ESC Guidelines · Chronic coronary syndromes 2019</span>
<blockquote>“Guidewire-based CFR and/or microcirculatory resistance measurements should be considered in patients with persistent symptoms, but coronary arteries that are either angiographically normal or have moderate stenoses with preserved iwFR/FFR.”</blockquote>
<div class="th"><span>CFR &lt; 2.0</span><span>IMR ≥ 25</span><span>→ treat the dominant mechanism</span></div><cite style="margin-top:28px">Knuuti J et al. Eur Heart J. 2020.<sup>6</sup></cite></div></div>
</div></section>'''


def integration():
    its = [("Wireless lab integration", "No cables to the table. Installation with no lab downtime."),
           ("DICOM worklist & PACS", "Patient scheduling in, studies archived alongside angio."),
           ("Automated data management", "Study-level indexing, filtering and anonymised export."),
           ("Mobility", "Multi-room use, touch screen, rechargeable.")]
    f = "".join(f'<div class="it"><h3>{a}</h3><p>{b}</p></div>' for a, b in its)
    return f'''<section class="s" id="integration"><div class="c">
<div class="sh rv"><div><span class="ey">Lab integration</span><h2 class="d" style="margin-top:18px">Built for the workflow of a busy cath lab.</h2></div>
<p>Optimal workflow and PressureWire utilisation – in the control room, at the table, or on a research workstation.</p></div>
<div class="flow rv">{f}</div>
<div class="hw rv"><div><img src="assets/cart.jpg" alt="CoroFlow on a mobile cart" loading="lazy"><span><b>Mobile cart</b><p>Moves between rooms on a single charge.</p></span></div>
<div><img src="assets/laptop.jpg" alt="CoroFlow software running on a laptop" loading="lazy" style="height:auto;width:min(46%,260px)"><span><b>Research flexibility</b><p>Laptop, Surface or workstation – used outside the patient environment (&gt;1.5 m).</p></span></div></div>
</div></section>'''


def about():
    pil = [("01", "Deep market and scientific knowledge in coronary diagnostics"), ("02", "Large scientific and clinical network"),
           ("03", "Rapid development cycles"), ("04", "Dedication to quality")]
    p = "".join(f'<div><b>{a}</b><p>{b}</p></div>' for a, b in pil)
    return f'''<section class="s" id="about"><div class="c"><div class="ab rv">
<div><span class="ey">About Coroventis</span><p class="d big" style="margin-top:20px">We bridge the gap between researchers and the medical device industry.</p>
<p class="mut" style="margin-top:24px;max-width:50ch">Coroventis Research is an independent, privately held company in Uppsala, Sweden, focused on innovative cardiovascular research tools and product development. The CoroFlow Research Solution is a platform for rapid development of new diagnostic methods in coronary and microvascular physiology.</p></div>
<div class="pill">{p}</div></div></div></section>'''


def support():
    return '''<section class="s" id="support" style="border-top:0;padding-top:0"><div class="c"><div class="sup rv">
<div><span class="ey">Ordering & support</span><h2 class="d" style="margin-top:18px">Abbott Medical distributes CoroFlow worldwide.</h2>
<p class="mut" style="margin-top:18px;max-width:50ch">Contact your local Abbott representative for ordering, product information and support.</p></div>
<div class="acts"><a class="btn" href="https://www.cardiovascular.abbott/" rel="noopener">Contact Abbott <i>↗</i></a><a class="btn gh" href="#">Instructions for use</a><a class="btn gh" href="mailto:info@coroventis.com">info@coroventis.com</a></div>
</div></div></section>'''


def footer(photo=False):
    refs = "".join(f"<li>{r}</li>" for r in REFS)
    nav = "".join(f'<a href="{h}">{t}</a>' for t, h in NAV)
    credit = " · Photography: Pexels" if photo else ""
    return f'''<footer class="f"><div class="c"><div class="fg">
<div>{LOGO}<p class="mut" style="margin-top:18px;font-size:14px">Innovative cardiovascular research tools from Uppsala, Sweden.</p></div>
<div><h4>Site</h4>{nav}</div><div><h4>Contact</h4><p class="mut">Coroventis AB<br>Ulls väg 29 A<br>756 51 Uppsala, Sweden</p><a href="mailto:info@coroventis.com" style="margin-top:10px">info@coroventis.com</a></div>
<div><h4>References</h4><ol>{refs}</ol></div></div>
<div class="fb"><span>© Coroventis Research AB{credit}</span><span>PressureWire is a trademark of Abbott.</span></div></div></footer>'''


# ------------------------------------------------------------------ registry
S = []


def style(title, note, tokens, prob="cards", plat="split", dark=False, photo=False):
    def deco(fn):
        S.append(dict(title=title, note=note, tokens=tokens, prob=prob, plat=plat, dark=dark, photo=photo, hero=fn))
        return fn
    return deco


DARK = "--bg:#0b0f14;--fg:#eef2f5;--mut:#8a949d;--ln:#1f2730;--sf:#121820;--ac:#4da3e6;--acf:#06121d;--qbg:#eef2f5;--qfg:#0b0f14;--sbg:#121820;"


def hero_wrap(inner, cls=""):
    return f'<section class="hero {cls}">{inner}</section>'


def render(i, s):
    css, hero = s["hero"]()
    body = (topbar() + hero + trust() + problem(s["prob"]) + see() + platform(s["plat"]) + method() + evidence()
            + integration() + about() + support() + footer(s["photo"]))
    html = f'''<!doctype html><html lang="en" class="nojs"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Coroventis · {s["title"]}</title><meta name="description" content="CoroFlow – epicardial and microvascular physiology in the cath lab.">{FONTS}
<style>{BASE}:root{{{s["tokens"]}}}{css}</style></head><body class="{"dark" if s["dark"] else ""}">{body}
<a class="sv" href="index.html">{i:02d} · {s["title"]} ↩</a><script>{JS}</script></body></html>'''
    (OUT / f"{i:02d}.html").write_text(html, encoding="utf-8")


# 01 ---------------------------------------------------------------
@style("Kärlträd", "Mörk, ett kärlnät ritas fram i hero. Lugn, vetenskaplig och tekniskt exakt.", DARK + "--df:Roboto;--dw:300;--dt:-.035em;", dark=True)
def h01():
    css = """.hero{position:relative;min-height:calc(100vh - 68px);display:flex;align-items:center;overflow:hidden}
.hero .tree{position:absolute;right:-4%;top:0;height:100%;width:62%;--tree:#4da3e6}
.hero::before{content:"";position:absolute;inset:0;background:radial-gradient(55% 70% at 78% 60%,rgba(28,117,188,.2),transparent 70%)}
.hero .c{position:relative;width:100%}.hero h1{font-size:clamp(48px,7.4vw,112px);max-width:11ch}.hero h1 b{font-weight:500}
.hero p{font-size:19px;color:var(--mut);max-width:44ch;margin:28px 0 36px}.hero .acts{display:flex;gap:12px;flex-wrap:wrap}
.hero .meta{position:absolute;right:32px;bottom:28px;font:500 12px 'Roboto Mono';color:var(--mut)}
@media(max-width:760px){.hero .tree{width:130%;right:-50%;opacity:.35}.hero .meta{display:none}}"""
    return css, hero_wrap(f'''{vessel_tree(seed=11, w=800, h=900, x=520, y=900, length=200, depth=10, width=16)}
<div class="c"><span class="ey">CoroFlow Cardiovascular System</span><h1 class="d" style="margin-top:24px">See the <b>full picture</b> of coronary disease.</h1>
<p>{H_TXT}</p><div class="acts"><a class="btn" href="#platform">Explore CoroFlow <i>→</i></a><a class="btn gh" href="#evidence">Clinical evidence</a></div></div>
<div class="meta">Schematic · coronary microvascular tree</div>''')


# 02 ---------------------------------------------------------------
@style("Katlab", "Produkten i sin miljö är hero, med etiketter på det som spelar roll.", "--sf:#f3f6f9;--dt:-.03em;", prob="rows")
def h02():
    css = """.hero{padding:72px 0 0;overflow:hidden}
.hero .hd{display:grid;grid-template-columns:1.2fr 1fr;gap:48px;align-items:end}
.hero h1{font-size:clamp(44px,6vw,88px)}.hero p{font-size:19px;color:var(--mut)}
.hero .acts{display:flex;gap:12px;margin-top:28px;flex-wrap:wrap}
.stage{position:relative;margin-top:56px;background:linear-gradient(#fff,#eaf0f5);border-radius:24px;padding:48px 6% 8px;border:1px solid var(--ln)}
.stage img{width:100%;max-width:960px;margin:0 auto;mix-blend-mode:multiply}
.co{position:absolute;font:500 13px/1.35 'Roboto Mono';color:#383D41;display:flex;gap:10px;align-items:flex-start;background:#fff;padding:10px 14px;border-radius:10px;box-shadow:0 8px 24px rgba(20,40,60,.08)}
.co::before{content:"";width:8px;height:8px;background:var(--ac);transform:rotate(45deg);margin-top:5px;flex:none}
.co span{color:var(--mut);display:block;font-weight:400}
@media(max-width:860px){.hero .hd{grid-template-columns:1fr}.co{display:none}}"""
    return css, hero_wrap(f'''<div class="c"><div class="hd"><div><span class="ey">Coronary physiology platform</span><h1 class="d" style="margin-top:20px">Complete cardiac characterisation at the table.</h1></div>
<div><p>{H_TXT}</p><div class="acts"><a class="btn" href="#platform">See the platform <i>→</i></a><a class="btn gh" href="#method">How it measures</a></div></div></div>
<div class="stage rv"><img src="assets/lab.jpg" alt="CoroFlow integrated in a catheterisation laboratory">
<div class="co" style="left:3%;top:8%"><div>Touch display<span>Boom-mounted or mobile</span></div></div>
<div class="co" style="right:4%;top:14%"><div>Wireless<span>PressureWire™ X link</span></div></div>
<div class="co" style="left:34%;bottom:10%"><div>No cables<span>Zero lab downtime</span></div></div></div></div>''')


# 03 ---------------------------------------------------------------
@style("95", "Ett enda tal fyller hero, med angiogrammet synligt genom siffrorna.", "--df:'Roboto Condensed';--dw:800;--dt:-.04em;--nf:'Roboto Condensed';--nw:800;--sf:#f1f4f7;", prob="line")
def h03():
    css = """.hero{padding:40px 0 80px;overflow:hidden}
.n95{font:800 clamp(200px,42vw,620px)/.8 'Roboto Condensed';letter-spacing:-.06em;background:url(assets/angio.jpg) 50% 40%/cover;-webkit-background-clip:text;background-clip:text;color:transparent;filter:grayscale(1) contrast(1.5);margin:8px 0 0 -.04em}
.hero .row{display:grid;grid-template-columns:1fr 1fr auto;gap:40px;margin-top:24px;border-top:2px solid var(--fg);padding-top:24px;align-items:start}
.hero h1{font-size:clamp(28px,3vw,44px);line-height:1.05}.hero p{color:var(--mut)}
@media(max-width:760px){.hero .row{grid-template-columns:1fr;gap:20px}}"""
    return css, hero_wrap('''<div class="c"><span class="ey">Percent of the coronary vasculature</span><div class="n95" aria-label="95%">95%</div>
<div class="row"><h1 class="d">is microcirculation. Do you see it?</h1><p>Angio, FFR, IVUS and OCT examine the epicardial 5%. CoroFlow adds the rest – flow, resistance and reserve.</p>
<a class="btn" href="#platform">Explore CoroFlow <i>→</i></a></div></div>''')


# 04 ---------------------------------------------------------------
@style("Termodilution", "Mörkblå med monospace. Hero är själva mätningen: två temperaturkurvor och värden.", "--bg:#07182a;--fg:#e9f1f8;--mut:#8aa1b6;--ln:#173049;--sf:#0c2238;--ac:#5bb2f0;--acf:#07182a;--qbg:#e9f1f8;--qfg:#07182a;--sbg:#0c2238;--df:'Roboto Mono';--dw:400;--dt:-.05em;--nf:'Roboto Mono';--nw:400;", dark=True, plat="list")
def h04():
    css = """.hero{padding:72px 0 104px}.hero .g{display:grid;grid-template-columns:1fr 1.25fr;gap:56px;align-items:center}
.hero h1{font-size:clamp(40px,5vw,72px)}.hero p{color:var(--mut);margin:24px 0 32px;max-width:44ch}
.mon{border:1px solid var(--ln);border-radius:16px;background:#0a1f34;padding:24px}
.mon .bar{display:flex;justify-content:space-between;font:500 12px 'Roboto Mono';color:var(--mut);margin-bottom:12px;gap:12px}
.mon .bar i{font-style:normal;color:#5bb2f0}.mon .bar i::before{content:"● ";animation:blink 1.4s infinite}
@keyframes blink{50%{opacity:.2}}
.mon .ro{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid var(--ln);margin-top:16px}
.mon .ro div{padding:16px 0 0;font:400 12px 'Roboto Mono';color:var(--mut)}.mon .ro b{display:block;font:400 30px 'Roboto Mono';color:var(--fg);margin-top:4px}
.mon .thermo path{animation:draw 2.4s cubic-bezier(.4,0,.2,1) .3s forwards}.mon .thermo .tp2{animation-delay:.9s}
@media(max-width:900px){.hero .g{grid-template-columns:1fr}}"""
    return css, hero_wrap(f'''<div class="c"><div class="g"><div><span class="ey">Bolus thermodilution</span><h1 class="d" style="margin-top:20px">Measure the flow you cannot see.</h1>
<p>{H_TXT}</p><a class="btn" href="#method">How it works <i>→</i></a></div>
<div class="mon"><div class="bar"><span>Schematic · hyperaemia</span><i>Thermodilution</i></div>{thermo_svg()}
<div class="ro"><div>Index<b>IMR</b></div><div>Normal<b>≤25</b></div><div>CFR normal<b>&gt;2</b></div></div></div></div></div>''')


# 05 ---------------------------------------------------------------
@style("Jämför", "Ett reglage i hero: dra mellan angiogrammet och mikrocirkulationen bakom det.", "--dt:-.03em;")
def h05():
    css = """.hero{padding:72px 0 104px}.hero .hd{text-align:center;max-width:860px;margin:0 auto 48px}
.hero h1{font-size:clamp(44px,6vw,88px)}.hero p{color:var(--mut);font-size:19px;margin-top:20px}
.cmp{position:relative;aspect-ratio:16/8;border-radius:24px;overflow:hidden;background:#000;--x:50%;user-select:none}
.cmp img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.cmp .a{filter:grayscale(1) contrast(1.15);clip-path:inset(0 calc(100% - var(--x)) 0 0)}
.cmp .h{position:absolute;top:0;bottom:0;left:var(--x);width:2px;background:#fff;transform:translateX(-1px);pointer-events:none}
.cmp .h::after{content:"↔";position:absolute;top:50%;left:50%;width:52px;height:52px;margin:-26px 0 0 -26px;border-radius:50%;background:#fff;color:#1c75bc;display:grid;place-items:center;font-size:20px;box-shadow:0 6px 24px rgba(0,0,0,.25)}
.cmp input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:ew-resize;margin:0}
.cmp .l{position:absolute;top:20px;font:500 12px 'Roboto Mono';color:#fff;background:rgba(0,0,0,.5);padding:6px 10px;border-radius:6px;pointer-events:none}
.hero .acts{display:flex;justify-content:center;gap:12px;margin-top:32px;flex-wrap:wrap}
@media(max-width:640px){.cmp{aspect-ratio:4/5}}"""
    return css, hero_wrap('''<div class="c"><div class="hd"><span class="ey">Epicardial vs microvascular</span><h1 class="d" style="margin-top:20px">Do you see the full picture?</h1>
<p>Angiography shows the arteries. The disease may sit in the 95% beneath them. Drag to compare.</p></div>
<div class="cmp"><img src="assets/micro.jpg" alt="Coronary microvasculature"><img class="a" src="assets/angio.jpg" alt="Coronary angiogram"><span class="h"></span>
<span class="l" style="left:20px">Angiography</span><span class="l" style="right:20px">Microcirculation</span>
<input type="range" min="0" max="100" value="50" aria-label="Compare angiogram and microcirculation" oninput="this.parentNode.style.setProperty('--x',this.value+'%')"></div>
<div class="acts"><a class="btn" href="#platform">Explore CoroFlow <i>→</i></a><a class="btn gh" href="#evidence">Clinical evidence</a></div></div>''')


# 06 ---------------------------------------------------------------
@style("Tidskrift", "Redaktionell med Roboto Serif: tidskriftsuppslag, lång ingress och läsbredd.", "--df:'Roboto Serif';--dw:300;--dt:-.02em;--qf:'Roboto Serif';--qw:300;--nf:'Roboto Serif';--nw:300;--bg:#fbfcfc;--sf:#f1f4f6;--r:4px;", prob="rows", plat="list")
def h06():
    css = """.hero{padding:72px 0 88px}.hero .g{display:grid;grid-template-columns:1.3fr 1fr;gap:64px;align-items:start}
.hero .vol{display:flex;justify-content:space-between;font:500 12px 'Roboto Mono';color:var(--mut);border-bottom:1px solid var(--fg);padding-bottom:14px;margin-bottom:48px;text-transform:uppercase;letter-spacing:.06em;gap:16px}
.hero h1{font-size:clamp(48px,6.6vw,104px);line-height:.98}.hero h1 i{color:var(--ac)}
.hero .lede{font:300 22px/1.5 'Roboto Serif';margin-top:32px;max-width:36ch}
.hero figure img{width:100%;aspect-ratio:3/4;object-fit:cover;filter:grayscale(1) contrast(1.1)}
.hero figcaption{font:400 13px/1.45 Roboto;color:var(--mut);margin-top:12px;border-top:1px solid var(--ln);padding-top:10px}
@media(max-width:860px){.hero .g{grid-template-columns:1fr}}"""
    return css, hero_wrap('''<div class="c"><div class="vol"><span>Coroventis · Coronary physiology</span><span>Uppsala, Sweden</span></div><div class="g"><div>
<h1 class="d">The other <i>ninety-five</i> percent.</h1><p class="lede">Between 30 and 50% of patients with angina have no obstructive disease at angiography. Their answer lies in the microcirculation.<sup>1</sup></p>
<div style="margin-top:36px"><a class="btn" href="#problem">Read on <i>↓</i></a></div></div>
<figure><img src="assets/angio.jpg" alt="Coronary angiogram"><figcaption>Fig. 1 – Left coronary angiogram. The epicardial arteries are sharp; the microvascular bed is below resolution.</figcaption></figure></div></div>''')


# 07 ---------------------------------------------------------------
@style("Operationssal", "Dokumentärt foto från ett ingrepp i fullbredd, mörk palett och korta, tunga rubriker.", DARK + "--dw:700;--dt:-.035em;", dark=True, photo=True, prob="rows")
def h07():
    css = """.hero{position:relative;height:calc(100vh - 68px);min-height:600px;overflow:hidden}
.hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform:scale(1.06);animation:kb 18s ease-out forwards}
@keyframes kb{to{transform:scale(1)}}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,#0b0f14 0,rgba(11,15,20,.6) 45%,rgba(11,15,20,.25))}
.hero .c{position:absolute;left:0;right:0;bottom:64px;z-index:2}.hero h1{font-size:clamp(46px,8vw,124px);max-width:12ch}
.hero .b{display:flex;justify-content:space-between;align-items:end;gap:32px;margin-top:32px;flex-wrap:wrap}.hero p{max-width:46ch;color:#c4ccd3;font-size:18px}"""
    return css, hero_wrap(f'''<img src="assets/px-3376790.jpg" alt="Interventional team during a procedure"><div class="c"><span class="ey">For the interventional cardiologist</span>
<h1 class="d" style="margin-top:20px">Answers before the patient leaves the table.</h1><div class="b"><p>{H_TXT}</p><a class="btn" href="#platform">Explore CoroFlow <i>→</i></a></div></div>''')


# 08 ---------------------------------------------------------------
@style("Index", "Alla elva index som ett interaktivt periodiskt system direkt i hero.", "--dt:-.03em;--bg:#f5f7f9;--sf:#fff;--nf:'Roboto Mono';--nw:500;")
def h08():
    tiles = "".join(f'<div class="tl t-{g[0].lower()}"><span>{g}</span><b>{a}</b><em>{b}</em></div>' for a, b, g in INDICES)
    css = """.hero{padding:72px 0 104px}.hero .g{display:grid;grid-template-columns:1fr 1.4fr;gap:56px;align-items:center}
.hero h1{font-size:clamp(40px,5vw,76px)}.hero p{color:var(--mut);margin:22px 0 30px;font-size:18px}
.pt{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.tl{background:#fff;border-radius:12px;padding:16px;min-height:122px;display:flex;flex-direction:column;border:1px solid var(--ln);transition:transform .25s,box-shadow .25s,border-color .25s}
.tl:hover{transform:translateY(-3px);box-shadow:0 12px 30px rgba(28,117,188,.14);border-color:var(--ac)}
.tl span{font:500 10px 'Roboto Mono';text-transform:uppercase;letter-spacing:.06em;color:var(--mut)}
.tl b{font:500 26px/1 'Roboto Mono';margin:auto 0 6px;letter-spacing:-.03em}.tl em{font-style:normal;font-size:12px;color:var(--mut);line-height:1.3}
.t-m{background:#1c75bc;border-color:#1c75bc;color:#fff}.t-m span,.t-m em{color:#d3e7f7}
.t-v{background:#383D41;border-color:#383D41;color:#fff}.t-v span,.t-v em{color:#c2c9cf}
@media(max-width:960px){.hero .g{grid-template-columns:1fr}}@media(max-width:520px){.pt{grid-template-columns:repeat(2,1fr)}}"""
    return css, hero_wrap(f'''<div class="c"><div class="g"><div><span class="ey">Complete cardiac characterisation</span><h1 class="d" style="margin-top:20px">Eleven indices. One wire. One platform.</h1>
<p>Epicardial, microvascular and ventricular physiology from Abbott's PressureWire™ X – calculated by CoroFlow.</p><a class="btn" href="#method">How it measures <i>→</i></a></div>
<div class="pt">{tiles}</div></div></div>''')


# 09 ---------------------------------------------------------------
@style("Löpband", "Indexen rullar i stora band i varsin riktning under en lugn rubrik.", "--dt:-.03em;", prob="line", plat="list")
def h09():
    names = "".join(f"<span>{a}</span><span class='sep'>◆</span>" for a, _, _ in INDICES)
    css = """.hero{padding:80px 0 56px;overflow:hidden}.hero .c{text-align:center}
.hero h1{font-size:clamp(44px,6.4vw,96px);max-width:14ch;margin:20px auto 0}.hero p{color:var(--mut);font-size:19px;max-width:52ch;margin:24px auto 32px}
.mq{margin-top:72px;display:grid;gap:4px}
.mq div{white-space:nowrap;font:700 clamp(56px,9vw,130px)/1.05 'Roboto Condensed';letter-spacing:-.02em;text-transform:uppercase;display:flex;width:max-content;animation:mq 50s linear infinite}
.mq div:nth-child(2){animation-direction:reverse;color:transparent;-webkit-text-stroke:1.5px var(--ac)}
.mq span{padding-right:.35em}.mq .sep{font-size:.3em;align-self:center;color:var(--ac);-webkit-text-stroke:0}
@keyframes mq{to{transform:translateX(-50%)}}"""
    return css, hero_wrap(f'''<div class="c"><span class="ey">CoroFlow Cardiovascular System</span><h1 class="d">Every index the coronary circulation can give you.</h1>
<p>{H_TXT}</p><a class="btn" href="#platform">Explore CoroFlow <i>→</i></a></div>
<div class="mq" aria-hidden="true"><div>{names}{names}</div><div>{names}{names}</div></div>''')


# 10 ---------------------------------------------------------------
@style("Formel", "Formeln för IMR i jätteformat, med varje term förklarad som i en lärobok.", "--dw:400;--dt:-.03em;--nf:'Roboto Mono';--nw:400;")
def h10():
    css = """.hero{padding:80px 0 104px}.eqb{display:flex;flex-wrap:wrap;align-items:flex-start;gap:clamp(12px,2.4vw,36px);font:400 clamp(60px,11vw,176px)/1 'Roboto Mono';letter-spacing:-.05em;margin:40px 0 24px}
.eqb .t{display:flex;flex-direction:column}.eqb .t small{font:400 13px/1.45 'Roboto Mono';letter-spacing:0;color:var(--mut);border-top:1px solid var(--ln);padding-top:10px;margin-top:16px;max-width:22ch}
.eqb .t.a{color:var(--ac)}.eqb sub{font-size:.4em}.eqb .op{color:var(--mut)}
.hero .b{display:grid;grid-template-columns:1fr 1fr;gap:48px;border-top:1px solid var(--fg);padding-top:32px;margin-top:40px}
.hero h1{font-size:clamp(30px,3.4vw,48px)}.hero p{color:var(--mut)}
@media(max-width:760px){.hero .b{grid-template-columns:1fr}}"""
    return css, hero_wrap(f'''<div class="c"><span class="ey">Index of microcirculatory resistance</span>
<div class="eqb"><div class="t">IMR<small>Resistance of the microvascular bed. Normal ≤ 25.</small></div><span class="op">=</span>
<div class="t a"><span>P<sub>d</sub></span><small>Distal coronary pressure at maximal hyperaemia.</small></div><span class="op">×</span>
<div class="t a"><span>T<sub>mn</sub></span><small>Transit mean time of a saline bolus, by thermodilution.</small></div></div>
<div class="b"><h1 class="d">The microcirculation, quantified at the table.</h1><div><p>{H_TXT}</p><div style="margin-top:24px"><a class="btn" href="#method">Measurements in depth <i>→</i></a></div></div></div></div>''')


# 11 ---------------------------------------------------------------
@style("Blått", "Hela hero i profilblått med ett vitt kärlnät som ritas fram. Självsäkert och enkelt.", "--dt:-.035em;")
def h11():
    css = """.hero{position:relative;background:#1c75bc;color:#fff;min-height:calc(100vh - 68px);display:flex;align-items:flex-end;overflow:hidden;padding-bottom:72px}
.hero .tree{position:absolute;inset:0;width:100%;height:100%;--tree:rgba(255,255,255,.7)}
.hero .c{position:relative;width:100%}.hero .ey{color:#d3e7f7}.hero h1{font-size:clamp(56px,9vw,140px);max-width:10ch}
.hero .b{display:flex;justify-content:space-between;align-items:end;gap:32px;margin-top:32px;flex-wrap:wrap}.hero p{max-width:44ch;font-size:19px;color:#e6f1fa}
.hero .btn{background:#fff;color:#1c75bc}"""
    return css, hero_wrap(f'''{vessel_tree(seed=3, w=1400, h=800, x=1400, y=360, ang=180, length=250, depth=10, width=14)}
<div class="c"><span class="ey">Coronary microcirculation</span><h1 class="d" style="margin-top:20px">See all of it.</h1>
<div class="b"><p>{H_TXT}</p><a class="btn" href="#platform">Explore CoroFlow <i>→</i></a></div></div>''')


# 12 ---------------------------------------------------------------
@style("Romben", "Logotypens romb som designsystem: rombrutnät och en rombformad bildmask.", "--dt:-.03em;--r:3px;", prob="line")
def h12():
    css = """.hero{position:relative;padding:96px 0 120px;overflow:hidden}
.hero::before{content:"";position:absolute;inset:0;background-image:linear-gradient(45deg,var(--ln) 1px,transparent 1px),linear-gradient(-45deg,var(--ln) 1px,transparent 1px);background-size:56px 56px;-webkit-mask-image:radial-gradient(70% 80% at 70% 50%,#000,transparent);mask-image:radial-gradient(70% 80% at 70% 50%,#000,transparent)}
.hero .g{position:relative;display:grid;grid-template-columns:1.1fr 1fr;gap:48px;align-items:center}
.hero h1{font-size:clamp(44px,6vw,92px)}.hero p{color:var(--mut);font-size:19px;margin:24px 0 32px;max-width:44ch}
.dm{position:relative;aspect-ratio:1;max-width:520px;margin:auto;width:100%}
.dm>div{position:absolute;inset:15%;transform:rotate(45deg);overflow:hidden;border-radius:6px}
.dm img{position:absolute;inset:-21%;width:142%;height:142%;max-width:none;object-fit:cover;transform:rotate(-45deg)}
.dm i{position:absolute;inset:6%;border:1.5px solid var(--ac);transform:rotate(45deg);animation:spin 60s linear infinite}
.dm i+i{inset:1%;border-color:var(--ln);animation-direction:reverse}
@keyframes spin{to{transform:rotate(405deg)}}
@media(max-width:860px){.hero .g{grid-template-columns:1fr}.dm{max-width:340px}}"""
    return css, hero_wrap(f'''<div class="c"><div class="g"><div><span class="ey">Coroventis</span><h1 class="d" style="margin-top:20px">Precision in the smallest vessels.</h1>
<p>{H_TXT}</p><a class="btn" href="#platform">Explore CoroFlow <i>→</i></a></div>
<div class="dm"><i></i><i></i><div><img src="assets/micro.jpg" alt="Coronary microvasculature"></div></div></div></div>''')


# 13 ---------------------------------------------------------------
@style("Data", "Mörk mjukvarukänsla: gränssnittet på skärm med svävande tröskelvärden.", DARK + "--bg:#0e1114;--sf:#151a1f;--ln:#232a31;--dt:-.035em;", dark=True, plat="list")
def h13():
    css = """.hero{padding:72px 0 104px;overflow:hidden}.hero .hd{max-width:820px}
.hero h1{font-size:clamp(44px,6vw,92px)}.hero p{color:var(--mut);font-size:19px;margin:24px 0 32px;max-width:48ch}
.sc{position:relative;margin-top:48px;display:grid;place-items:center;padding:72px 0}
.sc::before{content:"";position:absolute;inset:0;background:radial-gradient(45% 60% at 50% 50%,rgba(77,163,230,.22),transparent 70%)}
.sc .lp{position:relative;background:#fff;border-radius:20px;padding:28px 40px;width:min(560px,100%)}.sc .lp img{width:100%;mix-blend-mode:multiply}
.fl{position:absolute;background:#151a1f;border:1px solid #2a333c;border-radius:12px;padding:14px 16px;font:400 12px 'Roboto Mono';color:#8a949d;animation:fl 6s ease-in-out infinite}
.fl b{display:block;font:500 22px 'Roboto Mono';color:#eef2f5;margin-top:4px}.fl b em{font-style:normal;color:#4da3e6}
@keyframes fl{50%{transform:translateY(-8px)}}
@media(max-width:860px){.fl{display:none}}"""
    return css, hero_wrap('''<div class="c"><div class="hd"><span class="ey">CoroFlow software</span><h1 class="d" style="margin-top:20px">Physiology, captured as data.</h1>
<p>Indices at the table. Automated study management, DICOM worklist and PACS storage behind it.</p><a class="btn" href="#integration">Lab integration <i>→</i></a></div>
<div class="sc"><div class="lp"><img src="assets/laptop.jpg" alt="CoroFlow software on a laptop"></div>
<div class="fl" style="left:6%;top:16%">CFR threshold<b><em>&lt;</em> 2.0</b></div>
<div class="fl" style="right:6%;top:10%;animation-delay:-2s">IMR threshold<b><em>≥</em> 25</b></div>
<div class="fl" style="left:12%;bottom:6%;animation-delay:-4s">Archive<b>DICOM · PACS</b></div>
<div class="fl" style="right:11%;bottom:12%;animation-delay:-3s">Link<b>Wireless</b></div></div></div>''')


# 14 ---------------------------------------------------------------
@style("Zoom", "Angiogrammet zoomar in medan du scrollar, från kärlträd till mikrocirkulation.", DARK + "--dw:300;--dt:-.035em;", dark=True)
def h14():
    css = """.zh{height:260vh;position:relative}
.zs{position:sticky;top:68px;height:calc(100vh - 68px);overflow:hidden;display:grid;place-items:center}
.zs .l{position:absolute;inset:0;transform-origin:62% 42%;will-change:transform}
.zs .l img{width:100%;height:100%;object-fit:cover}
.zs .l1 img{filter:grayscale(1) invert(1) contrast(1.2) brightness(.7)}
.zs .l2{opacity:0}
.zs::after{content:"";position:absolute;inset:0;background:radial-gradient(transparent 25%,rgba(11,15,20,.88))}
.zs .t{position:relative;z-index:2;text-align:center;padding:0 16px}
.zs h1{font-size:clamp(46px,7vw,110px)}.zs h1 b{font-weight:500}.zs p{color:#d0d6db;max-width:44ch;margin:20px auto 0;font-size:18px}
.zs .k{position:absolute;bottom:28px;left:0;right:0;z-index:2;display:flex;justify-content:center;gap:32px;font:500 12px 'Roboto Mono';color:#8a949d}
.zs .k span{transition:color .3s}.zs .k span.on{color:#4da3e6}"""
    js = """<script>(function(){var h=document.querySelector('.zh'),l1=document.querySelector('.l1'),l2=document.querySelector('.l2'),k=document.querySelectorAll('.zs .k span'),t=document.querySelectorAll('.zs .t');
function u(){var r=h.getBoundingClientRect(),p=Math.min(1,Math.max(0,-r.top/(r.height-innerHeight))),f=Math.min(1,Math.max(0,(p-.45)/.3));
l1.style.transform='scale('+(1+p*5)+')';l1.style.opacity=1-f;l2.style.opacity=f;l2.style.transform='scale('+(1.4-p*.4)+')';
var i=p<.33?0:p<.66?1:2;k.forEach(function(e,j){e.classList.toggle('on',j==i)});t[0].style.display=p<.5?'':'none';t[1].style.display=p<.5?'none':''}
addEventListener('scroll',u,{passive:true});u()})();</script>"""
    return css, f'''<section class="zh"><div class="zs"><div class="l l1"><img src="assets/angio.jpg" alt=""></div><div class="l l2"><img src="assets/micro.jpg" alt=""></div>
<div class="t"><span class="ey">Scroll to zoom</span><h1 class="d" style="margin-top:18px">The arteries are <b>5%</b>.</h1><p>Angiography stops here. Keep going.</p></div>
<div class="t" style="display:none"><span class="ey">Microcirculation</span><h1 class="d" style="margin-top:18px">This is the <b>other 95%</b>.</h1><p>{H_TXT}</p></div>
<div class="k"><span class="on">1× Angio</span><span>4× Limit</span><span>∞ Microvascular</span></div></div></section>{js}'''


# 15 ---------------------------------------------------------------
@style("Sensorn", "Tryckguidewiren som teknisk illustration med de tre sensorerna utmärkta.", "--dt:-.03em;--sf:#f2f5f8;", prob="rows")
def h15():
    css = """.hero{padding:80px 0 80px;overflow:hidden}.hero .hd{display:grid;grid-template-columns:1.2fr 1fr;gap:48px;align-items:end}
.hero h1{font-size:clamp(44px,6vw,88px)}.hero p{color:var(--mut);font-size:19px}
.wire{width:100%;margin-top:48px;overflow:visible}
.wire .wb{fill:none;stroke:#383D41;stroke-width:7;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;animation:draw 2s cubic-bezier(.4,0,.2,1) forwards}
.wire .sn circle{fill:#fff;stroke:#1c75bc;stroke-width:3;opacity:0;animation:pop .5s 1.8s forwards}
.wire .lb{opacity:0;animation:pop .6s 2.2s forwards}.wire .lb line{stroke:#1c75bc;stroke-width:1.2}.wire .lb text{font:500 15px 'Roboto Mono';fill:#383D41}
@keyframes pop{to{opacity:1}}
.spec{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid var(--fg);margin-top:40px}
.spec div{padding:20px 0;font:400 13px 'Roboto Mono';color:var(--mut)}.spec b{display:block;font:500 28px Roboto;color:var(--fg);margin-bottom:4px;letter-spacing:-.02em}
@media(max-width:760px){.hero .hd{grid-template-columns:1fr}.spec{grid-template-columns:1fr 1fr}.wire .lb text{font-size:24px}}"""
    return css, hero_wrap(f'''<div class="c"><div class="hd"><div><span class="ey">Abbott PressureWire™ X + CoroFlow</span><h1 class="d" style="margin-top:20px">Three sensors. The whole circulation.</h1></div>
<p>Proximal temperature, distal pressure and distal temperature on one 0.014" guidewire – enough for CoroFlow to measure flow, resistance and reserve.<sup>3</sup></p></div>
{wire_svg()}<div class="spec"><div><b>175 cm</b>Guidewire length</div><div><b>0.014"</b>Angioplasty wire</div><div><b>3</b>Sensors</div><div><b>Wireless</b>Link to CoroFlow</div></div>
<div style="margin-top:32px"><a class="btn" href="#method">How thermodilution works <i>→</i></a></div></div>''')


# 16 ---------------------------------------------------------------
@style("Riktlinje", "Evidensen leder: ESC-riktlinjen som citat i hero, satt i serif.", "--bg:#f7f8f9;--sf:#fff;--df:'Roboto Serif';--dw:300;--dt:-.02em;--qf:'Roboto Serif';--qw:300;--r:6px;", plat="list")
def h16():
    css = """.hero{padding:96px 0 104px}.hero blockquote{font:300 clamp(32px,4.4vw,64px)/1.15 'Roboto Serif';letter-spacing:-.02em;max-width:22ch;margin:28px 0 0}
.hero blockquote mark{background:linear-gradient(transparent 62%,rgba(28,117,188,.24) 62%);color:inherit}
.hero .src{display:flex;gap:16px 32px;align-items:center;margin-top:48px;padding-top:24px;border-top:1px solid var(--ln);flex-wrap:wrap}
.hero .src span{font:400 13px 'Roboto Mono';color:var(--mut);margin-right:auto}"""
    return css, hero_wrap('''<div class="c"><span class="ey">ESC Guidelines 2019 · Chronic coronary syndromes</span>
<blockquote>“Guidewire-based <mark>CFR and/or microcirculatory resistance</mark> measurements should be considered in patients with persistent symptoms.”</blockquote>
<div class="src"><span>Knuuti J et al. Eur Heart J. 2020;41:407–477</span><a class="btn" href="#platform">Measure both with CoroFlow <i>→</i></a><a class="btn gh" href="#evidence">See the evidence</a></div></div>''')


# 17 ---------------------------------------------------------------
@style("151", "CorMicA-studien som berättelse: antal patienter, två armar och resultatet i hero.", "--dt:-.035em;--nf:Roboto;--nw:700;", prob="line")
def h17():
    css = """.hero{padding:72px 0 104px}.hero .g{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}
.hero .n{font:700 clamp(140px,20vw,300px)/.8 Roboto;letter-spacing:-.06em;color:var(--ac);margin-top:20px}
.hero h1{font-size:clamp(30px,3.4vw,48px);margin-top:24px}.hero p{color:var(--mut);margin:20px 0 28px}
.arms{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.arm{border-radius:16px;padding:24px;background:var(--sf)}.arm.on{background:var(--ac);color:#fff}
.arm span{font:500 12px 'Roboto Mono';text-transform:uppercase;letter-spacing:.06em;opacity:.8}
.arm b{display:block;font:700 54px/1 Roboto;letter-spacing:-.04em;margin:18px 0 8px}.arm p{font-size:14px;opacity:.9}
.dots{display:grid;grid-template-columns:repeat(15,1fr);gap:4px;margin-top:16px}.dots i{aspect-ratio:1;border-radius:50%;background:currentColor;opacity:.3}
.arm.on .dots i{opacity:.9}
.res{grid-column:1/-1;border-radius:16px;border:1px solid var(--ln);padding:20px 24px;display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap}
.res b{font:700 32px Roboto;color:var(--ac);letter-spacing:-.02em}
@media(max-width:860px){.hero .g{grid-template-columns:1fr}}"""
    return css, hero_wrap(f'''<div class="c"><div class="g"><div class="rv"><span class="ey">CorMicA randomised trial</span><div class="n"><span data-n="151">151</span></div>
<h1 class="d">patients with angina and no obstructive disease.</h1><p>Half had their coronary function measured and treatment tailored to the result. A year later, they had less angina.<sup>5</sup></p>
<a class="btn" href="#evidence">See the results <i>→</i></a></div>
<div class="arms"><div class="arm on"><span>Stratified therapy</span><b>75</b><p>Guided by CFR, IMR and acetylcholine testing.</p><div class="dots">{"<i></i>" * 75}</div></div>
<div class="arm"><span>Standard care</span><b>76</b><p>Sham procedure, blinded results.</p><div class="dots">{"<i></i>" * 76}</div></div>
<div class="res"><span>SAQ summary score, 1 year</span><b>+11.7 units</b><span class="mut" style="font:400 13px 'Roboto Mono'">p = 0.001</span></div></div></div></div>''')


# 18 ---------------------------------------------------------------
@style("Konsol", "Svart terminal i Roboto Mono där mätningen skrivs fram rad för rad.", "--bg:#0a0a0a;--fg:#e8eaec;--mut:#8b9095;--ln:#1e2124;--sf:#121416;--ac:#4da3e6;--acf:#0a0a0a;--qbg:#e8eaec;--qfg:#0a0a0a;--sbg:#121416;--df:'Roboto Mono';--dw:400;--dt:-.05em;--nf:'Roboto Mono';--nw:400;--r:6px;", dark=True, prob="rows", plat="list")
def h18():
    lines = ["$ coroflow connect --wire pressurewire-x", "  link ........................ wireless   ok", "  sensors ..................... prox T · dist P · dist T",
             "$ measure --vessel LAD --state hyperaemia", "  saline bolus ×3 ............. detected", "  transit mean time ........... Tmn",
             "  indices ..................... FFR  CFR  IMR  RRR", "$ classify", "  epicardial disease .......... separated from",
             "  microvascular dysfunction ... at the point of care", "$ _"]
    li = "".join(f'<div style="--i:{i}">{l}</div>' for i, l in enumerate(lines))
    css = """.hero{padding:72px 0 104px}.hero h1{font-size:clamp(40px,5.6vw,84px);max-width:16ch}
.term{margin-top:48px;border:1px solid #1e2124;border-radius:8px;background:#0f1112;font:400 clamp(12px,1.4vw,16px)/1.9 'Roboto Mono';color:#b5bcc2;overflow:hidden}
.term .tb{display:flex;gap:6px;padding:12px 16px;border-bottom:1px solid #1e2124}.term .tb i{width:10px;height:10px;border-radius:50%;background:#2a2e32}
.term .bd{padding:20px 24px;overflow-x:auto}.term .bd div{white-space:pre;opacity:0;animation:pop .01s calc(var(--i)*.32s + .3s) forwards}
.term .bd div:last-child{color:#4da3e6;animation:pop .01s calc(var(--i)*.32s + .3s) forwards,blink 1s calc(var(--i)*.32s + .6s) infinite}
@keyframes pop{to{opacity:1}}@keyframes blink{50%{opacity:0}}
.hero .b{display:flex;gap:12px;margin-top:32px;flex-wrap:wrap}
@media(max-width:640px){.term .bd{font-size:10.5px;padding:16px}}"""
    return css, hero_wrap(f'''<div class="c"><span class="ey">CoroFlow · session</span><h1 class="d" style="margin-top:20px">Epicardial and microvascular. One measurement.</h1>
<div class="term"><div class="tb"><i></i><i></i><i></i></div><div class="bd">{li}</div></div>
<div class="b"><a class="btn" href="#method">Measurements in depth <i>→</i></a><a class="btn gh" href="#integration">Lab integration</a></div></div>''')


# 19 ---------------------------------------------------------------
@style("Mosaik", "Asymmetriskt bildgalleri av riktig klinisk bild: angio, IVUS, OCT, tryckkurva, mikrokärl, labb.", "--dt:-.035em;--sf:#f2f5f8;", photo=True)
def h19():
    css = """.hero{padding:64px 0 104px}.hero .hd{display:grid;grid-template-columns:1.3fr 1fr;gap:48px;align-items:end;margin-bottom:40px}
.hero h1{font-size:clamp(44px,6vw,92px)}.hero p{color:var(--mut);font-size:18px}
.ms{display:grid;grid-template-columns:repeat(6,1fr);grid-auto-rows:clamp(90px,11vw,150px);gap:10px}
.ms figure{border-radius:14px;overflow:hidden;position:relative;background:#000}.ms img{width:100%;height:100%;object-fit:cover;transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}
.ms figure:hover img{transform:scale(1.05)}
.ms figcaption{position:absolute;left:10px;bottom:10px;font:500 11px 'Roboto Mono';color:#fff;background:rgba(0,0,0,.55);padding:4px 8px;border-radius:4px}
.m1{grid-column:span 3;grid-row:span 3}.m2{grid-column:span 2;grid-row:span 2}.m3{grid-row:span 2}.m5{grid-column:span 2}.m6{grid-column:span 3;background:#fff!important;border:1px solid var(--ln)}
.m6 img{object-fit:contain;mix-blend-mode:multiply}.m1 img{filter:grayscale(1) contrast(1.1)}
@media(max-width:760px){.hero .hd{grid-template-columns:1fr}.ms{grid-template-columns:repeat(2,1fr);grid-auto-rows:140px}.ms figure{grid-column:span 1!important;grid-row:span 1!important}.ms .m1,.ms .m6{grid-column:span 2!important}.ms .m1{grid-row:span 2!important}}"""
    return css, hero_wrap(f'''<div class="c"><div class="hd"><div><span class="ey">Coronary physiology</span><h1 class="d" style="margin-top:20px">Every view of the heart – including the missing one.</h1></div><p>{H_TXT}</p></div>
<div class="ms"><figure class="m1"><img src="assets/angio.jpg" alt="Angiogram"><figcaption>Angio</figcaption></figure>
<figure class="m2"><img src="assets/micro.jpg" alt="Microvasculature"><figcaption>Microcirculation</figcaption></figure>
<figure class="m3"><img src="assets/px-7088530.jpg" alt="Physician at an imaging workstation"><figcaption>Review</figcaption></figure>
<figure class="m4"><img src="assets/ivus.jpg" alt="IVUS cross-section"><figcaption>IVUS</figcaption></figure><figure class="m4"><img src="assets/oct.jpg" alt="OCT cross-section"><figcaption>OCT</figcaption></figure>
<figure class="m5"><img src="assets/ffr.jpg" alt="Pressure tracing"><figcaption>Pressure</figcaption></figure>
<figure class="m6"><img src="assets/lab.jpg" alt="CoroFlow in the cath lab"><figcaption>CoroFlow</figcaption></figure></div>
<div style="margin-top:32px"><a class="btn" href="#platform">Explore CoroFlow <i>→</i></a></div></div>''')


# 20 ---------------------------------------------------------------
@style("Kondenserad", "Tung Roboto Condensed i versaler, hårda linjer och blått som yta. Rakt och utan krusiduller.", "--df:'Roboto Condensed';--dw:800;--dt:-.025em;--dc:uppercase;--nf:'Roboto Condensed';--nw:800;--r:0px;--ln:#d6dde3;", prob="rows", plat="list")
def h20():
    css = """.hero{border-bottom:1px solid var(--fg)}
.hero h1{font-size:clamp(38px,12.4vw,210px);line-height:.86;padding:48px 0 32px}
.hero h1 span{color:var(--ac)}
.hero .b{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid var(--fg)}
.hero .b>div{padding:24px 24px 32px 0}.hero .b>div+div{padding-left:24px;border-left:1px solid var(--fg)}
.hero .b p{color:var(--mut)}.hero .b b{font:800 15px 'Roboto Condensed';text-transform:uppercase;display:block;margin-bottom:8px;letter-spacing:.02em}
.hero .blk{background:var(--ac);color:#fff}.hero .blk p{color:#e6f1fa}
@media(max-width:760px){.hero .b{grid-template-columns:1fr}.hero .b>div+div{border-left:0;border-top:1px solid var(--fg)}.hero .b>div{padding-right:16px}}"""
    return css, hero_wrap('''<div class="c"><h1 class="d">Epicardial.<br><span>Microvascular.</span><br>One platform.</h1>
<div class="b"><div><b>The problem</b><p>30–50% of patients with angina have no obstructive disease at angiography.<sup>1</sup></p></div>
<div><b>The method</b><p>Thermodilution on Abbott's PressureWire™ X. IMR, CFR, FFR and more.</p></div>
<div class="blk"><b>The platform</b><p>CoroFlow Cardiovascular System.</p><a href="#platform" style="display:inline-block;margin-top:14px;font:800 14px 'Roboto Condensed';text-transform:uppercase;color:#fff">Explore →</a></div></div></div>''')


# ------------------------------------------------------------------ index
def index():
    cards = "".join(
        f'<a href="{i:02d}.html" class="cd"><span class="no">{i:02d}</span><b>{s["title"]}</b><span class="nt">{s["note"]}</span><span class="go">Öppna →</span></a>'
        for i, s in enumerate(S, 1))
    css = """body{background:#f5f7f9}.w{max-width:1240px;margin:0 auto;padding:56px 32px 96px}
.hd{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:end;padding-bottom:40px;border-bottom:1px solid var(--ln)}
.hd h1{font:500 clamp(36px,4.4vw,60px)/1.02 Roboto;letter-spacing:-.03em;margin-top:28px}.hd p{color:var(--mut)}
.gr{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:12px;margin-top:40px}
.cd{background:#fff;border:1px solid var(--ln);border-radius:14px;padding:24px;display:flex;flex-direction:column;gap:10px;min-height:220px;transition:border-color .2s,transform .2s,box-shadow .2s}
.cd:hover{border-color:#1c75bc;transform:translateY(-2px);box-shadow:0 12px 30px rgba(28,117,188,.12)}
.no{font:500 12px 'Roboto Mono';color:#1c75bc}.cd b{font:500 22px Roboto;letter-spacing:-.02em}.nt{font-size:14px;color:var(--mut)}.go{margin-top:auto;font:500 13px 'Roboto Mono';color:#1c75bc}
@media(max-width:760px){.hd{grid-template-columns:1fr}.w{padding:40px 16px}}"""
    body = f'''<div class="w"><div class="hd"><div>{LOGO}<h1>20 stilar · ny startsida</h1></div>
<p>Samma innehåll från hela coroventis.se (CoroFlow, mätmetoder, klinisk data, om oss, support) i 20 riktningar. Alla följer profilen: #1c75bc, grå skala, Roboto-familjen och logotypens romb.</p></div>
<div class="gr">{cards}</div></div>'''
    (OUT / "index.html").write_text(
        f'<!doctype html><html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Coroventis · 20 stilar</title>{FONTS}<style>{BASE}{css}</style></head><body>{body}</body></html>',
        encoding="utf-8")


if __name__ == "__main__":
    for i, s in enumerate(S, 1):
        render(i, s)
    index()
    print(len(S), "pages + index")
