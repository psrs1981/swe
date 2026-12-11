"""Inline SVG diagrams for the Module 2 case studies (use case, ERD, DFD for the recruitment and auction cases)."""
from html import escape

FONT = 'font-family="Segoe UI,Arial,sans-serif"'


def wrap(body, w, h, caption):
    return (f'<div class="art"><svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" {FONT} font-size="15">'
            '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            '<path d="M0,0 L10,5 L0,10 z" fill="#334155"/></marker></defs>'
            f'{body}</svg><span>{escape(caption)}</span></div>')


def text(x, y, s, anchor="middle", size=15, weight=400, fill="#17203a"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{fill}">{escape(s)}</text>'


def lines(x, y, parts, gap=18, **kw):
    return "".join(text(x, y + i * gap, p, **kw) for i, p in enumerate(parts))


def actor(x, y, name):
    return (f'<g stroke="#334155" stroke-width="2" fill="none"><circle cx="{x}" cy="{y}" r="10"/>'
            f'<path d="M{x},{y+10} v28 M{x-16},{y+20} h32 M{x},{y+38} l-14,22 M{x},{y+38} l14,22"/></g>'
            + text(x, y + 80, name, weight=700, size=14))


def usecase(cx, cy, label, color):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="105" ry="25" fill="{color}22" stroke="{color}" stroke-width="2"/>'
            + text(cx, cy + 5, label, size=14))


def uc_diagram(title, left, right, cases, links, color, caption):
    """left/right: actor names, cases: oval labels, links: (side, actor index, case index)"""
    n = len(cases)
    H = max(80 + 62 * n, 80 + 110 * max(len(left), len(right)), 320)
    W = 760
    cx = 380
    ys = [70 + i * (H - 110) / max(1, n - 1) for i in range(n)] if n > 1 else [H / 2]
    body = f'<rect x="215" y="14" width="330" height="{H-28}" rx="14" fill="#fff" stroke="{color}" stroke-width="2.5"/>'
    body += text(cx, 38, title, weight=700, fill=color)
    def pos(count, i):
        return 60 + (i + .5) * (H - 120) / count
    ay = {}
    for side, names, x in (("L", left, 90), ("R", right, 670)):
        for i, nm in enumerate(names):
            y = pos(len(names), i)
            ay[(side, i)] = (x, y + 20)
            body += actor(x, y, nm)
    for side, a, c in links:
        x, y = ay[(side, a)]
        ex = 275 if side == "L" else 485
        body += f'<line x1="{x + (22 if side == "L" else -22)}" y1="{y}" x2="{ex}" y2="{ys[c]}" stroke="#64748b" stroke-width="1.6"/>'
    for y, label in zip(ys, cases):
        body += usecase(cx, y, label, color)
    return wrap(body, W, H, caption)


def uc_recruit():
    return uc_diagram("Recruitment system", ["Job seeker", "Technical manager"], ["HR officer"],
                      ["Apply for job", "Short-list candidates", "Conduct tests and interviews", "Display selected list", "Send offer details"],
                      [("L", 0, 0), ("L", 0, 3), ("L", 1, 3), ("L", 1, 2), ("R", 0, 1), ("R", 0, 2), ("R", 0, 3), ("R", 0, 4), ("R", 0, 0)],
                      "#0d9488", "Use case diagram: recruitment procedure")


def uc_auction():
    return uc_diagram("Online auction system", ["Seller", "Purchaser"], ["Payment provider", "Website owner"],
                      ["List items", "Register / log in", "Place bid", "Pay cut-off price", "Close auction", "Send confirmation"],
                      [("L", 0, 0), ("L", 1, 1), ("L", 0, 1), ("L", 1, 2), ("L", 1, 3), ("R", 0, 3), ("R", 1, 4), ("R", 1, 5), ("L", 1, 5)],
                      "#d97706", "Use case diagram: online auction sales")


