# One-time: put definitions first in every class of Module 1.
import re
P="src/d1.html"; s=open(P,encoding="utf-8").read()
if "Key definitions of this class" in s: raise SystemExit("already done")

def slide(title, body, say):
    return f'<slide t="{title}">\n{body}\n<say>{say}</say>\n</slide>\n'

def defs(rows):
    body = "<table><tr><th style=\"width:27%\">Term</th><th>Definition</th></tr>" + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a,b in rows) + "</table>"
    return slide("Key definitions of this class", body, "Write these words on one side of the board before you start. Read each definition once; the following steps explain them with figures and examples.")

DEFS = {
1:[("Software","(1) Instructions (programs) that provide the desired features, function and performance when executed; (2) data structures that let the programs handle information; (3) descriptive information that explains the operation and use of the programs."),
   ("Software engineering","The application of a systematic, disciplined, quantifiable approach to the development, operation and maintenance of software (IEEE)."),
   ("Stakeholder","Anyone who has a stake in the successful outcome of the project: managers, end users, engineers, support people."),
   ("Software engineering layers","Quality focus, process, methods and tools, each resting on the one before it.")],
2:[("Software process","A framework for the activities, actions and tasks required to build high-quality software."),
   ("Activity","Work with a broad objective, for example communication."),("Action","A set of tasks that produces a major work product, for example architectural design."),
   ("Task","A small, well-defined piece of work with a tangible outcome, for example a unit test."),("Task set","The work tasks, work products, quality assurance points and milestones for an action."),
   ("Umbrella activity","An activity applied throughout the whole project, for example risk management."),("Process pattern","A description of a process problem, its context and a proven solution.")],
3:[("Software engineering practice","The concepts, principles, methods and tools that engineers use in their daily work."),
   ("Principle","An important underlying law or assumption required in a system of thought."),
   ("Software myth","An erroneous belief about software or the process used to build it.")],
4:[("Process model","A definition of the process elements and the order (flow) in which they are carried out."),
   ("Prescriptive process model","A model that prescribes activities, actions, tasks, work products and a workflow to bring order."),
   ("Waterfall model","A systematic, sequential approach from communication through deployment."),
   ("V-model","A variation of waterfall that links each development step to a level of testing."),
   ("Incremental model","Delivers the software as a series of releases, each adding functionality."),("Core product","The first increment, which meets the basic requirements.")],
5:[("Evolutionary model","An iterative model that produces a more complete version of the software with each cycle."),
   ("Prototype","A quickly built early version used to understand what is required."),
   ("Spiral model","A risk-driven evolutionary model that combines prototyping with the control of waterfall."),
   ("Anchor point milestone","The work products and conditions reached at points along the spiral."),
   ("Concurrent model","A model in which all activities exist at the same time, each in some state."),("State","An externally observable mode of behaviour.")],
6:[("Software component","A building block with a well-defined interface that can be integrated into a system."),
   ("COTS","Commercial off-the-shelf software components sold by vendors."),
   ("Formal methods","Mathematical notation used to specify, develop and verify software."),
   ("Aspect","A mechanism that keeps a crosscutting concern (such as security) in one place."),
   ("Use case","A description of a system function from the user's point of view."),("UML","Unified Modeling Language, the standard notation for object-oriented modeling."),
   ("Unified Process","A use-case driven, architecture-centric, iterative and incremental software process.")],
7:[("Agility","The ability to respond appropriately to change."),
   ("Agile process","An adaptable process that delivers software in short increments and adjusts using customer feedback."),
   ("Extreme Programming (XP)","An agile approach built on four activities: planning, design, coding and testing."),
   ("User story","A short description, written by the customer, of a required output or feature."),
   ("Refactoring","Improving the internal structure of code without changing its external behaviour."),
   ("Pair programming","Two people writing code together at one workstation."),("Project velocity","The number of customer stories implemented in a release.")],
8:[("Scrum","An agile method that organizes work into short time-boxes called sprints."),
   ("Backlog","A prioritized list of features that give business value to the customer."),("Sprint","A time-boxed unit of work, typically 30 days."),
   ("Lean software development","An approach that delivers value by removing waste."),
   ("DSDM","Dynamic Systems Development Method: incremental prototyping under tight time limits."),
   ("Agile Modeling","A lightweight, practice-based way to model and document software."),("Agile Unified Process","The Unified Process run as serial phases with short iterations inside each.")],
9:[("Cleanroom software engineering","An approach that builds correctness into software by verifying code increments before testing."),
   ("Black box","A specification of behaviour: which response each stimulus produces."),
   ("State box","A view that adds the stored data and operations."),("Clear box","The procedural design inside the box."),
   ("Statistical use testing","Testing with cases that follow how real users are expected to use the software."),
   ("Certification","Confirming that an increment is ready to be integrated.")],
}

s = s.replace('<slide t="Definition of software engineering">', '<slide t="What is software engineering?">')
s = s.replace('<slide t="What is a process?">', '<slide t="What is the software process?">')
s = s.replace('<div class="def">A <b>process</b> is a collection of <b>activities, actions and tasks</b> performed when some work product is to be created.</div>',
  '<div class="def">A <b>software process</b> is a <b>framework for the activities, actions and tasks</b> required to build high-quality software.<br>In general, a <b>process</b> is a collection of activities, actions and tasks performed when some work product is to be created.</div>')

what_sw = slide("What is software?", """<div class="def"><b>Software</b> is: (1) <b>instructions</b> (computer programs) that when executed provide desired features, function and performance; (2) <b>data structures</b> that enable the programs to manipulate information; and (3) <b>descriptive information</b>, in printed and virtual forms, that describes the operation and use of the programs.</div>
<ul class="flow"><li>Programs<small>the instructions that run</small></li><li>Data<small>what the programs work on</small></li><li>Documents<small>how to use and maintain it</small></li></ul>
<more><p>Students usually think software means only the code. Take a railway reservation system. The <b>programs</b> search trains and book seats. The <b>data</b> are trains, stations, seats and passengers. The <b>descriptive information</b> includes the user help, the design documents and the operating manual. Remove any one and the product is incomplete.</p>
<p>Software is a logical product, not a physical one. It is engineered rather than manufactured, and it does not wear out the way hardware does, although it does deteriorate as repeated changes introduce errors.</p></more>""",
 "Begin the course with this question. Let two or three students define software in their own words, then show the three parts.")

# order of class 1: what is software, what is software engineering, then why
why = re.search(r'<slide t="Why do we need software engineering\?">.*?</slide>\n', s, re.S).group(0)
what = re.search(r'<slide t="What is software engineering\?">.*?</slide>\n', s, re.S).group(0)
s = s.replace(why, "").replace(what, what_sw + what + why)

# definitions card at the start of every class
def put(m):
    return m.group(0) + defs(DEFS[int(m.group(1))])
s = re.sub(r'<session n="(\d)"[^>]*>\s*<say>.*?</say>\n', put, s, flags=re.S)
open(P,"w",encoding="utf-8").write(s)
print("definitions added:", s.count("Key definitions of this class"))
