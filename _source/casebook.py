"""case/mN.txt -> src/cN.html -> study-material/caseN.html : both case studies applied to every topic of module N.

  (case/xN.txt holds the full explanation per topic: C concept, R and A for each case)
  === Class title | goal; goal
  ## Topic title (same as on the module board)
  = the concept in simple words
  R: line        Case 1, recruitment ("R- " bullet)
  A: line        Case 2, online auction ("A- " bullet)
  ? cue card question        ! its answer
  @tree Root | @steps        picture for the bullets (default: labelled boxes)
"""
import re, sys
from build import MODULES, SRC
import board
import svg2

CASES = (("R", "cs1", "🧑‍💼 Case 1 · Recruitment"), ("A", "cs2", "🔨 Case 2 · Online auction"))

def bold(s):
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)

def parts(s):
    """'**Label:** text' -> (label, text)"""
    m = re.match(r"\*\*(.+?):?\*\*:?\s*(.*)", s)
    return (m[1], bold(m[2])) if m else ("", bold(s))

def chain(items):
    return '<ol class="chain">' + "".join(f"<li>{f'<b>{a}</b>' if a else ''}{b}</li>" for a, b in items) + "</ol>"

def block(lines, style):
    """picks the picture: myth cards, tree, step chain, labelled boxes or bullets"""
    out, items = [], []
    def flush():
        if not items:
            return
        if style.startswith("tree"):
            leaves = "".join(f"<li><span>{a}</span><em>{b}</em></li>" if a else f"<li><em>{b}</em></li>" for a, b in map(parts, items))
            out.append(f'<div class="tree"><ul><li><span>{style[5:]}</span><ul>{leaves}</ul></li></ul></div>')
        elif style == "steps" and len(items) > 1:
            out.append(chain(map(parts, items)))
        elif all(parts(i)[0] for i in items):
            out.append("".join(f'<div class="bx"><span>{a}</span><p>{b}</p></div>' for a, b in map(parts, items)))
        else:
            out.append("<ul>" + "".join(f"<li>{bold(i)}</li>" for i in items) + "</ul>")
        items.clear()
    for kind, s in lines:
        if kind == "-":
            items.append(s)
            continue
        flush()
        a, b = parts(s)
        if a == "Myth":
            out.append(f'<div class="myth"><span>❌ Myth</span><p>{b}</p></div>')
        elif a == "Reality here":
            out.append(f'<div class="real"><span>✅ Reality in this case</span><p>{b[:1].upper() + b[1:]}</p></div>')
        elif s.count("→") >= 2 and "**" not in s and not s.startswith('"'):
            out.append(chain(("", x.strip().rstrip(".")) for x in s.split("→")))
        elif s.startswith('"') and "→" in s:
            head, rest = s.split("→", 1)
            out.append(f'<div class="tree"><ul><li><span>{head.strip(" " + chr(34))}</span><ul>'
                       + "".join(f"<li><em>{x.strip(' .')}</em></li>" for x in rest.split(",")) + "</ul></li></ul></div>")
        elif a:
            out.append(f'<div class="bx"><span>{a}</span><p>{b}</p></div>')
        else:
            out.append(f"<p>{b}</p>")
    flush()
    return "".join(out)

def board_stops(n):
    """topic title -> position of that step on the module board"""
    found, i = {}, 0
    for m in re.finditer(r'<session [^>]*>|<slide t="([^"]*)"', open(f"{SRC}/d{n}.html", encoding="utf-8").read()):
        i += 1
        if m[1]:
            found.setdefault(m[1], i)
    return found

