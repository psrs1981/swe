# Hand-drawn SVG illustrations for the Module 1 cards that had no picture.
import re, math, html
from build import wrap

C = ["#2563eb", "#0d9488", "#c2640a", "#c0266d", "#6d28d9", "#15803d", "#dc2626", "#0891b2"]
INK, W = "#17203a", 1000

def T(x, y, s, size=20, fill=INK, bold=True, n=99, anchor="middle"):
    ls = wrap(s, n)
    y0 = y - (len(ls) - 1) * size * 0.6 + size * 0.35
    return "".join(f'<text x="{x:.0f}" y="{y0 + k*size*1.2:.0f}" text-anchor="{anchor}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{fill}">{html.escape(l)}</text>' for k, l in enumerate(ls))
def E(x, y, e, size=44):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="middle" font-size="{size}">{e}</text>'
def R(x, y, w, h, fill, rx=14, stroke="none", sw=0):
    return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def O(x, y, r, fill, extra=""):
    return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{fill}" {extra}/>'
def L(x1, y1, x2, y2, col="#7b849c", sw=4, dash=""):
    return f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-dasharray="{dash}"/>'
def A(x1, y1, x2, y2, col="#7b849c", sw=5):
    a = math.atan2(y2 - y1, x2 - x1)
    p = " ".join(f"{x2 - 16*math.cos(a+d):.0f},{y2 - 16*math.sin(a+d):.0f}" for d in (-0.45, 0.45))
    return L(x1, y1, x2 - 10*math.cos(a), y2 - 10*math.sin(a), col, sw) + f'<polygon points="{x2:.0f},{y2:.0f} {p}" fill="{col}"/>'
def tile(x, y, w, h, col, icon, title, sub="", size=19):
    out = R(x, y, w, h, col, 16)
    out += E(x + w/2, y + 44, icon, 36) + T(x + w/2, y + 74 if sub else y + h - 28, title, size, "#fff", True, int(w/(size*0.56)))
    if sub:
        out += T(x + w/2, y + h - 30, sub, 15, "#fff", False, int(w/8.2))
    return out

def software():
    o = O(380, 150, 140, "#2563eb", 'opacity=".85"') + O(620, 150, 140, "#0d9488", 'opacity=".85"') + O(500, 330, 140, "#c2640a", 'opacity=".85"')
    o += E(345, 105, "⚙️") + T(345, 150, "Programs", 24, "#fff") + T(345, 182, "instructions", 17, "#fff", False)
    o += E(655, 105, "🗄️") + T(655, 150, "Data", 24, "#fff") + T(655, 182, "data structures", 17, "#fff", False)
    o += E(500, 340, "📄") + T(500, 385, "Documents", 24, "#fff") + T(500, 415, "descriptive information", 17, "#fff", False)
    o += O(500, 205, 54, INK) + T(500, 205, "SOFTWARE", 16, "#fff")
    return 480, o
def engineering():
    o = f'<polygon points="110,110 500,10 890,110" fill="{INK}"/>' + T(500, 80, "SOFTWARE ENGINEERING", 24, "#fff")
    for i, (ic, t) in enumerate([("🧭", "Systematic"), ("📏", "Disciplined"), ("📊", "Quantifiable")]):
        x = 175 + i*240
        o += R(x, 120, 170, 200, C[i], 8) + E(x+85, 200, ic, 56) + T(x+85, 265, t, 22, "#fff")
    o += R(110, 330, 780, 76, "#5b6478", 10) + T(500, 368, "🛠 Development   →   🖥 Operation   →   🔧 Maintenance", 22, "#fff")
    return 415, o
def why():
    o = ""
    pts = [(190, 80, "👥", "Many stakeholders", "Understand the problem"), (810, 80, "🕸️", "Growing complexity", "Design carefully"),
           (190, 340, "🚨", "Heavy reliance", "High quality"), (810, 340, "⏳", "Long life", "Maintainable")]
    for i, (x, y, ic, t, s) in enumerate(pts):
        o += A(500 + (x-500)*0.32, 210 + (y-210)*0.32, x - (140 if x > 500 else -140), y, C[i])
        o += R(x-140, y-62, 280, 124, C[i]) + E(x, y-16, ic, 36) + T(x, y+18, t, 20, "#fff") + T(x, y+44, "➜ " + s, 17, "#fff", False)
    o += O(500, 210, 95, INK) + E(500, 195, "💻", 50) + T(500, 240, "Engineer it", 20, "#fff")
    return 420, o
