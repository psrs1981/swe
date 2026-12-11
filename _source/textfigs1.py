# Textbook figures replace my drawings wherever the book has a matching picture.
import re, sys
P = "src/d1.html"; s = open(P, encoding="utf-8").read()
orig = open(sys.argv[1] + "/src/d1.html", encoding="utf-8").read() + open("restructure1.py", encoding="utf-8").read()   # earlier versions

def card(text, title):
    return re.search(r'<slide t="' + re.escape(title) + r'">(.*?)</slide>', text, re.S)

def put(title, block, remove_art):
    global s
    m = card(s, title); inner = m.group(1)
    if remove_art:
        inner, n = re.subn(r'\n?<div class="art">.*?</span></div>', "", inner, flags=re.S)
    d = re.search(r'<div class="def">.*?</div>', inner, re.S)
    if d and not inner[:d.start()].strip():
        k = d.end()
    else:
        k = 0
    inner = inner[:k] + "\n" + block + inner[k:]
    s = s[:m.start(1)] + inner + s[m.end(1):]

# 1) restore the step diagrams that the drawings had replaced
for title, cls in [("What is software?", "flow"), ("The five generic framework activities", "flow"), ("The essence of practice", "flow"),
                   ("The waterfall model (classic life cycle)", "flow v"), ("Spiral: across the whole life of software", "flow"),
                   ("The cleanroom strategy", "flow")]:
    if title == "What is software?":   # this card was added by restructure1.py
        flow = re.search(r'<ul class="flow"><li>Programs<small>.*?</ul>', orig, re.S).group(0)
    else:
        flow = re.search(r'<ul class="' + cls + r'">.*?</ul>', card(orig, title).group(1), re.S).group(0)
    inner = card(s, title).group(1)
    if flow not in inner:
        art = re.search(r'<div class="art">.*?</span></div>', inner, re.S)
        k = art.end() if art else 0
        m = card(s, title)
        s = s[:m.start(1)] + inner[:k] + "\n" + flow + inner[k:] + s[m.end(1):]

# the waterfall picture in the book (Figure 4.1) is already the next step, so no drawing here
m = card(s, "The waterfall model (classic life cycle)")
s = s[:m.start(1)] + re.sub(r'\n?<div class="art">.*?</span></div>', "", m.group(1), flags=re.S) + s[m.end(1):]

# 2) textbook figures
put("What is software?",
    "{{fig:1.1|Failure curve for hardware|Hardware fails often at first (design or manufacturing defects), settles to a low rate, then <b>wears out</b> from dust, vibration, abuse and heat.}}\n"
    "{{fig:1.2|Failure curves for software|<b>Software does not wear out.</b> Ideally the curve stays low. In practice each <b>change</b> adds side effects (a spike), and the failure rate slowly rises: software <b>deteriorates</b> because of change.}}", True)
put("Umbrella activities",
    "{{fig:3.1|Umbrella activities in the process framework|Look at the box labelled <b>Umbrella activities</b>: it surrounds <b>all</b> the framework activities, so it applies from the first activity to the last.}}", True)
put("How a project starts: SafeHome",
    "{{fig:8.1|SafeHome control panel|This is the product the meeting leads to: the homeowner uses this panel to arm and disarm the security system.}}", True)
put("Software myths: customer",
    "{{fig:5.1|Change costs as a function of time in development|The later a change is asked for, the more it costs (black curve). This is why “change is easy” is a myth.}}", True)
put("Box structure specification",
    "{{fig:28.3|A black-box specification|A stimulus S goes in and a response R comes out; only the behaviour is shown.}}\n"
    "{{fig:28.4|A state-box specification|The black box g now works together with stored <b>state</b> T.}}\n"
    "{{fig:28.5|A clear-box specification|The inside is opened: the actual <b>procedure</b> that produces the response is shown.}}", True)
open(P, "w", encoding="utf-8").write(s)
print("textbook figures:", s.count("{{fig:"), "| drawings left:", s.count('class="art"'))
