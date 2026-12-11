# Exam material for Module 1 in the college pattern: 20-mark questions = 2 x 10 or 4 x 5.
import re, html

ns = {}
exec(open("defs1.py", encoding="utf-8").read().split("bad = [")[0], ns)
DEF = {t: v for rows in ns["D"].values() for t, v in rows}
def d(k):
    q = DEF[k]
    return "“" + ("…" if q[0].islower() else "") + html.escape(q, quote=False) + f'” <small class="pg">Textbook p. {ns["page_of"](q)}</small>'
def img(n, cap):
    return f'<p class="draw">✏️ Draw: {cap} (Figure {n})</p><img class="ansfig" src="img/fig{n.replace(".", "_")}.png" alt="{cap}">'
def ul(*x): return "<ul>" + "".join(f"<li>{i}</li>" for i in x) + "</ul>"

TEN, FIVE = {}, {}

TEN["A"] = ("Explain the software process framework with its framework activities, umbrella activities and process flows.",
 f"<p><b>Definition.</b> A software process is {d('Software process')}</p>"
 + img("3.1", "the software process framework")
 + "<p><b>Hierarchy.</b> Each framework activity contains software engineering actions; each action has a task set of work tasks, work products, quality assurance points and milestones.</p>"
 "<p><b>Five framework activities</b></p>" + ul("<b>Communication:</b> collaborate with stakeholders, understand objectives and gather requirements.", "<b>Planning:</b> create the project plan: tasks, risks, resources, work products, schedule.", "<b>Modeling:</b> create models to understand requirements and the design.", "<b>Construction:</b> code generation and testing.", "<b>Deployment:</b> deliver the software or increment and obtain feedback.")
 + "<p><b>Umbrella activities</b> (applied throughout):</p>" + ul("Software project tracking and control", "Risk management", "Software quality assurance", "Technical reviews", "Measurement", "Software configuration management", "Reusability management", "Work product preparation and production")
 + img("3.2", "the four process flows")
 + ul("<b>Linear:</b> activities in sequence.", "<b>Iterative:</b> one or more activities repeated before proceeding.", "<b>Evolutionary:</b> activities executed in circles, each giving a more complete version.", "<b>Parallel:</b> activities executed alongside one another.")
 + "<p><b>Conclusion.</b> The framework is common to all projects, but the process must be adapted to the problem, project, team and organisational culture.</p>")

TEN["B"] = ("Explain software myths (management, customer and practitioner) with realities.",
 f"<p><b>Definition.</b> Software development myths are {d('Software myths')}. They look reasonable, often contain some truth and are repeated by experienced people.</p>"
 "<table><tr><th>Myth</th><th>Reality</th></tr>"
 "<tr><th colspan=2>Management myths</th></tr>"
 "<tr><td>A book of standards gives people everything they need.</td><td>It may not be used, known, current, complete or adaptable.</td></tr>"
 "<tr><td>If behind schedule, add more programmers.</td><td>Adding people to a late project makes it later (Brooks), because they must be trained.</td></tr>"
 "<tr><td>If we outsource, we can relax.</td><td>An organisation that cannot manage projects internally will struggle with outsourcing.</td></tr>"
 "<tr><th colspan=2>Customer myths</th></tr>"
 "<tr><td>A general statement of objectives is enough to start.</td><td>Ambiguity is a recipe for disaster; continuous communication is needed.</td></tr>"
 "<tr><td>Changes are easy because software is flexible.</td><td>The cost of change grows rapidly the later it is requested.</td></tr>"
 "<tr><th colspan=2>Practitioner myths</th></tr>"
 "<tr><td>Once the program works, our job is done.</td><td>60 to 80 percent of effort is spent after first delivery.</td></tr>"
 "<tr><td>Quality cannot be assessed until the program runs.</td><td>Technical reviews can be applied from the beginning.</td></tr>"
 "<tr><td>The only deliverable is the working program.</td><td>Models, documents and plans are also needed.</td></tr>"
 "<tr><td>Software engineering creates documents and slows us down.</td><td>It creates quality, which reduces rework and speeds delivery.</td></tr></table>"
 "<p><b>Conclusion.</b> Recognising the realities is the first step towards practical solutions.</p>")

TEN["C"] = ("Explain the waterfall model, the V-model and the incremental model with diagrams.",
 f"<p><b>Waterfall.</b> {d('Waterfall model')}</p>" + img("4.1", "the waterfall model")
 + "<p><b>Use:</b> when requirements are well understood and stable. <b>Problems:</b></p>" + ul("Real projects rarely follow the sequential flow.", "Customers find it hard to state all requirements explicitly.", "A working version is available only late.", "Blocking states: members wait for others.")
 + f"<p><b>V-model.</b> {d('V-model')}</p>" + img("4.2", "the V-model")
 + "<p>Requirements ↔ acceptance testing; architectural design ↔ system testing; component design ↔ integration testing; code ↔ unit testing.</p>"
 + f"<p><b>Incremental.</b> {d('Incremental model')}</p>" + img("4.3", "the incremental model")
 + "<p>Linear sequences are staggered over calendar time. The first increment is the core product; customer feedback plans the next. <b>Example:</b> a word processor delivering editing first, then spelling check, then advanced layout. <b>Use:</b> when early delivery is needed.</p>")

