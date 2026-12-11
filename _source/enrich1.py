# Adds a detailed explanation to every topic card of Module 1 (src/d1.html).
import re, os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src", "d1.html")
M = {}

M["Why do we need software engineering?"] = """
<p>Software has become deeply embedded in almost every part of life: banking, hospitals, transport, shopping, entertainment. Because so many people now care about what a program does, there are many voices asking for different features. A developer who starts coding after hearing only one of them will build the wrong thing. So the first duty is to <b>make a real effort to understand the problem</b>.</p>
<p>The needs of individuals, businesses and governments also grow more complex every year. Programs once written by one person are now built by large teams, and software that once ran on one predictable computer now sits inside phones, cars, medical devices and weapons. The parts of such a system interact in subtle ways, so <b>design</b> cannot be left to chance.</p>
<p>People depend on software for both big decisions and daily work, so a failure can cost anything from a few lost minutes to lives. Finally, a successful program gets more users and stays in use for years, and those users keep asking for adaptations and improvements. Software that cannot be changed easily soon becomes a burden.</p>
"""
M["What is software engineering?"] = """
<p>The definition has two halves. The first says what we <i>do</i>: we apply engineering to software across its whole life, not only while writing it. <b>Development</b> means creating it, <b>operation</b> means running it for real users, and <b>maintenance</b> means correcting, adapting and enhancing it afterwards. The second half says software engineering is also a <i>field of study</i>: we study which approaches work.</p>
<p>Think about the difference between a programmer who "just codes until it runs" and an engineer. The engineer agrees on requirements, designs before building, reviews the work, tests it and measures the result. That is what "systematic, disciplined and quantifiable" looks like in practice.</p>
<p>Pressman adds an important caution. Rigid rules that help one team may slow down another. A two-person team building a small website does not need the paperwork of an aircraft project. Good software engineering is disciplined <b>and</b> adaptable.</p>
"""
M["Software engineering is a layered technology"] = """
<p>The picture says that each layer rests on the one below it. Any engineering approach must rest on an organisation's <b>commitment to quality</b>. On that base sits the <b>process</b>, which holds the layers together and lets software be developed rationally and on time. The process decides where the <b>methods</b> are applied, and <b>tools</b> automate parts of the process and methods.</p>
<p><b>Example:</b> a team buys an excellent automated testing tool (top layer). If nobody has a method for designing test cases, the tool runs weak tests. If the process does not say when testing happens, it is skipped when deadlines come. If management does not care about quality, failed tests are ignored.</p>
"""
M["The four layers in detail"] = """
<p><b>Quality focus.</b> Philosophies such as Total Quality Management and Six Sigma create a culture of continuous process improvement, and that culture gradually produces better ways of doing software engineering.</p>
<p><b>Process.</b> It is the basis for managing software projects. It sets the context in which technical methods are applied, work products (models, documents, data, reports, forms) are produced, milestones are set, quality is ensured and change is managed.</p>
<p><b>Methods.</b> They give the technical how-to. They rest on basic principles for each area and include modelling and other descriptive techniques.</p>
<p><b>Tools.</b> When tools are integrated so that information created by one can be used by another (for example, a design tool that generates code skeletons used by the editor and the test tool), we have a computer-aided software engineering environment.</p>
"""
M["What is the software process?"] = """
<p>Read the three levels as "big, medium, small". An <b>activity</b> has a broad objective and is needed in every project, whatever its domain, size, complexity or rigour. An <b>action</b> is a group of tasks that together produce a major work product. A <b>task</b> has one small, clear objective and ends in something you can check.</p>
<p><b>Software example:</b> the activity <i>modeling</i> contains the action <i>architectural design</i>, which contains tasks such as "identify the main subsystems", "choose an architectural style" and "draw the component diagram". (The three task names are illustrative.)</p>
<p>A process also answers four questions, in the words of Jacobson, Booch and Rumbaugh: <b>who</b> is doing <b>what</b>, <b>when</b> and <b>how</b>, to reach a goal.</p>
"""
M["The five generic framework activities"] = """
<p><b>Communication:</b> before technical work begins, the team talks and collaborates with the customer and other stakeholders to understand their objectives and gather requirements that define features and functions.</p>
<p><b>Planning:</b> a software project is a complicated journey, and the project plan is its map. It describes the technical tasks, likely risks, resources needed, work products to be produced and the schedule.</p>
<p><b>Modeling:</b> like an architect or a bridge builder, the engineer sketches the thing to see the big picture, then refines the sketch to understand the problem and its solution better.</p>
<p><b>Construction:</b> what was designed is built. This combines code generation, manual or automated, with the testing needed to find errors in the code.</p>
<p><b>Deployment:</b> the whole software, or a partial increment, is delivered to the customer, who evaluates it and gives feedback.</p>
"""
M["Umbrella activities"] = """
<p>Framework activities move the product forward; umbrella activities <b>keep the project healthy while it moves</b>.</p>
<p><b>Example from a college ERP project (illustrative):</b> every Friday the manager checks that the fee module is on schedule (tracking and control); the team notes that a key developer may leave (risk management); the design of the attendance module is reviewed before coding (technical review); every change to the database is recorded and versioned (configuration management); defects found per module are counted (measurement); and the login component is written so the library system can use it too (reusability management).</p>
"""
M["The process framework"] = """
<p>The process framework is the foundation of a complete software process. It identifies a <b>small number of framework activities</b> that apply to all projects, plus umbrella activities that apply across the entire process. Each framework activity is filled with software engineering <b>actions</b>. Each action is defined by a <b>task set</b> that names the work to be done, what will be produced, where quality is checked and which milestones show progress.</p>
"""
M["Process flow"] = """
<p>Process flow describes how activities, actions and tasks are organised <b>in sequence and time</b>. The five activities stay the same; only their order changes. This is why different process models exist: waterfall is mainly linear, spiral is evolutionary, and the incremental model mixes linear and parallel flows.</p>
"""
M["Identifying a task set"] = """
<p>A <b>task set</b> defines the actual work needed to meet the goal of an action. Requirements gathering is an action inside the communication activity, and its goal is always the same: understand what the various stakeholders want. The team chooses a task set according to the problem, the project and the people. Both lists achieve the goal, but the second is much deeper and more formal. The aim is to meet the goal while keeping both quality and agility.</p>
"""
M["Process patterns"] = """
<p>Every team meets problems as it moves through the process, and many have been solved before. A pattern records such a solution in a fixed format so it can be found and reused. Patterns can describe a whole process model (such as prototyping), a framework activity (such as planning) or one action (such as project estimating).</p>
<p><b>Worked example, pattern "Planning" (a stage pattern).</b> <i>Initial context:</i> customers and engineers already communicate well; the communication tasks are complete; scope, basic business requirements and constraints are known. <i>Problem:</i> the team must decide what to do, when and with what. <i>Resulting context:</i> the team and project are in a new state with a usable plan.</p>
"""
M["The essence of practice"] = """
<p>Polya wrote about solving mathematical problems, yet his four steps describe software work exactly. The traps are well known. In step 1 we hear a problem for a few seconds and think "I understand". In step 2 we are impatient to code. In step 3 the design is a road map: there may be detours, even better routes, but without it we get lost. In step 4 we can never be sure the solution is perfect, only that enough tests were designed to uncover as many errors as possible.</p>
"""
M["Questions to ask at each step"] = """
<p><b>Worked example: a hostel room allotment system.</b></p>
<p><i>Understand:</i> stakeholders are students, the warden and the accounts office. Unknowns: how rooms are assigned, who can change them, what happens when fees are unpaid.</p>
<p><i>Plan:</i> a seat booking system is a similar problem, so its booking logic may be reused. Split into registration, allotment and fee check.</p>
<p><i>Carry out:</i> each module is coded to the design and reviewed by a classmate.</p>
<p><i>Examine:</i> test cases include two students choosing the last bed at the same time.</p>
"""
M["Hooker's seven general principles"] = """
<p>A principle is an important underlying law or assumption that shapes how we think. Examples of each in use:</p>
<ol><li>Before adding a fancy animation, ask: does it add real value?</li><li>Simple does not mean "quick and dirty". Simplifying often takes several rounds of thought.</li><li>One person with authority (an architect) should protect the overall design.</li><li>Choose clear names and write notes: whoever debugs your code is a user of your code.</li><li>Ask "what if there are ten times more users?"</li><li>Write the login component so another project can use it.</li><li>If you think and still get it wrong, you have gained experience; if you know you do not know, go and find out.</li></ol>
"""
M["How a project starts: SafeHome"] = """
<p>At the beginning, a business need is usually expressed informally, in a simple conversation. In the meeting, engineering has a wireless box about the size of a small matchbook that can connect sensors or a camera. Marketing sees a product line controlled from a PC, for example turning down the air conditioner while driving home. Engineering has done a technical feasibility study: manufacturing is cheap and most hardware is off the shelf.</p>
<p>The lesson for students: software is rarely requested as "software". It is requested as a business opportunity, and the engineering effort succeeds only if the software succeeds. SafeHome (a fictional company and product, CPI Corporation) returns in later chapters.</p>
"""
M["Software myths: management"] = """
<p>Managers are under pressure to hold budgets, keep schedules and improve quality. Like a drowning person grasping at a straw, they may believe a myth that seems to reduce the pressure. Myths are dangerous because they sound reasonable, often contain some truth and are repeated by experienced people.</p>
<p><b>Why adding people fails:</b> a 5-person team that gets 3 new members must spend time explaining the design, the code and the standards. During that time the experienced people produce less. People can be added, but only in a planned and coordinated way. (The team sizes are illustrative.)</p>
"""
M["Software myths: customer"] = """
<p>A customer may be a colleague at the next desk, another department or an outside company under contract. Customers believe myths because developers often do not correct them. The result is <b>false expectations</b> and then dissatisfaction.</p>
<p>A change asked for before design or code has started costs little. Once resources are committed and a design framework is established, the same change can cause upheaval and major redesign.</p>
"""
M["Software myths: practitioner"] = """
<p>These myths come from decades of treating programming as an art. A saying quoted in the book: <i>"the sooner you begin writing code, the longer it will take you to get done"</i>. A working program is only one part of a <b>software configuration</b>, which also includes models, documents, plans, data and tests. Without them, the next person cannot support the software.</p>
"""
M["Prescriptive process models"] = """
<p>All software can be developed with the five generic activities, but each model gives them different emphasis and orders them differently. A prescriptive model aims for <b>order and consistency</b>. The open question the book raises: are such models suitable for a world that thrives on change? They bring coordination, but they can resist change. Later sessions on agile development give the other side of the argument.</p>
"""
M["The waterfall model (classic life cycle)"] = """
<p>Work begins with the customer specifying requirements and progresses through planning, modeling, construction and deployment, ending with ongoing support of the completed software. The original model proposed by Winston Royce allowed feedback loops, but most organisations treat it as strictly linear.</p>
"""
M["Waterfall: the book's diagram"] = """
<p>The model suits two situations: well-defined adaptations or enhancements to an existing system, and a limited number of new developments where requirements are well defined and reasonably stable. <b>Examples:</b> adding a new tax rate to payroll software; converting a known manual form into a screen.</p>
"""
M["Waterfall: when it fails"] = """
<p><b>A story to tell:</b> a team spends two months on requirements and design for a canteen app, and four months coding. When the owner finally sees it, he says students pay by UPI, not cash. Because nothing working was shown earlier, the payment design must be redone at the most expensive moment. (Illustrative story.)</p>
<p>Studies of real projects found that blocking states are most common at the <b>start and end</b> of a linear process: testers wait for code, and coders wait for design.</p>
"""
M["The V-model"] = """
<p>On the way down, basic requirements are refined into more detailed and technical descriptions of the problem and its solution. After code is generated, the team climbs the right side, running tests that <b>validate each model</b> created on the way down. The practical advantage is that test planning can start early: when requirements are written, the acceptance tests for them can already be drafted.</p>
"""
M["Incremental process model"] = """
<p>Use it when initial requirements are reasonably well defined but the whole effort is too large for a purely linear process, or when users need some functionality quickly. After each increment is delivered, a plan is made for the next: how to modify the core product to suit the customer better and which features to add. This repeats until the product is complete. Any increment may use prototyping inside it.</p>
"""
M["Incremental example: a word processor"] = """
<p>Notice that increment 1 is already <b>usable</b>: you can open, edit and save a document. That is what separates an increment from an unfinished program. Benefits: early value to the user, early feedback, and a lower chance of total failure because something working exists. It also helps with staffing: a small team can build the core, and people can be added for later increments. (The staffing point is general project knowledge.)</p>
"""
M["Prototyping"] = """
<p>Prototyping helps when a customer states general objectives but no detailed requirements, or when the developer is unsure about an algorithm's efficiency, an operating system's adaptability or how people should interact with the machine. Although it can be a full process model, it is more often a <b>technique used inside other models</b>. Existing program fragments or tools are used to produce something quickly.</p>
"""
M["Prototyping: benefits and dangers"] = """
<p>The first system built is often barely usable: too slow, too big or awkward. Brooks therefore advised building one to throw away. In practice some prototypes are throwaways and others slowly evolve into the real system. The danger is the pressure from both sides: the customer wants to keep what he has seen, and management gives in. Quality and long-term maintainability then suffer.</p>
"""
M["The spiral model (Boehm)"] = """
<p>Boehm calls it a <b>risk-driven process model generator</b> with two distinguishing features: (1) a cyclic approach that gradually increases the system's definition and implementation while decreasing risk, and (2) <b>anchor point milestones</b> that ensure stakeholders stay committed to a feasible and satisfactory solution. After each loop the plan, cost, schedule and number of remaining iterations are adjusted from customer feedback.</p>
"""
M["Spiral: across the whole life of software"] = """
<p>Most models end when the software is delivered. The spiral can continue afterwards: whenever a change is requested, work re-enters the spiral at the appropriate point. It keeps the step-by-step discipline of the waterfall but places it in an iterative framework that reflects the real world. If management insists on a fixed budget, the spiral is awkward, because cost is revisited after every circuit.</p>
"""
M["Concurrent model"] = """
<p>In other models we picture activities as happening one after another. Here <b>every activity exists all the time</b>, in some state. A state is an externally observable mode of behaviour.</p>
<p><b>Example from the book:</b> during early design an inconsistency is found in the requirements model. This raises the event <i>analysis model correction</i>, which moves requirements analysis from <i>done</i> back to <i>awaiting changes</i>. The model therefore gives an accurate picture of the current state of a project: a network, not a chain.</p>
"""
M["A word of caution on evolutionary models"] = """
<p>Modern software faces continual change and tight deadlines, and sometimes time-to-market matters most: if the market window is missed, the project is pointless. Evolutionary models answer this need, but the team and managers must balance speed and flexibility against quality and, above all, <b>customer satisfaction</b>.</p>
"""
M["Component-based development"] = """
<p>Commercial off-the-shelf components are products sold by vendors. They offer specific functionality through well-defined interfaces, so they can be plugged into your system. Modeling and construction start by identifying <b>candidate components</b>, which may be conventional modules, object-oriented classes or packages of classes. The savings are largest when reuse becomes part of the organisation's culture.</p>
"""
M["Formal methods and aspect-oriented development"] = """
<p><b>Formal methods</b> replace informal review with mathematical analysis. For example, instead of writing "the alarm should sound soon", the specification states exactly the condition and time limit, and the design can be proved to satisfy it. A variation of this approach is cleanroom software engineering (session 9).</p>
<p><b>Aspects.</b> Normal modules group one feature each. But a concern such as security must appear in the login, payment, report and admin modules. If it is copied everywhere, one change means editing many places. AOSD describes the concern once, as an aspect. A mature aspect-oriented process does not yet exist; it would likely combine evolutionary and concurrent models.</p>
"""
M["The Unified Process (UP)"] = """
<p><b>Use-case driven:</b> work is organised around use cases, which describe functions from the user's point of view. <b>Architecture-centric:</b> an early, sound architecture guides everything and helps with understandability, future change and reuse. <b>Iterative and incremental:</b> the system grows release by release. In the early 1990s Rumbaugh, Booch and Jacobson combined the best features of their separate object-oriented methods; the result was UML.</p>
"""
M["Phases of the Unified Process"] = """
<p>The figure shows that UP is not a new set of activities. It is the generic process, grouped into phases that have their own names and goals. The loop returns because after one release the team starts on the next increment.</p>
"""
M["What happens in each phase"] = """
<p><b>Follow one feature, "online fee payment" (illustrative).</b> <i>Inception:</i> a short use case "student pays fee" and a rough idea that a payment gateway is needed. <i>Elaboration:</i> detailed use case with failure cases; the architecture is proved with a thin working path to the gateway. <i>Construction:</i> all screens and logic are coded and tested. <i>Transition:</i> a few students try it and report problems; a help page is written. <i>Production:</i> failed payments are monitored and fixed.</p>
<p>A <b>workflow</b> in UP is like a task set. Not every task in a workflow is done in every project; the team adapts it.</p>
"""
M["What is agility?"] = """
<p>Jacobson's view is that change is the heart of software work: changes in the software being built, in team members and in technology. Support for change should be built into everything. Agility also recognises that software is built by <b>individuals working in teams</b>, whose skills and ability to collaborate decide success. It can be applied to any process, provided tasks can be streamlined, planning is fluid, work products are kept lean and delivery is incremental.</p>
<p>The Agile Manifesto values: individuals and interactions over processes and tools; working software over comprehensive documentation; customer collaboration over contract negotiation; responding to change over following a plan.</p>
"""
M["Agility and the cost of change"] = """
<p>During requirements gathering a change may only mean editing a scenario or a list. Months later, during validation testing, a major functional change may require changing the architecture, building three new components, modifying five others and designing new tests. Agile practices keep each change inside a small increment with automated tests around it, so side effects are found quickly. How much the curve flattens is still debated, but there is evidence of a significant reduction.</p>
"""
M["What is an agile process?"] = """
<p>If requirements cannot be predicted, the process must be able to adapt. But adapting endlessly without progress achieves nothing, so adaptation happens <b>in increments</b>. To know how to adapt, the team needs feedback, and the best trigger for feedback is something that runs: a prototype or a working part of the system. So increments must be short enough to keep pace with change.</p>
"""
M["The 12 agility principles"] = """
<p>Group them to remember them. <b>Customer and delivery:</b> 1, 2, 3, 7. <b>People and communication:</b> 4, 5, 6, 11. <b>Good engineering and pace:</b> 8, 9, 10. <b>Improvement:</b> 12. Not every agile model gives all twelve equal weight. The book also notes a debate between "agilists" and traditionalists; the sensible position is that there is much to gain from both schools.</p>
"""
M["Extreme Programming (XP)"] = """
<p>XP groups its rules and practices into four framework activities. A good way to explain it is to follow one story around the loop: the customer writes it (planning), the pair sketches CRC cards (design), writes the unit test and then the code (coding), integrates and runs all tests (testing), and releases.</p>
"""
M["XP planning: user stories"] = """
<p>The planning activity, also called the <b>planning game</b>, begins with listening. Each story is written by the customer on an index card. The customer sets its value by business priority; the team sets its cost in development weeks. New stories can be written at any time, and the customer may change values, split or delete stories. The team then re-plans the remaining releases.</p>
"""
M["XP design, coding and testing"] = """
<p><b>Design</b> in XP happens both before and after coding starts, because refactoring continues as the system is built. CRC (class–responsibility–collaborator) cards are the only design work product.</p>
<p><b>Coding:</b> writing the unit test first makes the developer focus on exactly what must work, and the finished code gets immediate feedback. In a pair, one may think about coding details while the other checks standards and the test. Integrating daily avoids interface surprises at the end.</p>
<p><b>Testing:</b> "Fixing small problems every few hours takes less time than fixing huge problems just before the deadline."</p>
<p>A common criticism: XP gives little importance to analysis and design (the SafeHome manager Doug says exactly this).</p>
"""
M["Scrum"] = """
<p>Scrum was conceived by Jeff Sutherland and his team in the early 1990s, with later work by Schwaber and Beedle. Its framework activities are requirements, analysis, design, evolution and delivery. Within each, work happens in <b>sprints</b>, and the number of sprints depends on the size and complexity of the product. The team defines and often modifies the work as it goes.</p>
"""
M["Scrum patterns"] = """
<p>Freezing changes during a sprint gives the team a short but <b>stable</b> working period; new requests wait in the backlog. The daily meeting finds problems early, spreads knowledge across the team and encourages the team to organise itself. A demo may not include everything planned, only what could be finished inside the time-box. Scrum assumes from the start that uncertainty cannot be removed.</p>
"""
M["Lean Software Development"] = """
<p><b>Explaining the principles with examples.</b> <i>Eliminate waste:</i> do not write a 100-page document nobody reads. <i>Build quality in:</i> test while coding, not after. <i>Create knowledge:</i> try a small version and learn. <i>Defer commitment:</i> do not lock in a database before you know the data. <i>Deliver fast:</i> release one small feature this week. <i>Respect people:</i> let developers decide how to do the work. <i>Optimize the whole:</i> fast coding is useless if testing takes a month.</p>
"""
M["Dynamic Systems Development Method (DSDM)"] = """
<p>DSDM is an iterative process looked after by the DSDM Consortium, a group of member companies. Each iteration does only enough work to move on to the next increment; remaining detail is completed later when more is known. The <b>functional model iteration</b> builds prototypes to draw out requirements from users. The <b>design and build iteration</b> revisits them so they deliver real business value. The two may run concurrently. After implementation, work returns to the functional model iteration if the increment is incomplete or changes are requested.</p>
"""
M["Agile Modeling (AM)"] = """
<p>Large, business-critical systems must be modeled so that everyone understands what is to be done, the problem can be divided among people and quality can be assessed. But heavy notation and huge models are hard to maintain. AM is the answer: model, but lightly. Every model you keep must be updated when things change, and that work slows the team, so keep only what is worth it. The team needs courage to reject a design and refactor, and humility to listen to business experts.</p>
"""
M["Agile Unified Process (AUP)"] = """
<p>The four serial phases let everyone see where the project is. Inside a phase the team makes many short iterations and delivers meaningful increments as early as possible. A <b>persistent work product</b> (a model, document or test case that will be kept) is controlled by configuration management. UML modeling can also be used with any other agile model.</p>
"""
M["The cleanroom strategy"] = """
<p>The usual cycle is analyze, design, code, test and debug, which accepts that errors will be put in and removed later. Cleanroom tries not to put them in. Harlan Mills put it this way: the only way an error gets into a program is that its author puts it there. Teams therefore verify correctness of design and code <b>before</b> any execution, and testing is used mainly to certify reliability.</p>
"""
M["Cleanroom process model"] = """
<p><b>Increment planning</b> sets each increment's functions, size and schedule. <b>Box structure specification</b> describes the functions; <b>formal design</b> refines them. <b>Correctness verification</b> starts with a set of correctness questions and uses mathematical proof if those are not enough. Code is generated, inspected and verified. <b>Statistical use testing</b> samples how real users will use the system. A passing increment is <b>certified</b> and integrated.</p>
"""
M["Box structure specification"] = """
<p>A box encapsulates the system, or part of it, at some level of detail. The <b>black box</b> uses transition rules that map a stimulus (and its history) to a response. The <b>state box</b> keeps that history as state data. The <b>clear box</b> shows the procedure that changes state and produces the response. The analyst moves from the essential view at the top to implementation detail at the bottom.</p>
"""
M["Box structure refinement"] = """
<p>Because exhaustive testing is impossible, a finite number of tests must be chosen. If 80 percent of users only check their balance, the balance function receives most of the tests, so the failures users would actually meet are found first. (The 80 percent figure is illustrative.)</p>
"""