def entity(x, y, name, attrs, color, w=150):
    h = 44 + 20 * len(attrs)
    body = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#fff" stroke="{color}" stroke-width="2.5"/>'
    body += f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="8" fill="{color}"/>'
    body += text(x + w / 2, y + 21, name, weight=700, fill="#fff")
    for i, a in enumerate(attrs):
        body += text(x + 12, y + 52 + i * 20, a, anchor="start", size=13)
    return body, (x, y, w, h)


def link(a, b, label_a, label_b, name, color="#334155"):
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    if bx > ax + aw - 5:
        x1, y1, x2, y2 = ax + aw, ay + ah / 2, bx, by + bh / 2
    elif ax > bx + bw - 5:
        x1, y1, x2, y2 = ax, ay + ah / 2, bx + bw, by + bh / 2
    elif by > ay:
        x1, y1, x2, y2 = ax + aw / 2, ay + ah, bx + bw / 2, by
    else:
        x1, y1, x2, y2 = ax + aw / 2, ay, bx + bw / 2, by + bh
    body = f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2"/>'
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    body += f'<rect x="{mx-36}" y="{my-12}" width="72" height="22" rx="11" fill="#fff" stroke="#cbd5e1"/>' + text(mx, my + 4, name, size=12, fill="#475569")
    t = .13
    body += text(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t - 6, label_a, size=13, weight=700, fill="#b91c1c")
    body += text(x1 + (x2 - x1) * (1 - t), y1 + (y2 - y1) * (1 - t) - 6, label_b, size=13, weight=700, fill="#b91c1c")
    return body


def erd_recruit():
    c = "#0d9488"
    b1, A = entity(20, 30, "Candidate", ["candidate_id (key)", "name", "qualification", "skills", "contact"], c)
    b2, B = entity(310, 30, "Application", ["application_id (key)", "date", "status"], c)
    b3, C = entity(610, 30, "Vacancy", ["vacancy_id (key)", "post", "skills needed", "seats"], c)
    b4, D = entity(310, 230, "Interview", ["interview_id (key)", "round", "date", "marks"], c)
    body = b1 + b2 + b3 + b4 + link(A, B, "1", "N", "makes") + link(C, B, "1", "N", "receives") + link(B, D, "1", "N", "leads to")
    return wrap(body, 780, 370, "ERD: recruitment (1 = one, N = many)")


def erd_auction():
    c = "#d97706"
    b1, U = entity(20, 30, "User", ["user_id (key)", "name", "e-mail", "password"], c)
    b2, Bd = entity(310, 30, "Bid", ["bid_id (key)", "amount", "time"], c)
    b3, I = entity(610, 30, "Item", ["item_id (key)", "name", "description", "cut-off price", "closing time"], c)
    b4, P = entity(610, 240, "Purchase", ["purchase_id (key)", "price paid", "date"], c)
    body = b1 + b2 + b3 + b4 + link(U, Bd, "1", "N", "places") + link(I, Bd, "1", "N", "receives") + link(I, P, "1", "1", "ends in")
    return wrap(body, 780, 390, "ERD: online auction (1 = one, N = many)")


def box(x, y, w, h, label, color):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{color}1a" stroke="{color}" stroke-width="2"/>'
            + text(x + w / 2, y + h / 2 + 5, label, weight=700, size=14))


def arrow(x1, y1, x2, y2, label, dx=0, dy=-6):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#334155" stroke-width="1.8" marker-end="url(#ah)"/>'
            + text((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, label, size=12, fill="#475569"))


