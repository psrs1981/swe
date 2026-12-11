# Builds study-material/*.html from fragments in scratchpad/src/mN.html
import re, os, math, html, sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src")
OUT = r"C:/Users/srspo/software-engineering/study-material"

MODULES = [
    (1, "Software Engineering and Software Process", "Chapters 2, 3, 4, 5, 28", "#2563eb"),
    (2, "Requirements Engineering and Modeling", "Chapters 8, 9, 10, 11", "#0f766e"),
    (3, "Design Engineering and Metrics", "Chapters 12, 13, 16, 32", "#7c3aed"),
    (4, "Software Testing Strategies and Applications", "Chapters 22, 23, 24", "#c2410c"),
    (5, "Risk, Quality Management and Reengineering", "Chapters 19, 20, 21, 35, 36", "#be123c"),
]

CSS = r"""
:root{--c:#2563eb;--bg:#f6f7fb;--card:#fff;--ink:#1c2333;--mut:#5b6478;--line:#dde1ec}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font:16px/1.6 "Segoe UI",system-ui,sans-serif;background:var(--bg);color:var(--ink)}
a{color:var(--c)}
nav{position:fixed;inset:0 auto 0 0;width:270px;overflow:auto;background:#141a2b;color:#cfd5e6;padding:14px}
nav a{display:block;color:#cfd5e6;text-decoration:none;padding:5px 8px;border-radius:6px;font-size:13.5px}
nav a:hover,nav a.on{background:var(--c);color:#fff}
nav .mods{display:flex;gap:4px;margin:8px 0 12px}nav .mods a{flex:1;text-align:center;background:#232b44}
nav button{width:100%;margin:3px 0;padding:7px;border:0;border-radius:6px;background:#2b3454;color:#fff;cursor:pointer}
nav button:hover{background:var(--c)}
main{margin-left:270px;padding:24px;max-width:1120px}
header.hero{background:linear-gradient(120deg,var(--c),#141a2b);color:#fff;border-radius:16px;padding:28px 32px}
header.hero h1{margin:4px 0;font-size:30px;line-height:1.25}header.hero p{margin:4px 0;opacity:.9}
section{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:22px 28px;margin:20px 0}
h2{margin:0 0 10px;color:var(--c);border-bottom:3px solid var(--c);padding-bottom:6px;font-size:23px}
h3{margin:24px 0 8px;font-size:18.5px}h4{margin:14px 0 4px;font-size:16px;color:var(--c)}
.badge{float:right;font-size:12px;background:var(--c);color:#fff;border-radius:20px;padding:3px 12px;margin-left:8px}
table{border-collapse:collapse;width:100%;margin:10px 0;font-size:14.5px;display:table}
th,td{border:1px solid var(--line);padding:7px 10px;text-align:left;vertical-align:top}
th{background:color-mix(in srgb,var(--c) 12%,#fff)}
.scroll{overflow-x:auto}
pre{background:#141a2b;color:#e7ebf7;border-radius:10px;padding:14px;overflow:auto;font:13.5px/1.5 Consolas,monospace}
.def{border-left:5px solid var(--c);background:color-mix(in srgb,var(--c) 7%,#fff);padding:10px 16px;border-radius:0 10px 10px 0;margin:12px 0}
.book,.teach,.supp,.memo,.exam{border-radius:10px;padding:10px 16px;margin:14px 0;border:1px solid}
.book{background:#eef8ff;border-color:#9fd0f5}.book::before{content:"📘 Example from the book";font-weight:700;display:block}
.teach{background:#fff8e1;border-color:#f3d36b}.teach::before{content:"🧑‍🏫 Teaching tip";font-weight:700;display:block}
.supp{background:#f6f0ff;border-color:#cdb4f6}.supp::before{content:"➕ Supplementary (not from the 8th edition)";font-weight:700;display:block}
.memo{background:#ecfdf3;border-color:#9fdcb6}.memo::before{content:"🧠 Memory trick";font-weight:700;display:block}
.exam{background:#fff1f2;border-color:#f6b0b8}.exam::before{content:"📝 Exam focus";font-weight:700;display:block}
body.noteach .teach{display:none}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px;margin:12px 0}
.cards>div{border:1px solid var(--line);border-top:5px solid var(--c);border-radius:10px;padding:10px 14px;background:#fff;font-size:14.5px}
.cards>div>b:first-child{display:block;font-size:15.5px;margin-bottom:3px}
.cards>div:nth-child(6n+2){border-top-color:#0d9488}.cards>div:nth-child(6n+3){border-top-color:#d97706}
.cards>div:nth-child(6n+4){border-top-color:#db2777}.cards>div:nth-child(6n+5){border-top-color:#7c3aed}.cards>div:nth-child(6n){border-top-color:#16a34a}
.cards ul{padding-left:18px;margin:4px 0}
.flow{display:flex;flex-wrap:wrap;align-items:stretch;gap:6px 26px;margin:16px 0;padding:0;list-style:none}
.flow li{position:relative;flex:1 1 120px;background:var(--c);color:#fff;border-radius:10px;padding:10px;text-align:center;font-weight:600;font-size:14px}
.flow li small{display:block;font-weight:400;opacity:.92;line-height:1.35;margin-top:4px}
.flow li:not(:last-child)::after{content:"➜";position:absolute;right:-21px;top:50%;transform:translateY(-50%);color:var(--c)}
.flow.v{flex-direction:column;align-items:center;gap:24px}.flow.v li{flex:none;width:min(520px,100%)}
.flow.v li:not(:last-child)::after{content:"▼";right:50%;top:auto;bottom:-23px;transform:translateX(50%)}
.tree{overflow-x:auto;padding:6px 0;margin:12px 0}
.tree ul{list-style:none;margin:0;padding:0 0 0 26px}.tree>ul{padding-left:0}
.tree li{position:relative;padding:4px 0 0 18px}
.tree li::before{content:"";position:absolute;left:0;top:19px;width:16px;border-top:2px solid var(--c)}
.tree li::after{content:"";position:absolute;left:0;top:0;bottom:0;border-left:2px solid var(--c)}
.tree li:last-child::after{height:21px;bottom:auto}
.tree>ul>li{padding-left:0}.tree>ul>li::before,.tree>ul>li::after{display:none}
.tree span{display:inline-block;border:1.5px solid var(--c);border-radius:8px;padding:2px 10px;background:#fff;font-size:14px}
.tree>ul>li>span{background:var(--c);color:#fff;font-weight:700}
.tree em{color:var(--mut);font-style:normal;font-size:13px;margin-left:6px}
figure{margin:18px 0;border:1px solid var(--line);border-radius:12px;overflow:hidden;background:#fff}
figure img{display:block;max-width:100%;max-height:560px;margin:0 auto;padding:12px;cursor:zoom-in}
figure svg{display:block;width:100%;height:auto;max-width:760px;margin:0 auto;padding:10px}
figcaption{border-top:1px solid var(--line);background:#fafbff;padding:10px 16px;font-size:14.5px}
figcaption b.t{display:block;color:var(--c)}figcaption ul,figcaption ol{margin:4px 0;padding-left:20px}
details{border:1px solid var(--line);border-radius:9px;padding:8px 14px;margin:8px 0;background:#fff}
summary{cursor:pointer;font-weight:600}
.zoom{position:fixed;inset:0;background:rgba(10,14,25,.93);display:flex;align-items:center;justify-content:center;z-index:50;cursor:zoom-out}
.zoom img{max-width:96vw;max-height:94vh;background:#fff;padding:10px;border-radius:8px;width:auto;height:90vh;object-fit:contain}
body.present nav{display:none}body.present main{margin:0 auto;max-width:1300px;font-size:20px}
body.present section,body.present header.hero{display:none}body.present .cur{display:block!important;min-height:88vh}
body.present table,body.present .cards>div,body.present .flow li,body.present .tree span,body.present figcaption{font-size:18px}
.bar{display:none}body.present .bar{display:flex;gap:8px;position:fixed;right:16px;bottom:14px;z-index:20;align-items:center;background:#141a2b;color:#fff;padding:6px 12px;border-radius:30px;font-size:14px}
.bar button{border:0;background:var(--c);color:#fff;border-radius:20px;padding:6px 14px;cursor:pointer}
@media(max-width:860px){nav{position:static;width:auto}main{margin:0;padding:12px}section{padding:16px}}
@media print{nav,.bar{display:none!important}main{margin:0;max-width:none}section{break-inside:auto;border:0;padding:0}figure,table,.cards>div{break-inside:avoid}body{background:#fff;font-size:12px}*{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
"""