def convert(n):
    classes, stops = [], board_stops(n)
    card = None
    for line in open(f"case/m{n}.txt", encoding="utf-8").read().split("\n"):
        s = line.strip()
        if not s:
            continue
        if s.startswith("=== "):
            title, goals = [x.strip() for x in s[4:].split("|")]
            classes.append((title, [g.strip() for g in goals.split(";")], []))
        elif s.startswith("## "):
            card = {"t": s[3:], "idea": "", "R": [], "A": [], "q": "", "ans": "", "style": "", "RV": "", "AV": ""}
            classes[-1][2].append(card)
        elif s.startswith("= "):
            card["idea"] = s[2:]
        elif s.startswith("? "):
            card["q"] = s[2:]
        elif s.startswith("! "):
            card["ans"] = s[2:]
        elif s.startswith("@"):
            card["style"] = s[1:]
        elif s[:3] in ("RV:", "AV:"):
            card[s[0] + "V"] = s[3:].strip().lstrip("@")
        elif s[:2] in ("R:", "R-", "A:", "A-"):
            card[s[0]].append((s[1], s[2:].strip()))
        else:
            raise SystemExit("bad line: " + s)

    why, t = {}, None
    for line in open(f"case/x{n}.txt", encoding="utf-8").read().split(chr(10)):
        if line.startswith("## "):
            t = line[3:].strip()
            why[t] = {}
        elif line.strip():
            why[t][line[0]] = bold(line[2:].strip())
    missing = [k["t"] for c in classes for k in c[2] if set(why.get(k["t"], {})) != {"C", "R", "A"}]
    assert not missing, ("no explanation for", missing)

    out = []
    for c, (title, goals, cards) in enumerate(classes, 1):
        out.append(f'<session t="{title}" goals="{"|".join(goals)}">\n')
        leaves = "".join(f'<li><span>{k["t"]}</span><em>{k["idea"]}</em></li>' for k in cards)
        tree = f'<div class="tree map"><ul><li><span>Module {n} · Class {c}: {title}</span><ul>{leaves}</ul></li></ul></div>'
        out.append(f'<slide t="How this class connects to Module {n}">\n<p>These are the ideas from the module. Each one is applied to both cases in the next steps.</p>{tree}\n'
                   '<say>Use this map to remind students what they learnt before applying it.</say>\n</slide>\n')
        for k in cards:
            assert k["R"] and k["A"], (n, k["t"])
            where = f"Module {n} → Class {c} → {k['t']}"
            if k["t"] in stops:
                where += f' <a href="module{n}.html#{stops[k["t"]]}">Open this topic on the module board ↗</a>'
            html = f'<div class="link">🔗 {where}</div>'
            if k["idea"]:
                html += f'<div class="def"><b>The concept:</b> {k["idea"]}</div><p class="why">{why[k["t"]]["C"]}</p>'
            html += "".join(f'<div class="join">▼ applied to</div><div class="cs {css}"><h4>{head}</h4><p class="why">{why[k["t"]][key]}</p>{block(k[key], k["style"])}{svg2.LIB[k[key + "V"]]() if k[key + "V"] else ""}</div>' for key, css, head in CASES)
            if k["q"]:
                html += f'<details class="cue"><summary><span>🃏 Cue card · click to flip</span>{k["q"]}</summary><div>{k["ans"]}</div></details>'
            say = "Explain the concept first, then Case 1, then Case 2. Let students answer the cue card before you flip it."
            out.append(f'<slide t="{k["t"]}">\n{html}\n<say>{say}</say>\n</slide>\n')
    open(f"{SRC}/c{n}.html", "w", encoding="utf-8").write("".join(out))

def coverage(n):
    """topics on the module board that have no case study step"""
    skip = r"Check|Key def|Exam pattern|Sample 20|\d+-mark|Module "
    want = [t for t in re.findall(r'<slide t="([^"]*)"', open(f"{SRC}/d{n}.html", encoding="utf-8").read()) if not re.match(skip, t)]
    have = set(re.findall(r"^## (.*?)\s*$", open(f"case/m{n}.txt", encoding="utf-8").read(), re.M))
    return [t for t in want if t not in have]

if __name__ == "__main__":
    for arg in sys.argv[1:]:
        n = int(arg)
        convert(n)
        print("topics not covered:", coverage(n))
        board.case_board(*next(m for m in MODULES if m[0] == n))