TEN["D"] = ("Explain the evolutionary process models: prototyping and spiral, with their merits and demerits.",
 f"<p>{d('Evolutionary models')}</p>"
 f"<p><b>Prototyping.</b> {d('Prototyping')}</p>" + img("4.4", "the prototyping paradigm")
 + "<p>Steps: communication → quick plan → quick design → construction of prototype → deployment and feedback → repeat.</p>"
 + ul("<b>Merits:</b> users get a feel for the system; developers build something immediately.", "<b>Demerits:</b> stakeholders think the prototype is the product; hasty implementation choices remain in the system.")
 + f"<p><b>Spiral (Boehm).</b> {d('Spiral model')}</p>" + img("4.5", "the spiral model")
 + "<p>Work moves clockwise from the centre. Risk is considered in each revolution and anchor point milestones are noted. Early circuits give a specification or prototype; later circuits give fuller versions. It can apply for the whole life of the software.</p>"
 + ul("<b>Merits:</b> realistic for large systems; risks are reduced before they become problems.", "<b>Demerits:</b> hard to convince customers it is controllable; needs risk-assessment expertise."))

TEN["E"] = ("Explain the Unified Process and its phases.",
 f"<p>The Unified Process, by Jacobson, Booch and Rumbaugh, is a {d('Unified Process')} process. It uses UML and recognises the importance of use cases and software architecture.</p>"
 + img("4.7", "the phases of the Unified Process")
 + ul("<b>Inception:</b> communication and planning; preliminary use cases, rough architecture, resources, risks, schedule.", "<b>Elaboration:</b> use cases refined; architecture expanded into use case, analysis, design, implementation and deployment models; sometimes an executable architectural baseline; plan reviewed.", "<b>Construction:</b> components developed or acquired so each use case works; unit, integration and acceptance tests.", "<b>Transition:</b> beta testing by users, feedback on defects and changes, user manuals and installation guides.", "<b>Production:</b> use is monitored, the environment supported, defects and change requests evaluated.")
 + "<p><b>Note.</b> The phases do not occur strictly in sequence but with staggered concurrency. A workflow identifies the tasks and work products of an action, and is adapted to each project.</p>")

TEN["F"] = ("What is agility? Explain Extreme Programming with a neat diagram.",
 f"<p><b>Agility.</b> {d('Agile team')} Agility encourages easy communication, rapid delivery of working software, customer participation and flexible planning. An agile process reduces the cost of change through incremental delivery, continuous unit testing and pair programming.</p>"
 f"<p><b>Extreme Programming</b> {d('Extreme Programming')}</p>" + img("5.2", "the XP process")
 + ul("<b>Planning:</b> customer writes user stories and assigns value; team assigns cost in weeks; stories over three weeks are split; project velocity guides later releases.", "<b>Design:</b> keep it simple; CRC cards; spike solutions for difficult problems; refactoring.", "<b>Coding:</b> unit tests before code; pair programming; continuous integration.", "<b>Testing:</b> automated unit tests run repeatedly; acceptance tests specified by the customer from user stories.")
 + f"<p><b>Refactoring.</b> {d('Refactoring')}</p><p><b>Industrial XP</b> adds readiness assessment, project community, project chartering, test-driven management, retrospectives and continuous learning.</p>")

TEN["G"] = ("Explain Scrum, DSDM, Agile Modeling and Agile Unified Process.",
 f"<p><b>Scrum</b> is {d('Scrum')}</p>" + img("5.3", "the Scrum process flow")
 + ul("<b>Backlog:</b> prioritized features; items can be added any time.", "<b>Sprint:</b> time-boxed work, typically 30 days; no changes inside it.", "<b>Scrum meeting:</b> 15 minutes daily: what was done, obstacles, next plan.", "<b>Demo:</b> increment shown to the customer.")
 + f"<p><b>DSDM</b> {d('DSDM')} Cycle: feasibility study, business study, functional model iteration, design and build iteration, implementation. It follows the 80 percent rule.</p>"
 f"<p><b>Agile Modeling.</b> {d('Agile Modeling')} Principles: model with a purpose, use multiple models, travel light, content over representation, know your models and tools, adapt locally.</p>"
 "<p><b>Agile Unified Process:</b> serial in the large, iterative in the small. Phases: inception, elaboration, construction, transition. Each iteration has modeling, implementation, testing, deployment, configuration and project management, and environment management.</p>")