ANSWERS = """
<p>Click a question to read a full model answer.</p>
<details><summary>1. Compare the waterfall, incremental and spiral models.</summary>
<p><b>Waterfall.</b> A systematic, sequential approach: communication, planning, modeling, construction, deployment. Used when requirements are well understood and stable. Advantages: simple, clear stages, easy to manage. Disadvantages: real projects rarely follow a sequence; customers cannot state all requirements early; working software appears late; blocking states.</p>
<p><b>Incremental.</b> Linear sequences applied in a staggered fashion over calendar time. Each delivers an increment; the first is the core product and customer feedback shapes the next. Used when core requirements are clear and early delivery is needed. Advantages: early usable software, feedback, can meet tight dates with partial delivery. Disadvantage: needs planning so that later increments fit the earlier ones.</p>
<p><b>Spiral.</b> A risk-driven evolutionary model (Boehm) combining the iteration of prototyping with the control of waterfall. Each circuit passes through the activities, analyses risk and ends with anchor point milestones. Used for large, high-risk systems and can cover the whole life of the software. Advantages: risks handled at every level. Disadvantages: needs risk expertise; hard to convince contract customers.</p>
<p><b>Conclusion:</b> waterfall delivers once, incremental delivers in parts, spiral evolves while controlling risk.</p></details>
<details><summary>2. Explain the Unified Process.</summary>
<p>The Unified Process, by Jacobson, Booch and Rumbaugh, is a use-case driven, architecture-centric, iterative and incremental process that uses UML. It combines the best features of traditional models with many agile principles.</p>
<p><b>Inception:</b> communication and planning. Business requirements are identified as preliminary use cases, a rough architecture is proposed, and resources, risks and schedule are planned.</p>
<p><b>Elaboration:</b> use cases are refined and the architecture is expanded into five views (use case, analysis, design, implementation, deployment), sometimes as an executable architectural baseline. The plan is reviewed.</p>
<p><b>Construction:</b> components are developed or acquired so that each use case works. Unit, integration and acceptance tests are run.</p>
<p><b>Transition:</b> users beta test, report defects and changes; manuals and installation guides are prepared; the increment becomes a release.</p>
<p><b>Production:</b> use is monitored, the environment is supported, and defects and change requests are evaluated.</p>
<p>The phases overlap with staggered concurrency: work on the next increment may begin while the current one is in construction or transition.</p></details>
<details><summary>3. Explain Extreme Programming (XP).</summary>
<p>XP is the most widely used agile approach (Kent Beck). It has four activities.</p>
<p><b>Planning:</b> customers write user stories and give each a value; the team gives a cost in weeks, and stories longer than three weeks are split. Stories are grouped into releases. Project velocity, the number of stories completed in a release, is used to plan later releases.</p>
<p><b>Design:</b> follows keep-it-simple; uses CRC cards; builds spike solutions for hard problems; refactors continuously.</p>
<p><b>Coding:</b> unit tests are written first; pairs of programmers share one workstation; code is integrated continuously.</p>
<p><b>Testing:</b> unit tests are automated and rerun after every change; acceptance tests specified by the customer are derived from stories.</p>
<p><b>Industrial XP</b> adds readiness assessment, project community, project chartering, test-driven management, retrospectives and continuous learning. <b>Criticism:</b> little emphasis on analysis and design.</p></details>
<details><summary>4. Explain software myths.</summary>
<p>Software myths are false beliefs about software and the process used to build it. They are harmful because they look reasonable and are often repeated by experienced people.</p>
<p><b>Management:</b> (a) "our standards book is enough": it may be unused or outdated; (b) "adding programmers recovers a late schedule": it makes the project later; (c) "outsourcing means we can relax": poor internal management leads to struggle.</p>
<p><b>Customer:</b> (a) "a general statement of objectives is enough": ambiguity causes failure; (b) "changes are easy because software is flexible": late changes are costly.</p>
<p><b>Practitioner:</b> (a) "once it works we are done": 60–80% of effort comes after delivery; (b) "quality cannot be assessed until it runs": reviews can be applied from the start; (c) "the only deliverable is the program": models and documents are needed; (d) "software engineering slows us down": quality reduces rework and speeds delivery.</p></details>
<details><summary>5. Describe Scrum and compare it with XP.</summary>
<p>Scrum is an agile method that manages work in time-boxes called sprints (typically 30 days). A prioritized <b>product backlog</b> lists features; some move to the <b>sprint backlog</b>. The team holds a 15-minute daily <b>Scrum meeting</b>, led by the Scrum master, answering: what did you do, what obstacles, what next. No changes are introduced during a sprint. A <b>demo</b> shows the increment to the customer.</p>
<p><b>Comparison:</b> both deliver increments, welcome change and involve the customer. Scrum concentrates on <i>managing</i> work (backlog, sprint, meetings). XP concentrates on <i>engineering</i> practices (test first, pair programming, refactoring, continuous integration). XP plans with stories and velocity; Scrum with backlogs and sprints.</p></details>
"""

s = open(P, encoding="utf-8").read()
s = re.sub(r"\n?<more>.*?</more>", "", s, flags=re.S)  # safe to run again
used = set()
def add(m):
    head, title, inner = m.group(1), m.group(2), m.group(3)
    if title == "Exam preparation: long questions":
        say = re.search(r"<say>.*?</say>", inner, re.S).group(0)
        return head + ANSWERS + say + "\n</slide>"
    if title in M:
        used.add(title)
        return head + inner.replace("<say>", "<more>" + M[title].strip() + "</more>\n<say>", 1) + "</slide>"
    return m.group(0)
s = re.sub(r'(<slide t="([^"]*)">)(.*?)</slide>', add, s, flags=re.S)
open(P, "w", encoding="utf-8").write(s)
print("explained", len(used), "of", len(M), "| not matched:", sorted(set(M) - used))