def umbrella():
    o = ""
    cx, cy, rx, ry = 500, 300, 480, 270
    names = [("Project tracking", "📅"), ("Risk management", "⚠️"), ("Quality assurance", "✅"), ("Technical reviews", "🔍"),
             ("Measurement", "📏"), ("Configuration mgmt", "🗂️"), ("Reusability mgmt", "♻️"), ("Work products", "📄")]
    for i in range(8):
        a1, a2 = math.pi + i*math.pi/8, math.pi + (i+1)*math.pi/8
        o += f'<path d="M{cx},{cy} L{cx+rx*math.cos(a1):.0f},{cy+ry*math.sin(a1):.0f} A{rx},{ry} 0 0 1 {cx+rx*math.cos(a2):.0f},{cy+ry*math.sin(a2):.0f} Z" fill="{C[i]}" stroke="#fff" stroke-width="4"/>'
    for i, (t, ic) in enumerate(names):
        a = math.pi + (i+0.5)*math.pi/8
        x, y = cx + rx*0.74*math.cos(a), cy + ry*0.74*math.sin(a)
        o += E(x, y-14, ic, 30) + T(x, y+24, t, 16, "#fff", True, 11)
    o += L(500, 300, 500, 470, INK, 12) + f'<path d="M500,470 q0,40 -34,36 q-22,-4 -22,-24" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
    for i, (t, ic) in enumerate([("Communication", "💬"), ("Planning", "🗺️"), ("Modeling", "📐"), ("Construction", "🏗️"), ("Deployment", "🚀")]):
        x = 20 + i*196 + (0 if i < 3 else 0)
        o += R(x, 340, 176, 100, "#fff", 14, INK, 3) + E(x+88, 384, ic, 32) + T(x+88, 420, t, 18)
        if i < 4:
            o += A(x+178, 390, x+196, 390, INK, 4)
    o += R(494, 436, 12, 30, INK, 0)
    o += T(250, 490, "Umbrella = activities over the whole project", 17, "#5b6478") + T(780, 490, "Below = framework activities", 17, "#5b6478")
    return 520, o
def framework():
    o = f'<ellipse cx="500" cy="240" rx="340" ry="170" fill="none" stroke="#c5ccde" stroke-width="16"/>'
    items = [("💬", "Communication", "listen to the customer"), ("🗺️", "Planning", "make the map"), ("📐", "Modeling", "sketch the design"), ("🏗️", "Construction", "code and test"), ("🚀", "Deployment", "deliver, get feedback")]
    for i, (ic, t, s) in enumerate(items):
        a = -math.pi/2 + 2*math.pi*i/5
        x, y = 500 + 340*math.cos(a), 240 + 170*math.sin(a)
        o += tile(x-105, y-62, 210, 124, C[i], ic, f"{i+1}. {t}", s, 18)
    o += T(500, 240, "Each round = one increment", 20, "#5b6478", True, 16)
    return 480, o
def taskset():
    o = T(250, 22, "Small project: 6 tasks", 22, C[0]) + T(750, 22, "Large project: 12 tasks", 22, C[2])
    for i in range(6):
        o += R(120 + i*8, 330 - i*30, 260 - i*16, 26, C[0], 6)
    for i in range(12):
        o += R(590 + i*6, 330 - i*24, 320 - i*12, 20, C[2], 5)
    o += E(70, 355, "🏠", 60) + E(955, 355, "🏙️", 60) + T(250, 385, "light and informal", 18, "#5b6478") + T(750, 385, "deep and formal", 18, "#5b6478")
    o += E(500, 210, "🎯", 60) + T(500, 260, "Same goal", 20) + A(450, 240, 400, 280) + A(550, 240, 600, 280)
    return 400, o
