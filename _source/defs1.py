# Module 1 definitions: verbatim textbook sentences, each verified against the PDF before use.
import re, html, pymupdf
b = pymupdf.open("../26338727.pdf")
def norm(t):
    t = t.replace("ﬁ", "fi").replace("ﬂ", "fl")
    return re.sub(r"[^a-z0-9]", "", t.lower())
def spans(i):
    return [x for bl in b[i].get_text("dict")["blocks"] if bl["type"] == 0 and bl["bbox"][1] > 45 for l in bl["lines"] for x in l["spans"]]
# without superscript footnote marks; BODY also leaves out margin notes and footnotes
PAGES = {i: norm("".join(x["text"] for x in spans(i) if x["size"] > 5.5)) for i in range(30, 660)}
BODY = {i: norm("".join(x["text"] for x in spans(i) if x["size"] >= 8.3 and x["font"].startswith("Impressum"))) for i in range(30, 660)}
def page_of(q):
    k = norm(q)
    for idx in (PAGES, BODY):
        for i, t in idx.items():
            if k in t: return i + 1 - 31
        for i in idx:                    # sentence running over a page break
            if i + 1 in idx and k in idx[i] + idx[i + 1]: return i + 1 - 31
    return None

D = {
1: [("Software", "Software is: (1) instructions (computer programs) that when executed provide desired features, function, and performance; (2) data structures that enable the programs to adequately manipulate information, and (3) descriptive information in both hard copy and virtual forms that describes the operation and use of the programs."),
    ("Software engineering", "The application of a systematic, disciplined, quantifiable approach to the development, operation, and maintenance of software; that is, the application of engineering to software."),
    ("Stakeholder", "A stakeholder is anyone who has a stake in the successful outcome of the project"),
    ("Process layer", "Process defines a framework that must be established for effective delivery of software engineering technology."),
    ("Methods", "Software engineering methods provide the technical how-to’s for building software."),
    ("Tools", "Software engineering tools provide automated or semi-automated support for the process and the methods.")],
2: [("Software process", "a framework for the activities, actions, and tasks that are required to build high-quality software."),
    ("Process", "A process is a collection of activities, actions, and tasks that are performed when some work product is to be created."),
    ("Activity", "An activity strives to achieve a broad objective (e.g., communication with stakeholders) and is applied regardless of the application domain, size of the project, complexity of the effort, or degree of rigor with which software engineering is to be applied."),
    ("Action", "An action (e.g., architectural design) encompasses a set of tasks that produce a major work product (e.g., an architectural model)."),
    ("Task", "A task focuses on a small, but well-defined objective (e.g., conducting a unit test) that produces a tangible outcome."),
    ("Task set", "A task set defines the actual work to be done to accomplish the objectives of a software engineering action."),
    ("Umbrella activities", "umbrella activities are applied throughout a software project and help a software team manage and control progress, quality, change, and risk."),
    ("Process pattern", "A process pattern describes a process-related problem that is encountered during software engineering work, identifies the environment in which the problem has been encountered, and suggests one or more proven solutions to the problem.")],
3: [("Software engineering (what it covers)", "Software engineering encompasses a process, a collection of methods (practice) and an array of tools that allow professionals to build high-quality computer software."),
    ("Principle", "an important underlying law or assumption required in a system of thought."),
    ("Software myths", "erroneous beliefs about software and the process that is used to build it")],
4: [("Prescriptive process model", "A prescriptive process model strives for structure and order in software development."),
    ("Waterfall model", "The waterfall model, sometimes called the classic life cycle, suggests a systematic, sequential approach to software development"),
    ("V-model", "The V-model provides a way of visualizing how verification and validation actions are applied to earlier engineering work."),
    ("Incremental model", "The incremental model delivers a series of releases, called increments, that provide progressively more functionality for the customer as each increment is delivered."),
    ("Core product", "When an incremental model is used, the first increment is often a core product.")],
5: [("Evolutionary models", "Evolutionary models are iterative. They are characterized in a manner that enables you to develop increasingly more complete versions of the software."),
    ("Prototyping", "the prototyping paradigm assists you and other stakeholders to better understand what is to be built when requirements are fuzzy."),
    ("Spiral model", "the spiral model is an evolutionary software process model that couples the iterative nature of prototyping with the controlled and systematic aspects of the waterfall model."),
    ("Anchor point milestones", "a combination of work products and conditions that are attained along the path of the spiral"),
    ("Concurrent model", "The concurrent development model, sometimes called concurrent engineering, allows a software team to represent iterative and concurrent elements of any of the process models described in this chapter."),
    ("State", "A state is some externally observable mode of behavior.")],
6: [("COTS components", "Commercial off-the-shelf (COTS) software components, developed by vendors who offer them as products, provide targeted functionality with well-defined interfaces that enable the component to be integrated into the software that is to be built."),
    ("Formal methods model", "The formal methods model encompasses a set of activities that leads to formal mathematical specification of computer software."),
    ("Aspects", "mechanisms beyond subroutines and inheritance for localizing the expression of a crosscutting concern"),
    ("Use case", "is a text narrative or template that describes a system function or feature from the user’s point of view."),
    ("UML", "a unified modeling language that contains a robust notation for the modeling and development of object-oriented systems."),
    ("Unified Process", "use case driven, architecture-centric, iterative and incremental")],
7: [("Agile team", "An agile team is a nimble team able to appropriately respond to changes."),
    ("Agile process", "an agile software process must adapt incrementally."),
    ("Extreme Programming", "encompasses a set of rules and practices that occur within the context of four framework activities: planning, design, coding, and testing."),
    ("User stories", "describe required output, features, and functionality for software to be built."),
    ("Refactoring", "Refactoring is the process of changing a software system in such a way that it does not alter the external behavior of the code yet improves the internal structure."),
    ("Pair programming", "XP recommends that two people work together at one computer workstation to create code for a story."),
    ("Project velocity", "project velocity is the number of customer stories implemented during the first release.")],
8: [("Scrum", "an agile software development method that was conceived by Jeff Sutherland and his development team in the early 1990s."),
    ("Backlog", "a prioritized list of project requirements or features that provide business value for the customer."),
    ("Sprints", "consist of work units that are required to achieve a requirement defined in the backlog that must be fit into a predefined time-box (typically 30 days)."),
    ("DSDM", "provides a framework for building and maintaining systems which meet tight time constraints through the use of incremental prototyping in a controlled project environment"),
    ("Agile Modeling", "Agile Modeling (AM) is a practice-based methodology for effective modeling and documentation of software-based systems."),
    ("Agile Unified Process", "The Agile Unified Process (AUP) adopts a “serial in the large” and “iterative in the small”")],
9: [("Cleanroom software engineering", "Cleanroom software engineering is an approach that emphasizes the need to build correctness into software as it is being developed."),
    ("Black box", "The black box specifies the behavior of a system or a part of a system."),
    ("State box", "The state box encapsulates state data and services (operations) in a manner that is analogous to objects."),
    ("Clear box", "The transition functions that are implied by the state box are defined in the clear box."),
    ("Statistical use testing", "execute a series of tests derived from a statistical sample"),
    ("Certification", "the increment is certified as ready for integration.")],
}