FIVE["a"] = ("Define software engineering and explain its layers.",
 f"<p>{d('Software engineering')}</p>" + img("2.1", "software engineering layers")
 + ul("<b>Quality focus:</b> the bedrock; organisational commitment to quality.", "<b>Process:</b> the foundation; framework for timely delivery and management control.", "<b>Methods:</b> technical how-to: analysis, design, construction, testing, support.", "<b>Tools:</b> automated or semi-automated support; integrated tools form CASE."))
FIVE["b"] = ("“Software does not wear out, but it deteriorates.” Explain with failure curves.",
 f"<p>{d('Software')}</p>" + img("1.1", "failure curve for hardware") + "<p>Hardware: high early failures (infant mortality) from design or manufacturing defects, a steady low rate, then wear out from dust, vibration, abuse and temperature. This is the bathtub curve.</p>"
 + img("1.2", "failure curves for software") + "<p>Software has no environmental wear. Ideally the curve flattens. In reality every change may introduce errors, causing spikes; the minimum failure rate slowly rises: the software deteriorates due to change. There are no software spare parts.</p>")
FIVE["c"] = ("Explain the essence of software engineering practice and Hooker’s principles.",
 "<p><b>Polya’s steps:</b> (1) understand the problem, (2) plan a solution, (3) carry out the plan, (4) examine the result.</p><p><b>Hooker’s seven principles:</b></p>"
 "<ol><li>The reason it all exists: provide value to users</li><li>Keep it simple (KISS)</li><li>Maintain the vision</li><li>What you produce, others will consume</li><li>Be open to the future</li><li>Plan ahead for reuse</li><li>Think!</li></ol>")
FIVE["d"] = ("What is a process pattern? Describe its template and types.",
 f"<p>{d('Process pattern')}</p><p><b>Template:</b> pattern name, forces, type, initial context, problem, solution, resulting context, related patterns, known uses and examples.</p>"
 + ul("<b>Stage pattern:</b> problem related to a framework activity, e.g. EstablishingCommunication.", "<b>Task pattern:</b> problem related to an action or work task, e.g. RequirementsGathering.", "<b>Phase pattern:</b> sequence of framework activities, e.g. SpiralModel or Prototyping."))
FIVE["e"] = ("Explain the concurrent process model.",
 f"<p>{d('Concurrent model')}</p>" + img("4.6", "one element of the concurrent model")
 + "<p>All activities exist at the same time but in different states (inactive, under development, awaiting changes, under review, under revision, baselined, done). Events trigger transitions. Example: an inconsistency found during design moves requirements analysis from done to awaiting changes. It gives an accurate picture of the project’s current state.</p>")
FIVE["f"] = ("Explain the specialized process models.",
 f"<p><b>Component-based development:</b> {d('COTS components')} Steps: research components, consider integration, design architecture, integrate, test. Benefit: reuse, shorter time, lower cost.</p>"
 f"<p><b>Formal methods:</b> {d('Formal methods model')} Removes ambiguity and inconsistency, but is costly, needs training and is hard to explain to customers.</p>"
 "<p><b>Aspect-oriented development:</b> handles crosscutting concerns such as security and fault tolerance as separate aspects.</p>")
FIVE["g"] = ("State the agility principles and explain the cost of change.",
 img("5.1", "change cost against time") + "<p>In conventional processes cost rises steeply with time; a well designed agile process flattens the curve.</p>"
 "<p><b>Principles (any eight):</b> satisfy the customer by early delivery; welcome change; deliver frequently; business people and developers work together daily; motivated individuals; face-to-face conversation; working software measures progress; sustainable pace; technical excellence; simplicity; self-organizing teams; regular reflection.</p>")
FIVE["h"] = ("Explain the cleanroom strategy.",
 f"<p>{d('Cleanroom software engineering')}</p>" + img("28.1", "the cleanroom process model")
 + "<p>Increments pass through requirements gathering, box structure specification, formal design, correctness verification, code generation and inspection, statistical use testing and certification; test planning runs in parallel. Boxes: black (behaviour), state (data and operations), clear (procedure).</p>")
FIVE["i"] = ("Write a short note on Lean Software Development.",
 "<p><i>Not covered by the 8th edition; supplementary.</i> Lean delivers value by removing waste.</p>"
 + ul("Eliminate waste", "Build quality in", "Create knowledge", "Defer commitment", "Deliver fast", "Respect people", "Optimize the whole")
 + "<p>Seven wastes: partially done work, extra features, relearning, handoffs, delays, task switching, defects.</p>")

TWENTY = {
 "X": ("Explain the prescriptive process models with neat diagrams.", TEN["C"][1] + TEN["D"][1] + "<p><b>Concurrent model.</b></p>" + FIVE["e"][1]),
 "Y": ("What is agility? Explain the agile process models.", TEN["F"][1] + TEN["G"][1]),
}