JS = r"""
const secs=[...document.querySelectorAll('header.hero,main>section')];let i=0;
function show(n){i=Math.max(0,Math.min(secs.length-1,n));secs.forEach((s,k)=>s.classList.toggle('cur',k===i));
 const p=document.getElementById('pos');if(p)p.textContent=(i+1)+' / '+secs.length;scrollTo({top:0,behavior:'instant'})}
function present(on){const was=secs[i];document.body.classList.toggle('present',on);
 if(on){let k=secs.findIndex(s=>s.getBoundingClientRect().bottom>120);show(k<0?0:k)}else was.scrollIntoView({behavior:'instant'})}
function answers(){const d=[...document.querySelectorAll('details')],o=!d.every(x=>x.open);d.forEach(x=>x.open=o)}
function notes(){document.body.classList.toggle('noteach')}
addEventListener('keydown',e=>{if(e.key==='Escape'){const z=document.querySelector('.zoom');if(z)z.remove();else present(false)}
 if(!document.body.classList.contains('present'))return;
 if(e.key==='ArrowRight'||e.key==='PageDown'){e.preventDefault();show(i+1)}
 if(e.key==='ArrowLeft'||e.key==='PageUp'){e.preventDefault();show(i-1)}});
addEventListener('click',e=>{if(e.target.matches('figure img')){const z=document.createElement('div');z.className='zoom';
 z.innerHTML='<img src="'+e.target.getAttribute('src')+'">';z.onclick=()=>z.remove();document.body.append(z)}});
const links=[...document.querySelectorAll('nav a[href^="#"]')];
addEventListener('scroll',()=>{let c=links[0];links.forEach(a=>{const s=document.querySelector(a.getAttribute('href'));
 if(s&&s.getBoundingClientRect().top<150)c=a});links.forEach(a=>a.classList.toggle('on',a===c))});
"""