def dfd(center, ext_left, ext_right, store, color, caption):
    """level 0: one process, external entities left and right, one data store below"""
    body = f'<circle cx="380" cy="170" r="78" fill="{color}22" stroke="{color}" stroke-width="3"/>' + lines(380, 160, center, weight=700)
    def side(items, x, anchor):
        out = ""
        n = len(items)
        for i, (name, fin, fout) in enumerate(items):
            y = 60 + i * (220 / max(1, n - 1)) if n > 1 else 150
            out += box(x, y - 22, 130, 44, name, color)
            if anchor == "L":
                if fin:
                    out += arrow(x + 130, y - 6, 306, 170 + (y - 170) * .35 - 4, fin, dy=-6)
                if fout:
                    out += arrow(310, 170 + (y - 170) * .35 + 10, x + 130, y + 10, fout, dy=26)
            else:
                if fin:
                    out += arrow(x, y - 6, 454, 170 + (y - 170) * .35 - 4, fin, dy=-6)
                if fout:
                    out += arrow(450, 170 + (y - 170) * .35 + 10, x, y + 10, fout, dy=26)
        return out
    body += side(ext_left, 10, "L") + side(ext_right, 640, "R")
    body += f'<line x1="300" y1="340" x2="460" y2="340" stroke="#334155" stroke-width="2"/><line x1="300" y1="376" x2="460" y2="376" stroke="#334155" stroke-width="2"/>'
    body += text(380, 363, store, weight=700, size=14)
    body += arrow(366, 248, 366, 340, "write", dx=-24, dy=0) + arrow(396, 340, 396, 248, "read", dx=24, dy=0)
    return wrap(body, 780, 400, caption)


def dfd_recruit():
    return dfd(["Recruitment", "system"],
               [("Job seeker", "application", "test / interview call"), ("Technical manager", "requirement", "selected list")],
               [("HR officer", "decisions", "applications, results")],
               "Candidate file", "#0d9488", "Data flow diagram, level 0: recruitment")


def dfd_auction():
    return dfd(["Auction", "system"],
               [("Seller", "item list", "sale report"), ("Purchaser", "bid / payment", "confirmation")],
               [("Payment provider", "payment OK", "payment request")],
               "Bid database", "#d97706", "Data flow diagram, level 0: online auction")


def arch_auction():
    c = "#d97706"
    body = ""
    layers = [("Screens (user interface)", "item page · bid box · confirmation"), ("Business rules", "register · list item · validate bid · close auction"), ("Data layer", "user table · item table · bid database")]
    for i, (t, sub) in enumerate(layers):
        y = 20 + i * 100
        body += f'<rect x="120" y="{y}" width="520" height="70" rx="12" fill="{c}{["33","22","14"][i]}" stroke="{c}" stroke-width="2.5"/>'
        body += text(380, y + 30, t, weight=700, size=17) + text(380, y + 54, sub, size=13, fill="#475569")
        if i < 2:
            body += f'<line x1="380" y1="{y+70}" x2="380" y2="{y+100}" stroke="#334155" stroke-width="2" marker-end="url(#ah)"/>'
    body += text(395, 110, "uses", anchor="start", size=13, fill="#475569") + text(395, 210, "uses", anchor="start", size=13, fill="#475569")
    body += f'<rect x="660" y="20" width="90" height="270" rx="10" fill="none" stroke="#94a3b8" stroke-dasharray="6 4"/>' + text(705, 160, "Security", size=13, weight=700, fill="#475569") + text(705, 178, "across all", size=12, fill="#475569")
    return wrap(body, 780, 320, "Layered architecture: online auction (each layer uses the one below)")


def acd(center, near, color, caption):
    """context diagram: the system box in the middle, neighbours with a kind label"""
    body = f'<rect x="300" y="130" width="180" height="90" rx="12" fill="{color}22" stroke="{color}" stroke-width="3"/>' + lines(390, 170, center, weight=700, size=16)
    spots = [(20, 20), (590, 20), (20, 260), (590, 260), (305, 10), (305, 300)]
    for (name, kind), (x, y) in zip(near, spots):
        body += box(x, y, 170, 50, name, color) + text(x + 85, y + 68 if y < 100 else y - 8, kind, size=12, fill="#475569")
        tx = x + 85
        ty = y + 50 if y < 100 else y
        body += arrow(tx, ty, 390 + (tx - 390) * .35, 130 if y < 100 else 220, "")
    return wrap(body, 780, 360, caption)


def acd_recruit():
    return acd(["Recruitment", "system"], [("Job seeker", "actor"), ("HR officer", "actor"), ("E-mail service", "subordinate"), ("Placement portal", "peer"), ("Technical manager", "actor")], "#0d9488",
               "Architectural context diagram: recruitment")