def pattern():
    o = tile(30, 60, 250, 150, C[6], "😟", "Problem", "customer needs are unclear") + A(290, 135, 360, 135)
    o += tile(375, 60, 250, 150, C[4], "📋", "Process pattern", "name, context, solution") + A(635, 135, 705, 135)
    o += tile(720, 60, 250, 150, C[5], "😀", "Proven solution", "reuse it, do not reinvent")
    return 230, o
def practice():
    o = ""
    for i, (ic, t, s) in enumerate([("👂", "1. Understand", "the problem"), ("🧠", "2. Plan", "a solution"), ("⌨️", "3. Carry out", "the plan"), ("🔍", "4. Examine", "the result")]):
        x = 20 + i*250
        o += tile(x, 30 + i*45, 210, 150, C[i], ic, t, s, 21)
        if i < 3:
            o += A(x+212, 105 + i*45, x+248, 150 + i*45, INK)
    return 340, o
def hooker():
    o = O(500, 250, 80, INK) + T(500, 250, "7 Principles", 21, "#fff", True, 11)
    items = [("💎", "Provide value"), ("✂️", "Keep it simple"), ("🔭", "Keep the vision"), ("🤝", "Others will use it"), ("🔮", "Open to future"), ("♻️", "Plan reuse"), ("🤔", "Think!")]
    for i, (ic, t) in enumerate(items):
        a = -math.pi/2 + 2*math.pi*i/7
        x, y = 500 + 330*math.cos(a), 250 + 190*math.sin(a)
        o += L(500 + 80*math.cos(a), 250 + 80*math.sin(a), x, y, C[i]) + R(x-105, y-48, 210, 96, C[i]) + E(x, y-6, ic, 32) + T(x, y+30, f"{i+1}. {t}", 18, "#fff")
    return 500, o
def safehome():
    o = f'<polygon points="230,160 500,20 770,160" fill="{C[6]}"/>' + R(270, 158, 460, 250, "#eef4ff", 0, INK, 5)
    o += R(450, 290, 100, 118, "#c2640a", 6) + O(532, 350, 6, "#fff")
    o += R(440, 180, 120, 80, INK, 12) + E(500, 222, "📶", 32) + T(500, 250, "wireless box", 15, "#fff")
    for x, y, ic, t in [(330, 210, "📷", "camera"), (670, 210, "🚨", "alarm"), (330, 340, "🚪", "sensor"), (670, 340, "❄️", "A/C control")]:
        o += L(500 + (60 if x > 500 else -60), 220, x, y, C[0], 3, "8 8") + O(x, y, 40, "#fff", f'stroke="{C[0]}" stroke-width="4"') + E(x, y+10, ic, 30) + T(x, y+58, t, 16)
    o += E(90, 250, "🖥️", 70) + T(90, 290, "Homeowner's PC", 17) + A(150, 235, 262, 235, C[1])
    o += E(910, 250, "💰", 70) + T(910, 290, "$30–40 million", 17) + T(910, 314, "second year", 15, "#5b6478", False)
    return 420, o
def teamlines():
    def team(cx, n, col):
        pts = [(cx + 120*math.cos(-math.pi/2 + 2*math.pi*i/n), 180 + 120*math.sin(-math.pi/2 + 2*math.pi*i/n)) for i in range(n)]
        s = "".join(L(*p, *q, col, 3) for i, p in enumerate(pts) for q in pts[i+1:])
        return s + "".join(O(x, y, 27, "#fff", f'stroke="{col}" stroke-width="4"') + E(x, y+10, "🧑", 28) for x, y in pts)
    o = team(220, 3, C[5]) + team(750, 8, C[6]) + A(390, 180, 560, 180, INK) + T(475, 150, "add people", 19)
    o += T(220, 345, "3 people = 3 communication lines", 20, C[5]) + T(750, 345, "8 people = 28 lines", 20, C[6])
    return 370, o
