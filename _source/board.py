# Infographic boards: scratchpad/src/dN.html -> study-material/moduleN.html
import re, os, math, html
from build import MODULES, SRC, OUT, expand, wrap

ZC = ["#2563eb", "#0d9488", "#d97706", "#db2777", "#7c3aed", "#16a34a", "#dc2626", "#0891b2", "#4f46e5"]
ICONS = ["🏗️", "🔁", "🧩", "🌊", "🌀", "🧱", "⚡", "🏉", "🧼"]

CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "board.css"), encoding="utf-8").read()
JS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "board.js"), encoding="utf-8").read()

def attr(s, name):
    m = re.search(name + r'="([^"]*)"', s)
    return m.group(1) if m else ""

def timetable(name, n, zones, first=1):
    rows = "".join(
        f'<tr class="node" data-zone="{i}" style="--c:{ZC[(i-1)%9]}"><td><b>Class {i}</b></td><td><strong>{z["t"]}</strong><br><span>'
        + " → ".join(t for t, *_ in z["cards"][first:] if not t.startswith(("Check", "How this class"))) + "</span></td></tr>"
        for i, z in enumerate(zones, 1))
    return (f'<div class="tt"><div class="tth"><small>Software Engineering · Module {n}</small><h1>{name}</h1>'
            '<p>Teach from Class 1 to Class 9, left to right. Inside a class go top to bottom: Step 1, Step 2, Step 3… Just press <b>Next</b>.</p></div>'
            f'<table><tr><th style="width:150px">Order</th><th>What you teach</th></tr>{rows}</table></div>')

def kind(inner):
    wide = re.search(r'<figure|<table|class="flow"|class="cards|class="cols"', inner)
    return "wide" if wide else "narrow"

def board(n, name, chaps, color, case=False):
    src = expand(open(f"{SRC}/{'c' if case else 'd'}{n}.html", encoding="utf-8").read()).replace(' loading="lazy"', "")
    if not case:
        import qb
        src = qb.apply(n, src)
    zones = [{"t": "Start here", "goals": [], "say": "", "cards": []}]
    for m in re.finditer(r'<session ([^>]*)>(?:\s*<say>(.*?)</say>)?|<slide ([^>]*)>(.*?)</slide>', src, re.S):
        if m.group(1) is not None:
            a = m.group(1)
            zones.append({"t": attr(a, "t"), "goals": attr(a, "goals").split("|"), "say": (m.group(2) or "").strip(), "cards": []})
        else:
            inner, say = m.group(4).replace("<more>", '<div class="more"><h4>📖 In detail</h4>').replace("</more>", "</div>"), ""
            sm = re.search(r"<say>(.*?)</say>", inner, re.S)
            if sm:
                say = sm.group(1).strip(); inner = inner[:sm.start()] + inner[sm.end():]
            zones[-1]["cards"].append((attr(m.group(3), "t"), inner.strip(), say))
    sessions = [z["t"] for z in zones[1:]]
    parts = [f'<section class="hub">{timetable(name, n, zones[1:], 0 if case else 1)}</section>']
    for i, z in enumerate(zones[1:], 1):
        col = ZC[(i-1) % 9]
        goals = "".join(f"<li>{g}</li>" for g in z["goals"])
        total = len(z["cards"])
        cards = "".join(
            f'<article class="card" data-where="Class {i} · Step {k} of {total}"><h3 class="ct"><i>Step {k}</i>{t}</h3><div class="cb">{inner}</div>'
            + (f'<div class="say">{say}</div>' if say else "") + "</article>"
            for k, (t, inner, say) in enumerate(z["cards"], 1))
        parts.append(f'<section class="zone" data-n="{i}" style="--c:{col}"><header class="zh" data-where="Class {i} · Start"><small>CLASS {i} OF {len(sessions)} · 30 MINUTES</small><h2>{z["t"]}</h2><p>After this class students can:</p><ul>{goals}</ul>'
                     + (f'<div class="say">{z["say"]}</div>' if z["say"] else "") + f"</header>{cards}</section>")
    nav = "".join(f'<button style="--c:{ZC[(i-1)%9]}" onclick="goZone({i})" title="Class {i}: {html.escape(t)}">C{i}</button>' for i, t in enumerate(sessions, 1))
    # module order 1..5; every module has its own M (classes board) and C (case studies) button.
    # Exactly one button is highlighted: the page you are on. The open module also shows its title.
    def group(i, mname):
        here = i == n
        m_on = not (here and case)  # M is the default selection in every module
        c_on = here and case
        c_btn = (f'<a href="case{i}.html" class="{"on" if c_on else ""}" title="C = Module {i} case studies: both cases (recruitment and online auction) applied to every topic">C</a>' if os.path.exists(f"{SRC}/c{i}.html")
                 else '<span class="off" title="Case studies for this module are not written yet">C</span>')
        label = f'<a class="ml" href="module{i}.html" title="Module {i}: {html.escape(mname)}. Click to open its classes board."><b>Module {i}</b>' + (f'<span>{mname}</span>' if here else '') + '</a>'
        return (f'<span class="mg{" cur" if here else ""}">{label}<span class="sw">'
                f'<a href="module{i}.html" class="{"on" if m_on else ""}" title="M = Module {i} classes board: teach class by class, Class 1 to Class 9">M</a>{c_btn}</span></span>')
    mods = "".join(group(m[0], m[1]) for m in MODULES if m[0] == n or os.path.exists(f"{SRC}/d{m[0]}.html"))
    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Module {n}: {name}</title><link rel="stylesheet" href="board.css"></head><body>