PAL = ["#2563eb", "#0d9488", "#d97706", "#db2777", "#7c3aed", "#16a34a", "#dc2626", "#0891b2"]

def wrap(text, n):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if cur and len(cur) + len(w) + 1 > n:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    return lines + [cur]

def stext(x, y, text, n, size=13, fill="#fff", weight=600):
    ls = wrap(text, n)
    y0 = y - (len(ls) - 1) * size * 0.6 + size * 0.35
    return "".join(f'<text x="{x}" y="{y0 + k*size*1.2:.1f}" text-anchor="middle" font-size="{size}" font-weight="{weight}" fill="{fill}">{html.escape(l)}</text>' for k, l in enumerate(ls))

def cycle(arg):
    """{{cycle:center|a|b|c}}"""
    center, *items = arg.split("|")
    n, cx, cy, r = len(items), 350, 240, 170
    out = [f'<svg viewBox="0 0 700 480" role="img" aria-label="Cycle: {html.escape(center)}"><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#c5ccde" stroke-width="10"/>']
    for k in range(n):
        a = -math.pi/2 + 2*math.pi*(k+0.5)/n
        x, y = cx + r*math.cos(a), cy + r*math.sin(a)
        deg = math.degrees(a) + 90
        out.append(f'<path d="M-7,-10 L10,0 L-7,10 Z" fill="#7b849c" transform="translate({x:.1f},{y:.1f}) rotate({deg:.1f})"/>')
    for k, t in enumerate(items):
        a = -math.pi/2 + 2*math.pi*k/n
        x, y = cx + r*math.cos(a), cy + r*math.sin(a)
        out.append(f'<rect x="{x-72:.1f}" y="{y-30:.1f}" width="144" height="60" rx="12" fill="{PAL[k % 8]}"/>' + stext(round(x,1), round(y,1), f"{k+1}. {t}", 18))
    out.append(f'<circle cx="{cx}" cy="{cy}" r="68" fill="#141a2b"/>' + stext(cx, cy, center, 13, 14))
    return "<figure>" + "".join(out) + "</svg></figure>"

def pyramid(arg):
    """{{pyramid:top|...|bottom}}"""
    items = arg.split("|"); n = len(items); h = 64
    out = [f'<svg viewBox="0 0 700 {n*h+10}" role="img" aria-label="Pyramid">']
    for k, t in enumerate(items):
        w1 = 220 + 440*k/n; w2 = 220 + 440*(k+1)/n; y = k*h + 5
        out.append(f'<path d="M{350-w1/2},{y} H{350+w1/2} L{350+w2/2},{y+h-5} H{350-w2/2} Z" fill="{PAL[k % 8]}"/>' + stext(350, y+h/2-2, t, int(w1/8), 14))
    return "<figure>" + "".join(out) + "</svg></figure>"

def bars(arg):
    """{{bars:title|unit|label=value|...}}"""
    title, unit, *items = arg.split("|")
    data = [(l, float(v)) for l, v in (s.rsplit("=", 1) for s in items)]
    mx = max(v for _, v in data); rh = 34
    H = len(data)*rh + 46
    out = [f'<svg viewBox="0 0 700 {H}" role="img" aria-label="{html.escape(title)}"><text x="350" y="20" text-anchor="middle" font-size="15" font-weight="700" fill="#1c2333">{html.escape(title)}</text>']
    for k, (l, v) in enumerate(data):
        y = 36 + k*rh; w = max(2, 380*v/mx)
        val = f"{unit}{v:,.0f}" if unit == "$" else f"{v:g}{unit}"
        out.append(f'<text x="212" y="{y+18}" text-anchor="end" font-size="13" fill="#1c2333">{html.escape(l)}</text><rect x="222" y="{y}" width="{w:.1f}" height="26" rx="4" fill="#2563eb"/><text x="{230+w:.1f}" y="{y+18}" font-size="13" font-weight="700" fill="#1c2333">{val}</text>')
    return "<figure>" + "".join(out) + "</svg></figure>"