def answers(bank, marks):
    return "".join(f'<details><summary>{k}. {q} <span class="mk">{marks} marks</span></summary>{a}</details>' for k, (q, a) in bank.items())

def slide(title, body, say):
    return f'<slide t="{title}">\n{body}\n<say>{say}</say>\n</slide>\n'

PAPERS = [("Q1", "10 + 10", ["A", "B"]), ("Q2", "10 + 10", ["C", "D"]), ("Q3", "10 + 10", ["F", "E"]), ("Q4", "5 + 5 + 5 + 5", ["a", "b", "d", "e"]),
          ("Q5", "10 + 5 + 5", ["G", "f", "h"]), ("Q6", "5 + 5 + 5 + 5", ["c", "g", "h", "i"])]
def text(k): return (TEN if k in TEN else FIVE)[k][0]
def mark(k): return 10 if k in TEN else 5

cards = slide("Exam pattern: how to score 20 marks",
 '<table><tr><th>Question type</th><th>Write about</th><th>A good answer has</th></tr>'
 '<tr><td>20 marks</td><td>5 to 6 pages</td><td>Introduction, every sub-topic under its own heading with its diagram, comparison, conclusion</td></tr>'
 '<tr><td>10 marks</td><td>2 to 3 pages</td><td>Definition, neat diagram, 6 to 10 explained points, example or merits and demerits, conclusion</td></tr>'
 '<tr><td>5 marks</td><td>About 1 page</td><td>Definition, small diagram or table, 4 to 6 points</td></tr></table>'
 '<div class="cards c4"><div><b>One 20</b>One broad topic. Use headings.</div><div><b>10 + 10</b>Two big topics. Split time equally.</div><div><b>10 + 5 + 5</b>One big, two short.</div><div><b>5 + 5 + 5 + 5</b>Four short topics.</div></div>'
 '<p class="mut">Page lengths are a guide, not a university rule.</p>',
 "Tell students that the diagram is the fastest way to earn marks. Practise drawing the figures before the exam.")
cards += slide("Sample 20-mark questions",
 "<p><b>The paper has one 20-mark question from this module.</b> These are practice versions of it. The letters point to the model answers in the next three steps.</p>"
 + "".join(f'<table><tr><th colspan="3">Single question &nbsp;= 20 marks</th></tr><tr><td style="width:60px">{k}</td><td style="font-weight:400">{TWENTY[k][0]}</td><td style="width:70px">20</td></tr></table>' for k in TWENTY)
 + "".join(f'<table><tr><th colspan="3">{n} &nbsp;({p}) &nbsp;= 20 marks</th></tr>' + "".join(f'<tr><td style="width:60px">{k}</td><td style="font-weight:400">{text(k)}</td><td style="width:70px">{mark(k)}</td></tr>' for k in ks) + "</table>" for n, p, ks in PAPERS),
 "Give one question as a timed class test or as homework. These are practice questions, not predictions of the actual paper.")
cards += slide("20-mark model answers", "<p>Click a question to open the answer.</p>" + answers(TWENTY, 20),
 "A single 20-mark question covers a whole group of topics. Show students how headings and diagrams organise it.")
cards += slide("10-mark model answers", "<p>Click a question to open the answer.</p>" + answers(TEN, 10),
 "Open one answer on the screen and show how it follows the pattern: definition, diagram, points, conclusion.")
cards += slide("5-mark model answers", "<p>Click a question to open the answer.</p>" + answers(FIVE, 5),
 "Ask students to write one of these in ten minutes, then compare with the model answer.")

P = "src/d1.html"
s = open(P, encoding="utf-8").read()
old = ["Exam preparation: 2-mark questions", "Model answer: the software process framework", "Exam preparation: long questions",
       "Exam pattern: how to score 20 marks", "Sample 20-mark questions", "20-mark model answers", "10-mark model answers", "5-mark model answers"]
for t in old:
    s = re.sub(r'<slide t="' + re.escape(t) + r'">.*?</slide>\n', "", s, flags=re.S)
s = s.replace('<slide t="Module 1 summary">', cards + '<slide t="Module 1 summary">', 1)
s = s.replace("Learn the IEEE definition word for word. It is a favourite 2-mark question.",
              "Learn the IEEE definition word for word. Begin any answer on software engineering with it.")
s = s.replace("One comparison table like this earns marks quickly in \"explain agile process models\".",
              "A comparison table like this makes a good ending for a 10-mark answer on agile models.")
open(P, "w", encoding="utf-8").write(s)
print("10-mark:", len(TEN), "5-mark:", len(FIVE), "| '2-mark' left:", len(re.findall("2-mark", s)))
