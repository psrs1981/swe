"""src/mN.txt -> src/dN.html (then board.py builds the page).

  === 1 | Class title | goal; goal; goal        start a class      (next line "> text" = what to say)
  ## Card title                                 start a step       (lines "> text" = what to say)
  @defs                                         lines "Term :: exact textbook sentence" until a blank line
  [[q:exact textbook words]]                    verified quotation with page number (e5: prefix = 5th edition)
  @art flow|cycle|hub|row|stack                 lines "emoji :: title :: note" until a blank line (my drawing)
  @more                                         the rest of the step is the "In detail" part
  {{fig:8.2|Title|explanation}}                 textbook figure (e5:12.5 = 5th edition)
  @ten Question / @five Question ... @end       model answer; {{img:8.2|caption}} inside
  @twenty Question :: A+B                       single 20-mark question answered by two 10-mark answers
  @paper A+B | A+a+b | a+b+c+d                  sample 20-mark questions
"""
import re, sys, html
import pymupdf
import vlist

BOOKS = {"8": ("../26338727.pdf", 31), "5": ("../Software Engineering by Roger Pressman.pdf", 28)}
_cache = {}

def norm(t):
    t = t.replace("ﬁ", "fi").replace("ﬂ", "fl")
    return re.sub(r"[^a-z0-9]", "", t.lower())

def index(ed):
    if ed not in _cache:
        b = pymupdf.open(BOOKS[ed][0])
        full, body_, plain = [], [], []
        for page in b:
            sp = [x for bl in page.get_text("dict")["blocks"] if bl["type"] == 0 and bl["bbox"][1] > 45 for l in bl["lines"] for x in l["spans"]]
            full.append(norm("".join(x["text"] for x in sp if x["size"] > 5.5)))
            body_.append(norm("".join(x["text"] for x in sp if x["size"] >= 8.3 and x["font"].startswith("Impressum"))))
            plain.append(norm(page.get_text()))
        _cache[ed] = (full, body_, plain)
    return _cache[ed]

MISSING = []
def quote(q):
    ed = "8"
    if q.startswith("e5:"):
        ed, q = "5", q[3:]
    q = q.strip()
    k = norm(q)
    page = None
    for idx in index(ed):
        for i in range(30, len(idx)):
            if k in idx[i] or (idx[i] and i + 1 < len(idx) and k in idx[i] + idx[i + 1]):
                page = i + 1 - BOOKS[ed][1]
                break
        if page is not None:
            break
    if page is None:
        MISSING.append(q)
        page = "?"
    lead = "…" if q[0].islower() else ""
    book = "Textbook" if ed == "8" else "Pressman 5th ed."
    return f'“{lead}{html.escape(q, quote=False)}” <small class="pg">{book} p. {page}</small>'

def drawing(kind, rows):
    items = [[p.strip() for p in (r.split("::") + ["", ""])[:3]] for r in rows]
    if kind not in ("flow", "row", "stack", "cycle", "hub"):
        raise SystemExit("unknown art kind " + kind)
    parts = []
    if items[0][0] == "center":
        parts.append(vlist.head(items[0][1]))
        items = items[1:]
    parts.append(vlist.rows(items, kind in ("flow", "cycle", "stack")))
    if kind == "cycle":
        parts.append(vlist.head("🔁 then the cycle repeats from the top"))
    return vlist.art(*parts)

def markdownish(lines):
    out, mode = [], None
    def close():
        nonlocal mode
        if mode:
            out.append({"ul": "</ul>", "ol": "</ol>", "table": "</table>", "pre": "</pre>"}[mode])
            mode = None
    for line in lines:
        s = line.strip()
        if s == "```":
            if mode == "pre":
                close()
            else:
                close(); out.append("<pre>"); mode = "pre"
            continue
        if mode == "pre":
            out.append(html.escape(line, quote=False)); continue
        if not s:
            close(); continue
        if s.startswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            tag = "td"
            if mode != "table":
                close(); out.append("<table>"); mode = "table"; tag = "th"
            out.append("<tr>" + "".join(f"<{tag}>{c}</{tag}>" for c in cells) + "</tr>")
        elif s.startswith("- ") or re.match(r"\d+\. ", s):
            kind = "ul" if s.startswith("- ") else "ol"
            if mode != kind:
                close(); out.append(f"<{kind}>"); mode = kind
            out.append("<li>" + re.sub(r"^(- |\d+\. )", "", s) + "</li>")
        elif s.startswith("<") or s.startswith("{{"):
            close(); out.append(s)
        else:
            close(); out.append(f"<p>{s}</p>")
    close()
    return "\n".join(out)