def fig(arg):
    """{{fig:4.1|Title|explanation html}}  ; number prefixed e5: comes from the 5th edition"""
    num, title, expl = arg.split("|", 2)
    old = num.startswith("e5:")
    n = num.replace("e5:", "")
    path = f"img/{'e5' if old else ''}fig{n.replace('.', '_')}.png"
    if not os.path.exists(os.path.join(OUT, path)):
        sys.exit("missing figure " + path)
    src = f"Pressman, {'5th' if old else '8th'} ed., Figure {n}"
    return (f'<figure><img src="{path}" alt="{html.escape(title)}" loading="lazy"><figcaption><b class="t">{title} '
            f'<small style="color:#5b6478">({src})</small></b><b>How to explain it:</b> {expl}</figcaption></figure>')

MACROS = {"fig": fig, "cycle": cycle, "pyramid": pyramid, "bars": bars}

def expand(s):
    return re.sub(r"\{\{(fig|cycle|pyramid|bars):(.*?)\}\}", lambda m: MACROS[m.group(1)](m.group(2).strip()), s, flags=re.S)

def page(title, color, nav, body):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><link rel="stylesheet" href="style.css"><style>:root{{--c:{color}}}</style></head>
<body>{nav}<main>{body}</main>
<div class="bar"><button onclick="show(i-1)">◀</button><span id="pos"></span><button onclick="show(i+1)">▶</button><button onclick="present(false)">Exit</button></div>
<script src="app.js"></script></body></html>"""

def build():
    os.makedirs(OUT, exist_ok=True)
    open(f"{OUT}/style.css", "w", encoding="utf-8").write(CSS)
    open(f"{OUT}/app.js", "w", encoding="utf-8").write(JS)
    built = [m for m in MODULES if os.path.exists(f"{SRC}/m{m[0]}.html")]
    for n, name, chaps, color in built:
        s = expand(open(f"{SRC}/m{n}.html", encoding="utf-8").read())
        toc = []
        def sec(m):
            k = len(toc) + 1
            t, badge = m.group(1), m.group(2)
            toc.append((k, t))
            b = f'<span class="badge">{badge}</span>' if badge else ""
            return f'<section id="s{k}">{b}<h2>{t}</h2>'
        s = re.sub(r'<section t="([^"]*)"(?: b="([^"]*)")?>', sec, s)
        s = s.replace("<table", '<div class="scroll"><table').replace("</table>", "</table></div>")
        mods = "".join(f'<a href="module{i}.html"{" class=on" if i == n else ""}>M{i}</a>' for i, *_ in MODULES)
        nav = (f'<nav><a href="index.html">⌂ Course home</a><div class="mods">{mods}</div>'
               '<button onclick="present(true)">▶ Present in class</button><button onclick="answers()">Show / hide answers</button>'
               '<button onclick="notes()">Show / hide teaching tips</button><button onclick="print()">Print / save PDF</button><hr>'
               + "".join(f'<a href="#s{k}">{t}</a>' for k, t in toc) + "</nav>")
        hero = (f'<header class="hero"><p>Software Engineering (22IT101001) · Module {n} of 5</p><h1>{name}</h1>'
                f'<p>9 sessions × 30 minutes = 4.5 hours · Pressman, 8th edition, {chaps}</p></header>')
        open(f"{OUT}/module{n}.html", "w", encoding="utf-8").write(page(f"Module {n}: {name}", color, nav, hero + s))
        left = re.findall(r"\{\{\w+:", s)
        print(f"module{n}: {len(toc)} sections, {s.count('<figure>')} figures, {len(s)//1000} KB", "UNEXPANDED" if left else "")
    if os.path.exists(f"{SRC}/index.html"):
        body = expand(open(f"{SRC}/index.html", encoding="utf-8").read())
        nav = ('<nav><b>Software Engineering</b><hr>' + "".join(f'<a href="module{i}.html">Module {i}: {nm}</a>' for i, nm, *_ in MODULES) + "</nav>")
        open(f"{OUT}/index.html", "w", encoding="utf-8").write(page("Software Engineering - Course Material", "#2563eb", nav, body))

if __name__ == "__main__":
    build()