def acd_auction():
    return acd(["Online auction", "system"], [("Seller", "actor"), ("Purchaser", "actor"), ("Payment gateway", "subordinate"), ("Product database", "peer"), ("E-mail service", "subordinate")], "#d97706",
               "Architectural context diagram: online auction")


def graph(nodes, edges, labels, color, caption, w=780, h=360):
    """control flow graph: nodes {id: (x, y)}, edges [(a, b, label)], labels {id: caption under node}"""
    import math
    body = ""
    for a, b, lab in edges:
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        d = math.hypot(x2 - x1, y2 - y1) or 1
        sx, sy, ex, ey = x1 + (x2 - x1) / d * 22, y1 + (y2 - y1) / d * 22, x2 - (x2 - x1) / d * 24, y2 - (y2 - y1) / d * 24
        body += f'<line x1="{sx}" y1="{sy}" x2="{ex}" y2="{ey}" stroke="#334155" stroke-width="2" marker-end="url(#ah)"/>'
        if lab:
            body += text((sx + ex) / 2 + (12 if x2 >= x1 else -12), (sy + ey) / 2 - 2, lab, size=13, weight=700, fill="#b91c1c")
    for k, (x, y) in nodes.items():
        body += f'<circle cx="{x}" cy="{y}" r="21" fill="{color}22" stroke="{color}" stroke-width="2.5"/>' + text(x, y + 5, str(k), weight=700)
        if k in labels:
            body += text(x + 32, y + 5, labels[k], anchor="start", size=13, fill="#475569")
    return wrap(body, w, h, caption)


def flow_recruit():
    n = {1: (180, 30), 2: (180, 100), 3: (180, 190), 4: (100, 270), 5: (330, 270), 6: (180, 335)}
    e = [(1, 2, ""), (2, 3, "yes"), (2, 5, "no"), (3, 4, "yes"), (3, 5, "no"), (4, 6, ""), (5, 6, "")]
    lab = {1: "read candidate", 2: "skills ok?", 3: "experience ≥ 2?", 4: "add to short-list", 5: "reject", 6: "end"}
    return graph(n, e, {k: v for k, v in lab.items() if k in (1, 2, 5)} | {4: "", 6: ""}, "#0d9488",
                 "Flow graph: shortlist(). N = 6, E = 7, V(G) = 7 − 6 + 2 = 3", 560, 365).replace("</svg>", text(400, 210, "3 = experience ≥ 2 years?", anchor="start", size=13, fill="#475569") + text(400, 230, "4 = add to short-list", anchor="start", size=13, fill="#475569") + text(400, 250, "6 = end", anchor="start", size=13, fill="#475569") + "</svg>")


def flow_auction():
    n = {1: (180, 30), 2: (180, 100), 3: (180, 190), 4: (90, 270), 5: (440, 270), 6: (270, 265), 7: (180, 335)}
    e = [(1, 2, ""), (2, 3, "yes"), (2, 5, "no"), (3, 4, "yes"), (3, 6, "no"), (4, 7, ""), (5, 7, ""), (6, 7, "")]
    lab = {1: "read bid", 2: "auction open?", 3: "amount higher?", 5: "refuse (closed)"}
    return graph(n, e, lab, "#d97706", "Flow graph: placeBid(). N = 7, E = 8, V(G) = 8 − 7 + 2 = 3", 640, 365).replace("</svg>", text(400, 60, "4 = store bid", anchor="start", size=13, fill="#475569") + text(400, 80, "6 = refuse (too low)", anchor="start", size=13, fill="#475569") + text(400, 100, "7 = end", anchor="start", size=13, fill="#475569") + "</svg>")


LIB = {k: v for k, v in globals().items() if k.split("_")[0] in ("uc", "erd", "dfd", "arch", "acd", "flow") and callable(v) and not k.startswith("_")}
LIB = {k: v for k, v in LIB.items() if k in ("uc_recruit", "uc_auction", "erd_recruit", "erd_auction", "dfd_recruit", "dfd_auction", "arch_auction", "acd_recruit", "acd_auction", "flow_recruit", "flow_auction")}