def costchange():
    o = L(90, 330, 960, 330, INK) + L(90, 330, 90, 30, INK) + T(520, 385, "Time when the change is asked  →", 19) + f'<g transform="rotate(-90 40 180)">{T(40, 180, "Cost of change", 19)}</g>'
    for i, (t, h) in enumerate([("Requirements", 24), ("Design", 60), ("Coding", 110), ("Testing", 190), ("After delivery", 285)]):
        x = 130 + i*170
        o += R(x, 330-h, 120, h, C[5] if i < 1 else C[2] if i < 3 else C[6], 6) + T(x+60, 352, t, 17)
    o += T(300, 70, "✂️ Change before stitching is cheap", 21)
    return 400, o
def iceberg():
    o = R(0, 150, 1000, 290, "#d6ecff", 0) + f'<polygon points="440,150 500,40 565,150" fill="#fff" stroke="{C[0]}" stroke-width="4"/>'
    o += f'<polygon points="440,150 565,150 760,260 690,400 430,425 270,300" fill="#7fb2f0" stroke="{C[0]}" stroke-width="4"/>'
    o += T(730, 70, "Before first delivery", 22) + T(730, 100, "“the program works”", 17, "#5b6478", False) + A(640, 80, 545, 95, INK)
    o += T(505, 260, "60–80% of all effort", 30) + T(505, 300, "comes AFTER first delivery", 21) + T(505, 345, "fix · adapt · enhance · support", 19, INK, False)
    return 440, o
def waterfall():
    o = ""
    for i, (ic, t, s) in enumerate([("💬", "Communication", "requirements"), ("🗺️", "Planning", "estimate, schedule"), ("📐", "Modeling", "analysis, design"), ("🏗️", "Construction", "code, test"), ("🚀", "Deployment", "delivery, support")]):
        x, y = 20 + i*185, 15 + i*80
        o += R(x, y, 230, 66, C[i], 10) + E(x+34, y+45, ic, 30) + T(x+138, y+24, t, 19, "#fff") + T(x+138, y+49, s, 14, "#fff", False)
        if i < 4:
            o += f'<path d="M{x+232},{y+34} q36,4 34,44" fill="none" stroke="#38bdf8" stroke-width="9" stroke-linecap="round"/>'
    o += E(110, 330, "🌊", 80) + T(200, 380, "Water flows only downward", 20, "#5b6478")
    return 405, o
def latefail():
    o = L(40, 150, 960, 150, INK, 8)
    for i, (t, x) in enumerate([("Requirements", 40), ("Design", 270), ("Code", 500), ("Test", 730)]):
        o += R(x+4, 125, 220 if i < 3 else 150, 50, C[i], 8) + T(x+110 if i < 3 else x+80, 150, t, 20, "#fff")
    o += E(940, 165, "💥", 60) + T(850, 60, "Customer sees software only here", 19, C[6], True, 20)
    o += E(150, 60, "😊", 44) + T(150, 100, "“All is fine”", 18) + E(500, 235, "⏸️", 44) + T(500, 275, "Blocking states: people wait for each other", 19)
    return 295, o
def balance():
    o = f'<polygon points="470,340 530,340 500,120" fill="{INK}"/>' + L(190, 90, 810, 150, INK, 10)
    o += tile(60, 110, 260, 150, C[5], "👍", "Benefit", "users see it early") + tile(680, 170, 260, 150, C[6], "⚠️", "Danger", "rough version becomes the product")
    return 350, o
def spiralrings():
    o = ""
    for r, col in [(230, C[4]), (165, C[1]), (100, C[0])]:
        o += f'<circle cx="300" cy="245" r="{r}" fill="{col}" opacity=".9"/>'
    o += T(300, 245, "Concept", 22, "#fff") + T(300, 115, "New product", 22, "#fff") + T(300, 45, "Enhancement", 20, "#fff")
    for i, (y, col, t) in enumerate([(70, C[4], "Outer loops: improve the product"), (160, C[1], "Middle loops: build the product"), (250, C[0], "Inner loops: explore the idea")]):
        o += R(600, y-30, 380, 60, col) + T(790, y, t, 19, "#fff")
    o += E(790, 380, "🏁", 50) + T(790, 420, "Ends only at retirement", 20)
    return 490, o