<div id="view"><div id="board">{"".join(parts)}</div></div>
<div id="top">{mods}</div>
<div id="bar"><div class="bl"><button onclick="step(-1)">◀ Back</button><button class="main" onclick="step(1)">Next ▶</button></div>
<div class="cls"><span id="pos"></span><button style="--c:#2b3454" onclick="home()" title="Timetable (home)">⌂</button>{nav}</div>
<div class="br"><button onclick="zoomBy(1.25)" title="Zoom in">＋</button><button onclick="zoomBy(0.8)" title="Zoom out">－</button><button onclick="read()" title="Reading view (R)" aria-label="Reading view">📖</button><button onclick="pdf()" title="Download this module as PDF: in the print window choose Save as PDF" aria-label="Export to PDF"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12"/><path d="M7 10l5 5 5-5"/><path d="M4 20h16"/></svg></button><button id="clock" onclick="timer()" title="Class timer: starts by itself, restarts when you open a class. Click to restart it.">⏱ Timer</button><button onclick="full()" title="Full screen (F)" aria-label="Full screen">⛶</button></div></div>
<aside id="steps"></aside>
<aside id="panel"></aside>
<div id="help">Press → to teach in order · scroll to move · Ctrl + scroll to zoom <button onclick="this.parentNode.remove()">Got it</button></div>
<script src="board.js"></script></body></html>"""
    if case:
        page = (page.replace(f"<title>Module {n}: ", f"<title>Module {n} case studies: ").replace(f"<b>Module {n}</b>", f"<b>Module {n} case studies</b>")
                .replace(" · 30 MINUTES", " · CASE STUDIES").replace("Teach from Class 1 to Class 9, left to right.", "Do this after finishing the module. Each class applies its topics to Case 1 (Recruitment) and Case 2 (Online auction)."))
    open(f"{OUT}/{'case' if case else 'module'}{n}.html", "w", encoding="utf-8").write(page)
    total = sum(len(z["cards"]) for z in zones[1:])
    print(f"{'case' if case else 'module'}{n}: {len(sessions)} session zones, {total} cards, {page.count('<figure>')} figures")

def case_board(*m):
    board(*m, case=True)
    board(*m)

if __name__ == "__main__":
    open(f"{OUT}/board.css", "w", encoding="utf-8").write(CSS)
    open(f"{OUT}/board.js", "w", encoding="utf-8").write(JS)
    for m in MODULES:
        if os.path.exists(f"{SRC}/d{m[0]}.html"):
            board(*m)
            if os.path.exists(f"{SRC}/c{m[0]}.html"):
                board(*m, case=True)