bad = [(n, t) for n, rows in D.items() for t, q in rows if page_of(q) is None]
if bad:
    print("NOT FOUND VERBATIM:", bad); raise SystemExit(1)

def cite(q): return f'<small class="pg">Textbook p. {page_of(q)}</small>'
def quoted(q): return "“" + ("…" if q[0].islower() else "") + html.escape(q, quote=False) + "”"

P = "src/d1.html"; s = open(P, encoding="utf-8").read()
n = 0
def table(m):
    global n; n += 1
    rows = "".join(f"<tr><td>{t}</td><td>{quoted(q)} {cite(q)}</td></tr>" for t, q in D[n])
    extra = ('<p class="mut">Lean software development is not defined in this textbook; see the card marked Supplementary.</p>' if n == 8 else "")
    return (m.group(1) + '<p class="mut">Exact words from the textbook (Pressman and Maxim, 8th edition).</p>'
            f'<table><tr><th style="width:24%">Term</th><th>Definition</th></tr>{rows}</table>{extra}\n<say>' )
s = re.sub(r'(<slide t="Key definitions of this class">\n).*?<say>', table, s, flags=re.S)

# the highlighted definition boxes on the topic cards must be textbook wording too
q = {t: v for rows in D.values() for t, v in rows}
def box(title, pairs):
    global s
    body = "<br>".join(f"<b>{label}:</b> {quoted(q[k])} {cite(q[k])}" for label, k in pairs)
    pat = r'(<slide t="' + re.escape(title) + r'">(?:(?!</slide>).)*?<div class="def">).*?(</div>)'
    s, c = re.subn(pat, lambda m: m.group(1) + body + m.group(2), s, count=1, flags=re.S)
    assert c == 1, title
box("What is software?", [("Textbook definition", "Software")])
box("What is software engineering?", [("IEEE definition, as given in the textbook", "Software engineering")])
box("What is the software process?", [("Software process", "Software process"), ("Process", "Process")])
box("Process patterns", [("Process pattern", "Process pattern")])
box("Prescriptive process models", [("Prescriptive process model", "Prescriptive process model")])
box("The Unified Process (UP)", [("Jacobson, Booch and Rumbaugh, quoted in the textbook", "Unified Process")])
box("What is agility?", [("Agility (Jacobson, quoted in the textbook)", "Agile team")])
box("The cleanroom strategy", [("Cleanroom", "Cleanroom software engineering")])
open(P, "w", encoding="utf-8").write(s)
print("verified", sum(map(len, D.values())), "definitions; tables written:", n)