def speed():
    o = ""
    for a1, a2, col in [(180, 240, C[2]), (240, 300, C[5]), (300, 360, C[6])]:
        p = lambda a, r: (500 + r*math.cos(math.radians(a)), 330 + r*math.sin(math.radians(a)))
        (x1, y1), (x2, y2), (x3, y3), (x4, y4) = p(a1, 280), p(a2, 280), p(a2, 170), p(a1, 170)
        o += f'<path d="M{x1:.0f},{y1:.0f} A280,280 0 0 1 {x2:.0f},{y2:.0f} L{x3:.0f},{y3:.0f} A170,170 0 0 0 {x4:.0f},{y4:.0f} Z" fill="{col}"/>'
    o += A(500, 330, 500, 120, INK, 10) + O(500, 330, 22, INK)
    o += T(150, 200, "🐢 Too slow: productivity falls", 19, C[2], True, 16) + T(500, 25, "⚖️ Balanced evolution", 22, C[5]) + T(860, 200, "🔥 Too fast: chaos", 19, C[6], True, 16)
    return 360, o
def components():
    o = R(290, 40, 420, 300, "#fff", 18, INK, 5) + T(500, 70, "Your application (architecture)", 21)
    slots = [(315, 100, "🔐", "Login"), (510, 100, "💳", "Payment"), (315, 220, "🗺️", "Maps"), (510, 220, "🔎", "Search")]
    for i, (x, y, ic, t) in enumerate(slots):
        o += R(x, y, 175, 100, C[i]) + E(x+88, y+46, ic, 34) + T(x+88, y+78, t, 19, "#fff") + O(x+88, y, 12, C[i])
    o += E(110, 180, "📦", 90) + T(110, 235, "Ready-made", 20) + T(110, 262, "COTS components", 18) + A(180, 160, 280, 160, INK)
    o += E(890, 180, "✅", 80) + T(890, 235, "Less time", 20) + T(890, 262, "Less cost", 20) + A(720, 160, 820, 160, INK)
    return 355, o
def aspects():
    o = ""
    for i, t in enumerate(["Login", "Fees", "Library", "Reports"]):
        x = 220 + i*190
        o += R(x, 30, 150, 300, "#e5e9f5", 12, "#7b849c", 2) + T(x+75, 62, t, 22)
    for y, col, t in [(110, C[6], "🔒 Security"), (190, C[4], "📝 Logging"), (265, C[1], "🛡️ Fault tolerance")]:
        o += R(30, y, 940, 52, col, 26) + T(130, y+26, t, 19, "#fff")
    o += T(500, 365, "Modules go down · crosscutting concerns (aspects) cut across all of them", 20, "#5b6478")
    return 385, o
def uppillars():
    o = R(60, 20, 880, 80, INK) + T(500, 60, "UNIFIED PROCESS (uses UML)", 26, "#fff")
    for i, (ic, t, s) in enumerate([("🧑‍💻", "Use-case driven", "the user's view"), ("🏛️", "Architecture-centric", "a strong structure"), ("🔁", "Iterative and incremental", "release by release")]):
        o += tile(80 + i*290, 115, 260, 190, C[i], ic, t, s, 20)
    o += R(60, 320, 880, 40, "#5b6478", 8)
    return 370, o
def agility():
    o = f'<circle cx="500" cy="230" r="165" fill="none" stroke="#c5ccde" stroke-width="16"/>'
    for i, (ic, t) in enumerate([("🔄", "Change arrives"), ("⚡", "Respond quickly"), ("📦", "Deliver working software"), ("🗣️", "Customer feedback")]):
        a = -math.pi/2 + i*math.pi/2
        x, y = 500 + 245*math.cos(a), 230 + 165*math.sin(a)
        o += tile(x-130, y-55, 260, 110, C[i], ic, t, "", 19)
    o += E(500, 225, "🤸", 80) + T(500, 280, "Agility", 28)
    return 455, o
def principles():
    groups = [("🤝 Customer and delivery", ["1 Early delivery", "2 Welcome change", "3 Deliver often", "7 Working software"]),
              ("👥 People", ["4 Work together daily", "5 Motivated people", "6 Face to face", "11 Self-organizing"]),
              ("🛠 Engineering and pace", ["8 Sustainable pace", "9 Good design", "10 Simplicity"]),
              ("🔁 Improvement", ["12 Reflect and adjust"])]
    o = ""
    for i, (g, items) in enumerate(groups):
        x = 10 + i*248
        o += R(x, 10, 232, 70, C[i]) + T(x+116, 45, g, 18, "#fff", True, 20)
        for k, t in enumerate(items):
            y = 94 + k*62
            o += R(x, y, 232, 52, "#fff", 26, C[i], 3) + T(x+116, y+26, t, 17)
    return 345, o