def inline(text):
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    return re.sub(r"\[\[q:(.+?)\]\]", lambda m: quote(m.group(1)), text)

def body(lines):
    out, buf, i = [], [], 0
    def flush():
        if buf:
            out.append(markdownish(buf)); buf.clear()
    while i < len(lines):
        s = lines[i].strip()
        if s == "@defs" or s.startswith("@art "):
            flush()
            j = i + 1
            while j < len(lines) and lines[j].strip() and "::" in lines[j]:
                j += 1
            rows = [x.strip() for x in lines[i + 1:j]]
            if s == "@defs":
                trs = "".join(f"<tr><td>{inline(t.strip())}</td><td>{quote(q.strip())}</td></tr>" for t, q in (r.split("::", 1) for r in rows))
                out.append(f'<p class="mut">Exact words from the textbook.</p><table><tr><th style="width:24%">Term</th><th>Definition</th></tr>{trs}</table>')
            else:
                out.append(drawing(s.split()[1], rows))
            i = j
            continue
        buf.append(inline(lines[i]))
        i += 1
    flush()
    return "\n".join(out)

def img(m):
    n, cap = m.group(1), m.group(2)
    pre = "e5" if n.startswith("e5:") else ""
    n = n.replace("e5:", "")
    path = f"img/{pre}fig{n.replace('.', '_')}.png"
    import os
    if not os.path.exists("../study-material/" + path):
        raise SystemExit("missing figure " + path)
    return f'<p class="draw">✏️ Draw: {cap} (Figure {n})</p><img class="ansfig" src="{path}" alt="{html.escape(cap)}">'

def slide(title, content, say, more=""):
    m = f"<more>{more}</more>" if more else ""
    return f'<slide t="{title}">\n{content}\n{m}\n<say>{say}</say>\n</slide>\n'