def xppair():
    o = E(170, 150, "🧑‍💻", 110) + E(330, 150, "🧐", 100) + E(250, 240, "🖥️", 90) + T(170, 285, "Driver: writes code", 19, C[0]) + T(360, 315, "Partner: reviews it", 19, C[3])
    for i, (ic, t) in enumerate([("🧪", "Write unit test"), ("⌨️", "Write code"), ("♻️", "Refactor"), ("🔗", "Integrate and test")]):
        y = 15 + i*84
        o += R(600, y, 330, 62, C[i]) + E(645, y+43, ic, 30) + T(800, y+31, t, 20, "#fff")
        if i < 3:
            o += A(765, y+63, 765, y+84, INK, 4)
    return 355, o
def standup():
    o = ""
    for i, (ic, q) in enumerate([("✅", "What did you do?"), ("🚧", "Any obstacles?"), ("🎯", "What next?")]):
        x = 190 + i*310
        o += R(x-135, 20, 270, 80, C[i], 20) + f'<polygon points="{x-18},98 {x+18},98 {x},128" fill="{C[i]}"/>' + T(x, 60, f"{ic} {q}", 19, "#fff")
        o += E(x, 220, "🧍", 90)
    o += R(60, 240, 880, 44, INK, 22) + T(500, 262, "⏱ 15 minutes, every day, led by the Scrum master", 20, "#fff")
    return 295, o
def lean():
    wastes = ["Half-done work", "Extra features", "Relearning", "Handoffs", "Delays", "Task switching", "Defects"]
    o = f'<path d="M370,150 L630,150 L600,390 L400,390 Z" fill="#5b6478"/>' + R(350, 128, 300, 26, INK, 8) + E(500, 300, "🗑️", 100)
    pos = [(150, 50), (500, 40), (850, 50), (140, 180), (860, 180), (160, 310), (840, 310)]
    for i, ((x, y), t) in enumerate(zip(pos, wastes)):
        o += A(x + (115 if x < 500 else -115 if x > 500 else 0), y + (20 if x != 500 else 32), 500 + (-90 if x < 500 else 90 if x > 500 else 0), 128, C[i], 3)
        o += R(x-115, y-28, 230, 56, C[i], 28) + T(x, y, t, 19, "#fff")
    return 400, o
def pareto():
    o = T(40, 55, "Time", 22, INK, True, 99, "start") + R(180, 30, 150, 50, C[0], 8) + R(330, 30, 600, 50, "#dfe3ef", 8) + T(255, 55, "20%", 22, "#fff")
    o += T(40, 145, "Features", 22, INK, True, 99, "start") + R(180, 120, 600, 50, C[5], 8) + R(780, 120, 150, 50, "#dfe3ef", 8) + T(480, 145, "80% of the application", 22, "#fff")
    o += T(560, 215, "DSDM: deliver the useful 80% first, finish the rest later", 21, "#5b6478")
    return 240, o
def travellight():
    o = E(190, 180, "🧳", 130) + T(190, 235, "Heavy models", 21, C[6]) + T(190, 264, "slow the team", 17, "#5b6478", False)
    o += A(330, 140, 640, 140, INK, 8) + T(485, 105, "Travel light", 26)
    o += E(800, 180, "🎒", 110) + T(800, 235, "Only useful models", 21, C[5]) + T(800, 264, "“just barely good”", 17, "#5b6478", False)
    return 285, o
def cleanvs():
    o = T(500, 22, "Usual way: put errors in, remove them later", 21, C[6])
    for i, t in enumerate(["Analyze", "Design", "Code", "Test", "Debug"]):
        x = 20 + i*196
        o += R(x, 45, 170, 62, C[6], 10) + T(x+85, 76, t, 20, "#fff") + ("" if i == 4 else A(x+171, 76, x+196, 76))
    o += T(500, 160, "Cleanroom: keep errors out", 21, C[5])
    for i, t in enumerate(["Specify (boxes)", "Design", "Verify correctness", "Use testing", "Certify"]):
        x = 20 + i*196
        o += R(x, 185, 170, 70, C[5], 10) + T(x+85, 220, t, 19, "#fff", True, 15) + ("" if i == 4 else A(x+171, 220, x+196, 220))
    return 265, o
def boxes():
    o = ""
    for i, (title, sub) in enumerate([("Black box", "only input and output"), ("State box", "adds stored data"), ("Clear box", "shows the steps")]):
        x = 60 + i*320
        o += R(x+30, 50, 200, 160, INK if i == 0 else "#aab3cd" if i == 1 else "#fff", 12, INK, 5)
        o += A(x-20, 130, x+28, 130, C[0]) + A(x+232, 130, x+282, 130, C[5]) + T(x+130, 25, title, 23) + T(x+130, 245, sub, 19, "#5b6478")
    o += T(190, 130, "?", 70, "#fff") + E(510, 148, "🗄️", 56)
    for k, t in enumerate(["check PIN", "check balance", "give cash"]):
        o += R(755, 68 + k*46, 150, 34, C[k], 8) + T(830, 85 + k*46, t, 17, "#fff")
    return 265, o

# card title -> (drawing, remove the text diagram it replaces)
ART = {
 "What is software?": (software, "flow"), "What is software engineering?": (engineering, None), "Why do we need software engineering?": (why, None),
 "The five generic framework activities": (framework, "flow"), "Umbrella activities": (umbrella, None), "Identifying a task set": (taskset, None),
 "Process patterns": (pattern, None), "The essence of practice": (practice, "flow"), "Hooker's seven general principles": (hooker, None),
 "How a project starts: SafeHome": (safehome, None), "Software myths: management": (teamlines, None), "Software myths: customer": (costchange, None),
 "Software myths: practitioner": (iceberg, None), "The waterfall model (classic life cycle)": (waterfall, "flow v"), "Waterfall: when it fails": (latefail, None),
 "Prototyping: benefits and dangers": (balance, None), "Spiral: across the whole life of software": (spiralrings, "flow"),
 "A word of caution on evolutionary models": (speed, None), "Component-based development": (components, None),
 "Formal methods and aspect-oriented development": (aspects, None), "The Unified Process (UP)": (uppillars, None), "What is agility?": (agility, None),
 "The 12 agility principles": (principles, None), "XP design, coding and testing": (xppair, None), "Scrum patterns": (standup, None),
 "Lean Software Development": (lean, None), "Dynamic Systems Development Method (DSDM)": (pareto, None), "Agile Modeling (AM)": (travellight, None),
 "The cleanroom strategy": (cleanvs, "flow"), "Box structure specification": (boxes, None),
}

def figure(fn):
    h, body = fn()
    return f'<div class="art"><svg viewBox="0 0 {W} {h}" role="img">{body}</svg><span>Illustration drawn for this course (not a textbook figure)</span></div>'

P = "src/d1.html"
s = open(P, encoding="utf-8").read()
s = re.sub(r'\n?<div class="art">.*?</span></div>', "", s, flags=re.S)  # safe to run again
done = set()
def add(m):
    head, title, inner = m.group(1), m.group(2), m.group(3)
    if title not in ART:
        return m.group(0)
    fn, drop = ART[title]
    done.add(title)
    if drop:
        inner = re.sub(r'\n?<ul class="' + drop + r'">.*?</ul>', "", inner, count=1, flags=re.S)
    d = re.match(r'\s*<div class="def">.*?</div>', inner, re.S)   # keep the definition above the picture
    k = d.end() if d else 0
    return head + inner[:k] + "\n" + figure(fn) + inner[k:] + "</slide>"
s = re.sub(r'(<slide t="([^"]*)">)(.*?)</slide>', add, s, flags=re.S)
open(P, "w", encoding="utf-8").write(s)
print("pictures added:", len(done), "| not matched:", sorted(set(ART) - done))