def convert(n):
    lines = open(f"src/m{n}.txt", encoding="utf-8").read().split("\n")
    out, answers, papers, twenty = [], {"ten": [], "five": []}, [], []
    card = None
    def end_card():
        nonlocal card
        if card:
            ls = card["lines"]
            if "@more" in ls:
                k = ls.index("@more"); main, more = ls[:k], ls[k + 1:]
            else:
                main, more = ls, []
            out.append(slide(card["t"], body(main), inline(" ".join(card["say"])), body(more)))
            card = None
    i = 0
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if s.startswith("=== "):
            end_card()
            num, title, goals = [x.strip() for x in s[4:].split("|")]
            say = ""
            if i + 1 < len(lines) and lines[i + 1].startswith("> "):
                say = lines[i + 1][2:]; i += 1
            out.append(f'<session n="{num}" t="{title}" goals="{"|".join(g.strip() for g in goals.split(";"))}">\n<say>{inline(say)}</say>\n')
        elif s.startswith("## "):
            end_card()
            card = {"t": s[3:].replace('"', "'"), "lines": [], "say": []}
        elif s.startswith("@ten ") or s.startswith("@five "):
            end_card()
            kind, q = s[1:].split(" ", 1)
            j = i + 1
            while lines[j].strip() != "@end":
                j += 1
            ans = body([re.sub(r"\{\{img:([^|]+)\|(.+?)\}\}", img, x) for x in lines[i + 1:j]])
            answers[kind].append((q, ans))
            i = j
        elif s.startswith("@twenty "):
            end_card()
            q, parts = s[8:].split("::")
            twenty.append((q.strip(), [p.strip() for p in parts.split("+")]))
        elif s.startswith("@paper "):
            end_card()
            papers += [[x.strip() for x in p.split("+")] for p in s[7:].split("|")]
        elif s.startswith("> ") and card:
            card["say"].append(s[2:])
        elif card:
            card["lines"].append(line)
        elif s:
            raise SystemExit(f"stray line {i+1}: {s}")
        i += 1
    end_card()

    bank = {chr(ord("A") + k): (q, a, 10) for k, (q, a) in enumerate(answers["ten"])}
    bank.update({chr(ord("a") + k): (q, a, 5) for k, (q, a) in enumerate(answers["five"])})
    for k, (q, parts) in enumerate(twenty):
        bank["XYZ"[k]] = (q, "".join(f"<h3>Part: {bank[p][0]}</h3>{bank[p][1]}" for p in parts), 20)
    def table(head, keys):
        return f'<table><tr><th colspan="3">{head}</th></tr>' + "".join(
            f'<tr><td style="width:60px">{x}</td><td style="font-weight:400">{bank[x][0]}</td><td style="width:70px">{bank[x][2]}</td></tr>' for x in keys) + "</table>"
    tables = "".join(table("Single question = 20 marks", ["XYZ"[k]]) for k in range(len(twenty)))
    for k, p in enumerate(papers, 1):
        total = sum(bank[x][2] for x in p)
        assert total == 20, (n, p, total)
        tables += table(f'Practice {k} &nbsp;({" + ".join(str(bank[x][2]) for x in p)}) = 20 marks', p)
    exam = slide("Exam pattern: how to score 20 marks",
        '<table><tr><th>Question type</th><th>Write about</th><th>A good answer has</th></tr>'
        '<tr><td>20 marks</td><td>5 to 6 pages</td><td>Introduction, every sub-topic under its own heading with its diagram, conclusion</td></tr>'
        '<tr><td>10 marks</td><td>2 to 3 pages</td><td>Definition, neat diagram, 6 to 10 explained points, example or merits and demerits, conclusion</td></tr>'
        '<tr><td>5 marks</td><td>About 1 page</td><td>Definition, small diagram or table, 4 to 6 points</td></tr></table>'
        '<div class="cards c4"><div><b>One 20</b>One broad topic. Use headings.</div><div><b>10 + 10</b>Two big topics. Split time equally.</div><div><b>10 + 5 + 5</b>One big, two short.</div><div><b>5 + 5 + 5 + 5</b>Four short topics.</div></div>'
        '<p class="mut">Page lengths are a guide, not a university rule.</p>',
        "Tell students that the diagram is the fastest way to earn marks.")
    exam += slide("Sample 20-mark questions",
        "<p><b>The paper has one 20-mark question from this module.</b> These are practice versions of it. The letters point to the model answers in the next steps.</p>" + tables,
        "Give one practice question as a timed test or as homework. These are practice questions, not predictions of the actual paper.")
    for marks in (20, 10, 5):
        det = "".join(f'<details><summary>{k}. {q} <span class="mk">{marks} marks</span></summary>{a}</details>' for k, (q, a, m) in bank.items() if m == marks)
        if det:
            exam += slide(f"{marks}-mark model answers", "<p>Click a question to open the answer.</p>" + det, "Open one answer and show its structure: definition, diagram, points, conclusion.")
    result = "".join(out)
    k = result.rfind('<slide t="Module')
    result = result[:k] + exam + result[k:] if k > 0 else result + exam
    open(f"src/d{n}.html", "w", encoding="utf-8").write(result)
    print(f"m{n}: {result.count('<slide ')} steps, {result.count('{{fig:')} textbook figures, {result.count(chr(34) + 'art' + chr(34))} drawings, "
          f"{len(twenty)} twenty, {len(answers['ten'])} ten, {len(answers['five'])} five")
    if MISSING:
        print("NOT FOUND VERBATIM IN BOOK:")
        for q in MISSING:
            print("  -", q)
        MISSING.clear()

if __name__ == "__main__":
    for n in sys.argv[1:]:
        convert(int(n))
