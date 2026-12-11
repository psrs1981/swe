# Extra steps needed by the question bank. SLIDES[module][title] = html; AFTER[module][title] = title of the step it follows.
# Source notes: "lecture PPT" = the user's PPT folder; "Sommerville" content comes from the user's Software Requirements PPT.
SLIDES = {1: {}, 2: {}, 3: {}, 4: {}, 5: {}}
AFTER = {1: {}, 2: {}, 3: {}, 4: {}, 5: {}}

def add(n, title, after, body):
    SLIDES[n][title] = body
    AFTER[n][title] = after

# ------------------------------------------------------------------ MODULE 1
add(1, "Types of software and attributes of good software", "What is software engineering?", """
<p>This step answers the question "list the types of software" and the long question "identify the attributes of good software and explain the key challenges in software engineering". (Source: your lecture 1 PPT and the textbook.)</p>
<h4>Types (categories) of software</h4>
<table><tr><th>Type</th><th>What it is</th><th>Example</th></tr>
<tr><td>System software</td><td>A collection of programs written to service other programs.</td><td>Operating system, compiler, device drivers</td></tr>
<tr><td>Application software</td><td>Stand-alone programs that solve a specific business need.</td><td>Payroll, point-of-sale, online auction</td></tr>
<tr><td>Engineering / scientific software</td><td>Number crunching, simulation, computer-aided design.</td><td>MATLAB, CAD, weather simulation</td></tr>
<tr><td>Embedded software</td><td>Resides in read-only memory and controls products and systems.</td><td>Washing machine, car brake controller</td></tr>
<tr><td>Product-line software</td><td>Designed to give a specific capability to many customers.</td><td>Word processor, spreadsheet, games</td></tr>
<tr><td>Web / mobile applications</td><td>Network-centric software, from simple pages to full computing platforms.</td><td>Online shop, banking app</td></tr>
<tr><td>Artificial intelligence software</td><td>Uses non-numerical algorithms for problems that are not easy to compute.</td><td>Robotics, expert systems, speech recognition</td></tr></table>
<h4>Attributes of good software</h4>
<table><tr><th>Attribute</th><th>Meaning</th></tr>
<tr><td><b>Maintainability</b></td><td>Software must be written so that it can evolve to meet changing customer needs.</td></tr>
<tr><td><b>Dependability and security</b></td><td>Reliable, safe and secure: it must not cause physical or economic damage when it fails, and malicious users must not be able to misuse it.</td></tr>
<tr><td><b>Efficiency</b></td><td>It must not waste memory or processor time: responsiveness, processing time, resource use.</td></tr>
<tr><td><b>Acceptability</b></td><td>It must be understandable, usable and compatible with the systems its users already use.</td></tr></table>
<more><h4>Key challenges facing software engineering</h4>
<ol><li><b>Heterogeneity:</b> software must run as a distributed system across networks that mix old and new computers, devices and languages, and be built from legacy systems written years earlier.</li>
<li><b>Business and social change (delivery):</b> business needs change fast, so software must be built and delivered in far shorter time without losing quality.</li>
<li><b>Security and trust:</b> software is part of life, so users must be able to trust it. This is especially true of web-based systems.</li>
<li><b>Scale:</b> from tiny embedded devices to internet-scale systems used by millions.</li></ol>
<b>How to write it in the exam:</b> list the 4 attributes with one line each, then the challenges with one example each. Add one line: "Software engineering responds to these by using processes, methods and tools."</more>
""")

add(1, "Formal technical reviews: purpose", "Umbrella activities", """
<p>A <b>formal technical review (FTR)</b> is an umbrella activity: a meeting of technical people to assess a work product (requirements model, design, code) <b>before</b> it goes to the next step.</p>
<h4>Purpose of conducting FTRs (2 marks)</h4>
<ol><li>To uncover errors in function, logic or implementation of any work product.</li>
<li>To verify that the software under review meets its requirements.</li>
<li>To ensure that the software has been represented according to predefined standards.</li>
<li>To achieve software that is developed in a uniform manner.</li>
<li>To make projects more manageable.</li></ol>
<p>It also trains junior engineers, since they see how others analyse and design. The full FTR meeting, its guidelines and the defect amplification model are taught in Module 5, Class 6.</p>
""")

add(1, "Framework activities are the same, the work tasks are not", "Identifying a task set", """
<p><b>Question:</b> "Describe a process framework in your own words. When we say framework activities are applicable to all projects, does this mean the same work tasks are applied to all projects, regardless of size and complexity? Explain."</p>
<h4>Process framework in my own words</h4>
<p>A process framework is the skeleton of a software process. It names a small set of <b>framework activities</b> (communication, planning, modeling, construction, deployment) that every project needs, and a set of <b>umbrella activities</b> (project tracking, risk management, quality assurance, reviews, configuration management and so on) that run across the whole project. Each framework activity contains actions, and each action contains work tasks.</p>
<h4>Answer: No, the same work tasks are not used</h4>
<p>The <b>activities are the same, the work tasks are different</b>. The task set is chosen to suit the project. The framework gives the shape; the team decides how much detail to add.</p>
<table><tr><th>Framework activity</th><th>Small, simple project (a leaflet website)</th><th>Large, critical project (an online banking system)</th></tr>
<tr><td>Communication</td><td>Phone call or short email with the customer; a one-page list of needs.</td><td>Many stakeholder meetings, written use cases, formal sign-off, requirements review.</td></tr>
<tr><td>Planning</td><td>A to-do list and a delivery date.</td><td>Detailed schedule, effort estimate, risk plan, quality plan.</td></tr>
<tr><td>Modeling</td><td>Rough sketch on paper.</td><td>Full analysis and design models, reviewed formally.</td></tr>
<tr><td>Construction</td><td>Code and a few tests.</td><td>Coding standards, unit, integration and system test plans.</td></tr>
<tr><td>Deployment</td><td>Upload and tell the customer.</td><td>Staged release, training, support and feedback cycle.</td></tr></table>
<p><b>Conclusion:</b> framework activities apply to every project, but the work tasks, the degree of rigor and the documentation depend on project size, complexity, risk and team. This is what "adapting a process" means.</p>
""")

add(1, "Specialized process models with examples", "Formal methods and aspect-oriented development", """
<p>Specialized process models take on many features of the traditional models but are used when a narrow, specific approach to software engineering is needed. The question bank asks you to "name" them (2 marks) and to "discuss with example" (16 marks).</p>
<table><tr><th>Model</th><th>Idea in one line</th><th>Example project</th></tr>
<tr><td><b>Component-based development</b></td><td>Build from pre-packaged, reusable software components. Steps: identify candidate components, qualify them, adapt them, integrate them, update them.</td><td>An online shop using ready-made payment, login and shopping-cart components.</td></tr>
<tr><td><b>Formal methods model</b></td><td>Write a mathematical specification of the system and prove it correct, so ambiguity, incompleteness and inconsistency are found by mathematics, not by review.</td><td>Aircraft flight control, railway signalling, medical devices (safety-critical).</td></tr>
<tr><td><b>Aspect-oriented software development (AOSD)</b></td><td>Define "aspects" for crosscutting concerns that affect many components, such as security, logging or error handling, and weave them in.</td><td>One logging and security aspect applied to every transaction module of a banking system.</td></tr></table>
<more><b>Advantages and drawbacks to mention:</b> component-based gives faster delivery and reuse, but requirements may be compromised to fit the components; formal methods give very low defects, but are time-consuming, costly and hard for customers to read; aspect-oriented keeps code clean, but is still new and needs special tools.</more>
<p>Also say: the Unified Process, cleanroom and agile models are sometimes grouped here too, and each has its own class in this module.</p>
""")

add(1, "Three projects suited to the incremental model", "Incremental example: a word processor", """
<p><b>Question:</b> "List and explain three examples of software projects that would be amenable to the incremental model. Be specific."</p>
<p><b>When is the incremental model suitable?</b> When requirements are well understood but the full team or the full budget is not available at once, when the customer wants a working core quickly, and when the system can naturally be split into features delivered one after another.</p>
<ol>
<li><b>College management (ERP) system.</b> Increment 1: student admission and fee records. Increment 2: attendance and examinations. Increment 3: library and hostel. Increment 4: placement and reports. The college starts using increment 1 in the first semester while the rest is built, and early use gives feedback.</li>
<li><b>Online auction sales site.</b> Increment 1: registration, seller listing and bidding (the core). Increment 2: payment gateway and invoices. Increment 3: ratings, recommendations and mobile app. Early release lets the company earn money and learn from real users.</li>
<li><b>Mobile banking application.</b> Increment 1: login, balance and mini-statement. Increment 2: money transfer. Increment 3: bill payment and cards. Increment 4: loans and investments. Security and regulators can be satisfied step by step, and the staff available is small at first.</li></ol>
<more><b>Why incremental fits all three:</b> (1) a useful core product is delivered early; (2) each increment is small, so risk is lower and errors are found earlier; (3) customer feedback after each increment guides the next; (4) staffing can be added later for later increments.</more>
""")

add(1, "Management myth versus customer myth", "Software myths: practitioner", """
<p>The question bank asks to "inspect", "compare" or "compare different types of myths". Learn the three types in a single table, then the two examples of each.</p>
<table><tr><th></th><th>Management myth</th><th>Customer myth</th><th>Practitioner myth</th></tr>
<tr><td><b>Who believes it</b></td><td>Managers under pressure of budget and schedule.</td><td>Customers (internal or outside).</td><td>Software practitioners (programmers).</td></tr>
<tr><td><b>Cause</b></td><td>Pressure to maintain budgets, keep schedules and improve quality; clinging to a belief that lessens the pressure.</td><td>Poor communication between customer and developer; false expectations.</td><td>Old habits of the craft of programming.</td></tr>
<tr><td><b>Effect</b></td><td>Wrong team size, tools and schedule; project falls behind.</td><td>Unclear requirements, dissatisfaction and rework.</td><td>Poor quality and late discovery of defects.</td></tr>
<tr><td><b>Example myth</b></td><td>"We already have a book of standards, so the team will follow them." / "If we fall behind, add more programmers."</td><td>"A general statement of objectives is enough to start; details can come later." / "Software is flexible, so changes are easy."</td><td>"Once we write the program and get it to work, our job is done." / "Until I get it running I cannot assess its quality."</td></tr>
<tr><td><b>Reality</b></td><td>Standards exist but are not used; adding people late makes the project later.</td><td>Ambiguous objectives lead to failure; the cost of change rises as the project proceeds.</td><td>Most work is done after delivery; reviews find errors earlier.</td></tr></table>
""")

add(1, "“Good enough” software: speed versus quality", "Which model would you choose?", """
<p><b>Question:</b> "What are the advantages and disadvantages of developing software in which quality is 'good enough'? What happens when we emphasize development speed over product quality?"</p>
<p><b>Meaning:</b> "Good enough" software delivers the high-quality functions users want now, and ships it with known bugs in obscure functions, to be fixed in the next release. It is a deliberate trade of completeness for time to market.</p>
<h4>Advantages</h4>
<ul><li>Reaches the market first and earns revenue earlier.</li><li>Real users give feedback early, which guides the next release.</li><li>Lower development cost and effort for the first version.</li><li>Useful when requirements are changing quickly, since a fully polished product may be obsolete.</li></ul>
<h4>Disadvantages</h4>
<ul><li>Known defects reach the users and damage the reputation of the company.</li><li>In critical software (banking, medical, aviation) a defect can cause money loss or danger, so it cannot be used.</li><li>Fixing errors after release costs far more than fixing them during development.</li><li>Poor structure builds up and makes later maintenance expensive.</li><li>Security holes may be left open.</li></ul>
<more><b>When speed is placed over quality:</b> the team skips reviews and testing; errors are amplified through the later activities (see defect amplification, Module 5); the product needs many patches; customers lose trust; maintenance and rework eat the time that was saved, so the project is often slower overall.</more>
<p><b>Conclusion:</b> "good enough" can be acceptable for non-critical, fast-moving products if the core functions are right and the bugs are not dangerous. It is never acceptable for safety or security critical software.</p>
""")

# ------------------------------------------------------------------ MODULE 2
add(2, "Requirements engineering process: the activities", "The seven tasks at a glance", """
<p>The requirements engineering (RE) process may be shown as four high-level activities (Sommerville, your Software Requirements PPT) that repeat as a spiral:</p>
<ol><li><b>Feasibility study:</b> assess whether the system is useful to the business and can be built within budget and technology.</li>
<li><b>Requirements elicitation and analysis:</b> discover requirements by talking to stakeholders, studying documents and watching users. Its inner activities are:
<ul><li><b>Requirements discovery</b> (interacting with stakeholders)</li><li><b>Requirements classification and organization</b> (group related requirements into clusters)</li><li><b>Requirements prioritization and negotiation</b> (resolve conflicts)</li><li><b>Requirements specification</b> (write them down)</li></ul></li>
<li><b>Requirements specification:</b> convert the requirements into a standard form (user requirements and system requirements).</li>
<li><b>Requirements validation:</b> check that the requirements define the system the customer wants (realism, consistency, completeness).</li></ol>
<p>The spiral view shows that the activities are repeated: the amount of time and effort given to each depends on the stage of the project and the type of system. Requirements management goes on through the whole process.</p>
<more><b>Link to the textbook's seven tasks:</b> inception, elicitation, elaboration, negotiation, specification, validation and requirements management (Class 1, Step 1.3). Use the seven tasks when the question says "seven distinct tasks"; use the four activities when it says "activities of the requirements engineering process".</more>
""")

add(2, "Elicitation versus analysis", "Problems of elicitation", """
<p>Requirements elicitation and requirements analysis are two connected activities, but they are different. Use this table for the 2-mark question.</p>
<table><tr><th></th><th>Requirements elicitation</th><th>Requirements analysis</th></tr>
<tr><td><b>Meaning</b></td><td>Finding out and collecting what the stakeholders need.</td><td>Studying, refining and checking the collected requirements.</td></tr>
<tr><td><b>Question it answers</b></td><td>"What do the users need?"</td><td>"Are these needs complete, consistent and possible? How do they fit together?"</td></tr>
<tr><td><b>Main activity</b></td><td>Interviews, questionnaires, meetings (FAST), observation, QFD, use scenarios.</td><td>Classifying, finding conflicts and gaps, modeling (use cases, data, flow, class, behaviour).</td></tr>
<tr><td><b>Output</b></td><td>Raw list of needs, user stories, scenarios, notes.</td><td>Analysis model and refined, prioritized requirements.</td></tr>
<tr><td><b>Order</b></td><td>First (gathering).</td><td>After elicitation, and repeated with it.</td></tr></table>
<p>Elicitation difficulties (scope, understanding, volatility) are covered in the previous step.</p>
""")

add(2, "Requirements prioritization and negotiation", "Negotiating requirements: win-win", """
<p><b>Requirements prioritization and negotiation</b> is the activity in which, because several stakeholders are involved, conflicting requirements are ranked and the conflicts are resolved through negotiation until all sides agree on compromise requirements. (Your Software Requirements PPT: "Inevitably, when multiple stakeholders are involved, requirements will conflict.")</p>
<h4>Prioritization</h4>
<p>Requirements are ranked by importance, cost and risk, for example <b>Must have, Should have, Could have, Won't have this time</b>. Only the "must have" items go into release one.</p>
<h4>Negotiation steps</h4>
<ol><li>Identify the key stakeholders and the requirements that conflict.</li><li>Find each party's win conditions.</li><li>Meet and discuss; weigh cost, time and risk.</li><li>Agree a compromise (win-win), record it and update the requirements document.</li></ol>
<p>Example: the marketing manager wants Internet access in release one, the software manager says it cannot be done in time. Agreed result: ship home security first and add a limited Internet function in release two.</p>
""")

add(2, "Requirements change management process", "Requirements management and monitoring", """
<p>Requirements change management should be applied to <b>all proposed changes</b> to the requirements. Its principal stages (your Software Requirements PPT):</p>
<div class="art"><ul class="vl arrows"><li style="--k:#2563eb"><i>🔎</i><div><b>1. Problem analysis and change specification</b><span>Discuss the requirements problem and propose a change; check that the change request is valid.</span></div></li><li style="--k:#0d9488"><i>⚖️</i><div><b>2. Change analysis and costing</b><span>Assess the effect of the change on the other requirements, using traceability; estimate cost.</span></div></li><li style="--k:#c2640a"><i>🛠️</i><div><b>3. Change implementation</b><span>If accepted, modify the requirements document and the design and code so they reflect the change.</span></div></li></ul></div>
<p>If the change is rejected after analysis, the process ends and the reason is recorded. Keep the requirements document written so that changes can be made without much rework.</p>
""")

add(2, "Requirements management planning", "Requirements change management process", """
<p><b>Requirements management</b> is the process of managing changing requirements during the requirements engineering process and system development. Requirements are inevitably incomplete and inconsistent; new requirements emerge as business needs change; different viewpoints give contradictory requirements.</p>
<p><b>Requirements management planning:</b> in the requirements engineering process you must plan the following (your Software Requirements PPT):</p>
<ol><li><b>Requirements identification:</b> how each requirement is individually identified (a unique number).</li>
<li><b>A change management process:</b> the process followed when analysing a requirements change.</li>
<li><b>Traceability policies:</b> how much information about relationships between requirements, and between requirements and design, is kept.</li>
<li><b>CASE tool support:</b> the tools needed to store, search and manage the requirements and the changes.</li></ol>
<more><b>Enduring and volatile requirements:</b> enduring requirements are stable and come from the core activity of the customer organisation (a hospital will always have doctors and nurses); volatile requirements change during development or use (those that come from health-care policy). Classify them so that volatile ones get extra attention.</more>
""")

add(2, "Classification of non-functional requirements", "Functional and non-functional requirements", """
<p>Non-functional requirements are constraints on the services or functions offered by the system: timing, standards, the development process. They often matter more than individual functions. They are classified into three groups:</p>
<table><tr><th>Class</th><th>Meaning</th><th>Sub-types</th><th>Example</th></tr>
<tr><td><b>Product requirements</b></td><td>Specify how the delivered product must behave.</td><td>Usability, efficiency (performance, space), dependability, security</td><td>"The system shall respond to a search within 2 seconds."</td></tr>
<tr><td><b>Organizational requirements</b></td><td>Come from policies and procedures in the customer's and developer's organisation.</td><td>Environmental, operational, development (process, standards)</td><td>"The system shall be developed using the company's coding standard and delivered in Java."</td></tr>
<tr><td><b>External requirements</b></td><td>Come from factors outside the system and its development.</td><td>Regulatory, legislative (privacy, safety), ethical</td><td>"The system shall follow the data-protection law; patients' records are not shown to others."</td></tr></table>
<p>Functional requirements describe <i>what</i> the system does (e.g. "A user can search all clinics"); non-functional requirements describe <i>how well</i> or under which constraints it does so.</p>
""")

add(2, "Metrics for specifying non-functional requirements", "How to identify and state non-functional requirements", """
<p>Non-functional requirements should be stated quantitatively so that they can be tested. A goal ("easy to use") is vague; a verifiable requirement ("after two hours training, not more than two errors per day") can be measured.</p>
<table><tr><th>Property</th><th>Measure</th></tr>
<tr><td><b>Speed</b></td><td>Processed transactions per second; user/event response time; screen refresh time.</td></tr>
<tr><td><b>Size</b></td><td>Megabytes; number of ROM chips.</td></tr>
<tr><td><b>Ease of use</b></td><td>Training time; number of help frames.</td></tr>
<tr><td><b>Reliability</b></td><td>Mean time to failure; probability of unavailability; rate of failure occurrence; availability.</td></tr>
<tr><td><b>Robustness</b></td><td>Time to restart after failure; percentage of events causing failure; probability of data corruption on failure.</td></tr>
<tr><td><b>Portability</b></td><td>Percentage of target-dependent statements; number of target systems.</td></tr></table>
<p><b>Requirements interaction:</b> non-functional requirements can conflict (a spacecraft needs few chips to save weight, but low-power chips may mean more chips), so decide which is most critical.</p>
""")

add(2, "Non-functional requirements of an on-line banking system", "Metrics for specifying non-functional requirements", """
<p>Each requirement is written with a measurable value. Learn six and the class (product, organizational, external) each belongs to.</p>
<table><tr><th>Type</th><th>Requirement for the on-line banking system</th></tr>
<tr><td><b>Security (product)</b></td><td>All login and transactions shall use encrypted connections (TLS); an account is locked after three wrong passwords; a one-time password is needed for transfers above a set limit.</td></tr>
<tr><td><b>Performance (product)</b></td><td>A balance enquiry shall respond in under 2 seconds for 95% of requests; the system shall handle 5,000 concurrent users.</td></tr>
<tr><td><b>Reliability and availability (product)</b></td><td>Available 99.9% of the time (24x7); a failed transfer shall never debit one account without crediting the other (transaction integrity).</td></tr>
<tr><td><b>Usability (product)</b></td><td>A new customer shall complete a fund transfer without help after 15 minutes of training; support for English and local language.</td></tr>
<tr><td><b>Portability and interoperability (product)</b></td><td>Works on common browsers and on Android and iOS; connects to the ATM, UPI and card networks.</td></tr>
<tr><td><b>Legal and standards (external)</b></td><td>Complies with the central bank's rules and the data-protection law; audit logs kept for 7 years.</td></tr>
<tr><td><b>Development (organizational)</b></td><td>Built to the bank's coding and review standards and delivered on its approved platform.</td></tr></table>
""")

add(2, "Six non-functional requirements for an SRS", "Non-functional requirements of an on-line banking system", """
<p>The SRS template (Wiegers) has a section for non-functional requirements. Six that should be mentioned, each with one line and a measure:</p>
<ol><li><b>Performance:</b> response time, throughput, number of users supported.</li>
<li><b>Security:</b> authentication, authorization, encryption, audit.</li>
<li><b>Reliability:</b> mean time to failure, acceptable failure rate.</li>
<li><b>Availability:</b> percentage of time the system must be up; recovery time.</li>
<li><b>Usability:</b> training time, error rate, accessibility.</li>
<li><b>Portability / maintainability:</b> platforms supported, ease of change, standards followed.</li></ol>
<p>Other candidates: safety, capacity, interoperability, legal and regulatory, quality standards. Every one must be verifiable, so state a metric from the previous steps.</p>
""")

add(2, "Ways of writing a system requirements specification", "The software requirements document (SRS)", """
<p>The system requirements specification can be written in several ways (your Software Requirements PPT):</p>
<table><tr><th>Notation</th><th>Description</th></tr>
<tr><td><b>Natural language</b></td><td>Requirements written as numbered sentences in everyday language. Easy to understand, but has problems: lack of clarity, requirements confusion (functional and non-functional mixed up) and requirements amalgamation (several requirements in one sentence).</td></tr>
<tr><td><b>Structured natural language</b></td><td>Natural language written to a standard form or template with fixed fields (function, inputs, source, outputs, destination, action, precondition, postcondition, side effects). Example: a structured specification of a requirement for an insulin pump.</td></tr>
<tr><td><b>Tabular specification</b></td><td>Used with structured specification when the computation has several alternatives: a table of conditions and the action for each.</td></tr>
<tr><td><b>Graphical models</b></td><td>Use case, sequence and state diagrams, data flow diagrams: they show structure and behaviour and supplement the text.</td></tr>
<tr><td><b>Mathematical specifications</b></td><td>Based on finite-state machines or sets (formal methods). Unambiguous, but customers find them hard to read.</td></tr></table>
<h4>Guidelines for natural language</h4>
<ul><li>Invent a standard format and use it for all requirements.</li><li>Use language consistently: "shall" for mandatory, "should" for desirable.</li><li>Use text highlighting (bold, italic, colour) for key parts.</li><li>Avoid jargon, abbreviations and acronyms.</li><li>Associate a reason (rationale) with each requirement.</li></ul>
""")

add(2, "Requirements validation: checks and techniques", "Requirements validation: review questions", """
<p>Requirements validation shows that the requirements define the system the customer really wants. It is important because errors found late are expensive to fix.</p>
<h4>Types of validation checks</h4>
<table><tr><th>Check</th><th>Question</th></tr>
<tr><td>Validity</td><td>Does the system provide the functions that best support the customer's needs?</td></tr>
<tr><td>Consistency</td><td>Are there any requirements conflicts?</td></tr>
<tr><td>Completeness</td><td>Are all functions required by the customer included?</td></tr>
<tr><td>Realism</td><td>Can the requirements be implemented with the available budget and technology?</td></tr>
<tr><td>Verifiability</td><td>Can the requirements be checked (tested)?</td></tr></table>
<h4>Validation techniques</h4>
<ol><li><b>Requirements reviews:</b> a systematic manual analysis of the requirements by a group of people.</li>
<li><b>Prototyping:</b> use an executable model of the system so that users can try it and check the requirements.</li>
<li><b>Test-case generation:</b> develop tests for each requirement; if a test is difficult to design, the requirement is usually hard to implement and needs reconsidering.</li></ol>
""")

add(2, "Requirements reviews: who takes part and how", "Requirements validation: checks and techniques", """
<p><b>Who should be involved:</b> both client and contractor staff, i.e. customer representatives and end users, system analysts and requirements engineers, designers and programmers, testers or quality people, and a project manager. Reviews may be formal (completed documents are read in a planned meeting) or informal (good communication between developers, customers and users resolves problems early).</p>
<h4>How a requirements review might be organised (process model)</h4>
<div class="art"><ul class="vl arrows"><li style="--k:#2563eb"><i>📅</i><div><b>Plan the review</b><span>Select reviewers and agree the date.</span></div></li><li style="--k:#0d9488"><i>📤</i><div><b>Distribute the requirements document</b><span>Reviewers get it in advance.</span></div></li><li style="--k:#c2640a"><i>📖</i><div><b>Read the requirements and check</b><span>Each reviewer prepares comments and possible problems.</span></div></li><li style="--k:#db2777"><i>🗣️</i><div><b>Hold the review meeting</b><span>Discuss and agree each problem.</span></div></li><li style="--k:#7c3aed"><i>📝</i><div><b>Record actions and revise the document</b><span>Requirements engineer changes the document.</span></div></li><li style="--k:#16a34a"><i>✅</i><div><b>Check the revised document and sign off</b><span>Reviewers confirm the problems are fixed.</span></div></li></ul></div>
<h4>Review checks</h4>
<p>Verifiability (is it testable?), comprehensibility (is it properly understood?), traceability (is the origin clear?), adaptability (can it change without large impact on other requirements?).</p>
""")

# ------------------------------------------------------------------ MODULE 3
add(3, "Design engineering: definition and importance", "Firmness, commodity and delight", """
<p><b>Design engineering</b> encompasses the set of principles, concepts and practices that lead to the development of a high-quality system or product. Design is the core of software engineering: it is the activity in which the requirements are translated into a blueprint for constructing the software.</p>
<h4>Importance of design (why design first)</h4>
<ul><li>Design is the only way that we can accurately translate stakeholders' requirements into a finished software product.</li><li>It gives the <b>quality</b> of the software: errors are cheaper to remove from a design than from code.</li><li>It provides the representation of software that can be assessed for quality before coding.</li><li>It serves as the foundation for all the software engineering and support activities that follow (coding, testing, maintenance).</li></ul>
<p>Without design the result is an unstable system that fails when small changes are made, is hard to test and cannot be assessed for quality until late.</p>
""")

add(3, "Inheritance and the other design terms", "Abstraction", """
<p><b>Abstraction:</b> a view of a problem that extracts the essential information relevant to a particular audience without including the unnecessary details. Two types: <b>procedural abstraction</b> (a named sequence of instructions with a specific, limited function, e.g. <i>open</i> a door) and <b>data abstraction</b> (a named collection of data that describes a data object, e.g. the data of <i>door</i>: type, swing direction, weight).</p>
<p><b>Inheritance:</b> in object-oriented design, a mechanism by which a new class (subclass) acquires the attributes and operations of an existing class (superclass), so that common features are defined once and reused. Example: <i>SavingsAccount</i> and <i>CurrentAccount</i> inherit from <i>Account</i>.</p>
<table><tr><th>Abstraction</th><th>Inheritance</th></tr>
<tr><td>Hides detail and shows essentials.</td><td>Reuses features of a parent class in a child class.</td></tr>
<tr><td>Applies to procedures and data.</td><td>Applies to classes in object-oriented design.</td></tr></table>
""")

add(3, "Types of software architectures at a glance", "Why architecture is important", """
<p>Software architecture of a system is the structure of the system: the software components, their externally visible properties, and the relationships among them. The question bank asks for "different types of software architectures" (the architectural styles). Memory list:</p>
<ol><li><b>Data-centered architecture:</b> a central data store (repository or blackboard) accessed by client software. Example: a database system, a library catalogue.</li>
<li><b>Data-flow architecture:</b> pipes and filters; data flows through a series of transformations. Example: compiler, batch processing.</li>
<li><b>Call-and-return architecture:</b> a program structure of main program and subprograms (main/subprogram, remote procedure call).</li>
<li><b>Object-oriented architecture:</b> components encapsulate data and operations, and communicate by message passing.</li>
<li><b>Layered architecture:</b> layers, each performing operations closer to the machine instruction set (outer = user interface, inner = operating system). Example: a banking application, OSI model.</li></ol>
<p>Each style is explained with its figure in the next steps.</p>
""")

add(3, "Architectural style for a banking application", "Choosing and assessing a style", """
<p><b>Question:</b> "Among the architectural styles, which is suitable for a banking application? Justify."</p>
<p><b>Answer: the layered architecture (with a data-centered database at the bottom).</b></p>
<table><tr><th>Layer</th><th>Banking responsibility</th></tr>
<tr><td>Presentation layer</td><td>Web, mobile and ATM screens, where the customer enters requests.</td></tr>
<tr><td>Application (business logic) layer</td><td>Transfer, withdraw, loan, interest rules, authentication.</td></tr>
<tr><td>Data layer</td><td>Accounts, customers and transactions held in a central database.</td></tr></table>
<h4>Justification</h4>
<ul><li><b>Security:</b> each layer can be protected, and the outer layer cannot reach the database directly.</li>
<li><b>Maintainability:</b> a change in the user interface (a new mobile app) does not touch the business rules or the data.</li>
<li><b>Reuse:</b> the same business layer serves web, mobile, ATM and branch.</li>
<li><b>Data integrity:</b> a central database (data-centered style) keeps one consistent copy and supports transactions.</li>
<li><b>Scalability:</b> each layer can be run on separate servers.</li></ul>
<p>Not suitable: a pure data-flow (pipe and filter) style, since banking is interactive; its only disadvantage for layered is some performance loss from passing through layers.</p>
""")

add(3, "Decision-making techniques for architecture design", "Architectural style for a banking application", """
<p>Choosing an architecture is a decision among alternatives. Techniques used:</p>
<ol><li><b>Quality attribute (trade-off) analysis:</b> list the required qualities (performance, security, modifiability, availability) and judge each candidate style against them; the style that satisfies the most important ones wins. The Architecture Trade-off Analysis Method (ATAM) is the formal version.</li>
<li><b>Comparison (decision) matrix:</b> weigh each criterion, score each alternative and add the totals.</li>
<li><b>Scenario-based evaluation:</b> test each alternative against usage scenarios (a peak-load day, a change request, a failure).</li>
<li><b>Prototyping / architectural spike:</b> build a small part to learn the real cost and risk.</li>
<li><b>Use of known styles and patterns:</b> start from proven solutions (layers, pipes and filters).</li>
<li><b>Group techniques:</b> experts' reviews, brainstorming and voting; record the decision and the reason.</li></ol>
<p>The checks of control (is there a control hierarchy?) and data (how is data communicated?) in the previous step help assess the style. Architectural considerations: economy, visibility, spacing, symmetry, emergence.</p>
""")

add(3, "The design process: stages and diagram", "Generic task set for design", """
<p>Software design is an iterative process through which requirements are translated into a "blueprint" for constructing the software. At first the blueprint shows a holistic view; as iterations occur, refinement leads to lower levels of abstraction.</p>
<div class="art"><ul class="vl arrows"><li style="--k:#2563eb"><i>📋</i><div><b>Requirements model</b><span>Scenario, class, flow and behaviour elements.</span></div></li><li style="--k:#0d9488"><i>🏛️</i><div><b>1. Architectural design</b><span>Overall structure: subsystems, components, relationships.</span></div></li><li style="--k:#c2640a"><i>🗄️</i><div><b>2. Data / class design</b><span>Data structures and classes with attributes and operations.</span></div></li><li style="--k:#db2777"><i>🖥️</i><div><b>3. Interface design</b><span>How the software talks to users, other systems and its own parts.</span></div></li><li style="--k:#7c3aed"><i>🧩</i><div><b>4. Component-level design</b><span>Internal detail of each component: algorithms and data structures.</span></div></li><li style="--k:#16a34a"><i>🚚</i><div><b>5. Deployment design</b><span>How software is allocated to the physical environment.</span></div></li><li style="--k:#dc2626"><i>🔍</i><div><b>Design review → coding</b><span>Technical review, then input to construction and testing.</span></div></li></ul></div>
<h4>Applications</h4>
<p>The design model is used to (1) assess quality before coding, (2) guide coders and testers, (3) plan and estimate the work, (4) support maintenance.</p>
""")

add(3, "Characteristics of a good design", "Eight quality guidelines", """
<p>McGlaughlin's three characteristics serve as a guide to evaluating a good design:</p>
<ol><li>The design must implement all of the explicit requirements in the requirements model, and accommodate all the implicit requirements desired by stakeholders.</li>
<li>The design must be a readable, understandable guide for those who generate code and for those who test and support the software.</li>
<li>The design should provide a complete picture of the software, addressing the data, functional and behavioural domains from an implementation perspective.</li></ol>
<p>In practice a good design is also: <b>modular</b>, <b>hierarchical</b>, with <b>high cohesion and low coupling</b>, has <b>distinct representations</b> of data, architecture, interfaces and components, uses recognisable patterns, and is derived using a repeatable method driven by requirements.</p>
<p>The eight detailed quality guidelines are in the previous step.</p>
""")

add(3, "Structured analysis and structured design", "Functional independence: cohesion and coupling", """
<p><b>Structured analysis (SA):</b> a process-oriented technique of the 1970s for studying the problem. It builds a model of what the system must do using <b>data flow diagrams (DFD)</b> (levels 0, 1, 2), <b>a data dictionary</b>, process specifications (mini-specs, decision tables), and entity-relationship diagrams. Result: a logical model of the processes and data.</p>
<p><b>Structured design (SD):</b> converts the structured analysis model into a software structure. The DFD is mapped into a <b>structure chart</b> of modules arranged in a hierarchy (main module at the top, subordinate modules below), by <b>transform analysis</b> (for a flow with input, process and output branches) or <b>transaction analysis</b> (when one input leads to one of many processes).</p>
<ol><li>Review the fundamental system model and refine the DFD.</li><li>Decide whether the flow has transform or transaction characteristics.</li><li>Isolate the incoming, transform centre and outgoing flows.</li><li>Perform first-level factoring (control module and its sub-modules), then second-level factoring.</li><li>Refine the structure chart using design heuristics: high cohesion, low coupling, reasonable fan-in and fan-out.</li></ol>
<p>Both together form the classic function-oriented approach: <b>SA answers "what" (DFD), SD answers "how" (structure chart)</b>. Their link with the textbook: flow-oriented modeling, Module 2 Class 8.</p>
""")

add(3, "Layered arrangement of modules", "Structured analysis and structured design", """
<p>In a layered design the modules are arranged in <b>layers</b>, where each layer provides services to the layer above and uses the services of the layer below. A module of layer <i>n</i> may call only modules of layer <i>n-1</i>.</p>
<div class="art"><ul class="vl arrows"><li style="--k:#2563eb"><i>🖥️</i><div><b>User interface layer</b><span>Forms, menus, display</span></div></li><li style="--k:#0d9488"><i>⚙️</i><div><b>Application / business layer</b><span>Rules and workflows</span></div></li><li style="--k:#c2640a"><i>🔧</i><div><b>Utility / service layer</b><span>Security, logging, communication</span></div></li><li style="--k:#7c3aed"><i>🗄️</i><div><b>System / database layer</b><span>Storage, operating system, hardware access</span></div></li></ul></div>
<h4>Advantages</h4>
<ul><li>Each layer is independent: a change in one layer affects only the layer above it.</li><li>Layers can be tested one at a time.</li><li>Lower layers can be reused by many applications.</li><li>Supports portability: replace the lowest layer to move to a new platform.</li></ul>
<p>Disadvantage: extra layers can reduce performance. In the module-hierarchy (control) view, the same idea appears as <b>depth</b> (number of levels), <b>width</b> (span of control), <b>fan-out</b> and <b>fan-in</b>.</p>
""")

add(3, "Structured design versus detailed design", "Layered arrangement of modules", """
<table><tr><th></th><th>Structured design (high-level / architectural)</th><th>Detailed design (low-level)</th></tr>
<tr><td><b>Concern</b></td><td>Overall structure: the modules, their hierarchy and their interfaces.</td><td>Inside each module: algorithms, data structures and processing logic.</td></tr>
<tr><td><b>Question answered</b></td><td>"Which modules, and how do they connect?"</td><td>"How does each module do its job?"</td></tr>
<tr><td><b>Done by</b></td><td>Senior designers, architects.</td><td>Designers and programmers.</td></tr>
<tr><td><b>Output</b></td><td>Structure chart, module interface specification, architecture.</td><td>Flowcharts, pseudocode, decision tables, UML component and class details.</td></tr>
<tr><td><b>Level of detail</b></td><td>Coarse; many things left open.</td><td>Fine; ready to code.</td></tr>
<tr><td><b>Order</b></td><td>First.</td><td>After structured (high-level) design.</td></tr></table>
""")

add(3, "Object-oriented design with an example", "Design classes", """
<p><b>Object-oriented design (OOD)</b> builds a system as a collection of interacting <b>objects</b> that encapsulate data and operations. The steps:</p>
<ol><li>Define the context and use cases.</li><li>Identify the objects and classes (nouns in the use case): attributes and operations.</li><li>Define relationships: association, aggregation, inheritance.</li><li>Define behaviour: sequence and state diagrams.</li><li>Design the interface, data storage and architecture; refine.</li></ol>
<h4>Example: Library system (borrow a book)</h4>
<table><tr><th>Class</th><th>Attributes</th><th>Operations</th></tr>
<tr><td>Member</td><td>memberId, name, booksIssued</td><td>register(), borrow(), return()</td></tr>
<tr><td>Book</td><td>isbn, title, status</td><td>issue(), receive(), reserve()</td></tr>
<tr><td>Loan</td><td>loanId, issueDate, dueDate</td><td>calculateFine(), renew()</td></tr>
<tr><td>Librarian (inherits from Staff)</td><td>staffId</td><td>addBook(), removeBook()</td></tr></table>
<p><b>Relationships:</b> a Member <i>borrows</i> many Books through a Loan (one-to-many); Librarian <i>is a</i> Staff (inheritance). <b>Behaviour:</b> Member → borrow() → Loan created → Book.issue() marks it issued. Use the same classes in the sequence diagram of Module 2.</p>
<p>Benefits: reuse, maintainability and a natural mapping from the real world.</p>
""")

add(3, "Design patterns: a list to remember", "Kinds of patterns", """
<p><b>Design pattern:</b> a named nugget of insight that conveys the essence of a proven solution to a recurring problem within a certain context amid competing concerns.</p>
<p>The Gang of Four (GoF) 23 patterns are grouped into three kinds:</p>
<table><tr><th>Kind</th><th>Purpose</th><th>Patterns to list</th></tr>
<tr><td><b>Creational</b></td><td>How objects are created.</td><td>Singleton, Factory Method, Abstract Factory, Builder, Prototype</td></tr>
<tr><td><b>Structural</b></td><td>How classes and objects are composed.</td><td>Adapter, Bridge, Composite, Decorator, Facade, Flyweight, Proxy</td></tr>
<tr><td><b>Behavioral</b></td><td>How objects interact and share responsibility.</td><td>Observer, Strategy, Command, Iterator, State, Template Method, Visitor, Mediator, Memento, Chain of Responsibility, Interpreter</td></tr></table>
<p>Other kinds in the textbook: architectural patterns, component patterns, user-interface patterns, WebApp patterns.</p>
""")

add(3, "Why software measurement is necessary", "Metrics in process and project domains", """
<p><b>Software metrics</b> are quantitative measures of software, its process or its project. <b>Measurement</b> is the act of determining a measure.</p>
<h4>Why measurement is necessary</h4>
<ol><li>To <b>characterise</b>: understand processes, products and resources.</li><li>To <b>evaluate</b> the status of a project against its plan.</li><li>To <b>predict</b> effort, cost and schedule of future projects.</li><li>To <b>improve</b> the process: find weak areas.</li><li>To assess <b>quality</b> and decide when to release.</li><li>To track risks and make decisions with facts, not guesses.</li></ol>
<p>"You cannot control what you cannot measure."</p>
""")

add(3, "Software metrics: the list to remember", "Defect removal efficiency (DRE)", """
<table><tr><th>Group</th><th>Metrics</th></tr>
<tr><td><b>Process metrics</b></td><td>Defects found before release, errors per review hour, effort per activity.</td></tr>
<tr><td><b>Project metrics</b></td><td>Effort, cost, schedule, defects per phase.</td></tr>
<tr><td><b>Size-oriented</b></td><td>Lines of code (LOC), errors per KLOC, defects per KLOC, cost per LOC, pages of documentation per KLOC.</td></tr>
<tr><td><b>Function-oriented</b></td><td>Function points (FP): inputs, outputs, inquiries, files, external interfaces.</td></tr>
<tr><td><b>Object-oriented</b></td><td>Number of classes, scenario scripts, key classes, support classes.</td></tr>
<tr><td><b>Use case metrics</b></td><td>Use-case points.</td></tr>
<tr><td><b>WebApp metrics</b></td><td>Number of static pages, dynamic pages, internal and external links.</td></tr>
<tr><td><b>Quality metrics (Gilb)</b></td><td>Correctness, maintainability, integrity, usability. DRE = E/(E+D).</td></tr>
<tr><td><b>Design metrics</b></td><td>Fan-in, fan-out, cohesion, coupling, cyclomatic complexity.</td></tr></table>
""")

# ------------------------------------------------------------------ MODULE 4
add(4, "Unit testing across the life cycle", "What unit testing checks", """
<p><b>Question:</b> "Is unit testing possible or even desirable in all life cycle phases of software development? Justify with examples."</p>
<p><b>Answer:</b> Unit testing (testing the smallest piece, a function, class or module) is possible and desirable in the <b>construction</b> phase of every life-cycle model, but it is <b>not applicable</b> in every phase (requirements, design) where there is no executable code.</p>
<table><tr><th>Phase / model</th><th>Is unit testing possible?</th><th>Example</th></tr>
<tr><td>Requirements and design</td><td>No code yet, so no unit test. Use reviews and inspections instead; unit test cases can be <i>designed</i> from requirements.</td><td>Review of the specification; plan the test of a "calculate fine" function.</td></tr>
<tr><td>Coding / construction</td><td>Yes, essential: drivers and stubs, done by the developer.</td><td>Test <i>calculateFine()</i> with 0, 1 and 30 late days.</td></tr>
<tr><td>Incremental / agile</td><td>Yes, in every increment; automated unit tests are re-run each time (regression).</td><td>XP: write the unit test before the code.</td></tr>
<tr><td>Maintenance</td><td>Yes: after each change the unit and regression tests are re-run.</td><td>After a tax-rate change, re-test the billing module.</td></tr></table>
<p><b>Limits:</b> unit tests do not find integration, interface or system-level errors; for those, integration and system testing are needed. Therefore unit testing is desirable wherever code exists, but it is not enough.</p>
""")

add(4, "Testing versus debugging", "The debugging process", """
<table><tr><th></th><th>Testing</th><th>Debugging</th></tr>
<tr><td><b>Purpose</b></td><td>Find (show the presence of) errors.</td><td>Locate the cause of an error and remove it.</td></tr>
<tr><td><b>Starts when</b></td><td>When the code is available and test cases are ready.</td><td>After a test case uncovers an error.</td></tr>
<tr><td><b>Done by</b></td><td>Tester (developer or independent team).</td><td>Developer only.</td></tr>
<tr><td><b>Planned?</b></td><td>Yes: can be planned, designed and scheduled.</td><td>No: depends on the error found; time is not predictable.</td></tr>
<tr><td><b>Automation</b></td><td>Can be automated.</td><td>Mostly manual; needs knowledge of design.</td></tr>
<tr><td><b>Outcome</b></td><td>Pass or fail result, error report.</td><td>Fixed code and re-test.</td></tr></table>
<p>One line: testing finds the error; debugging finds why, and fixes it. Debugging is a consequence of successful testing.</p>
""")

# ------------------------------------------------------------------ MODULE 5
add(5, "The role of the SQA group", "Elements of SQA", """
<p>The <b>SQA group</b> is the team of people, separate from the developers, who serve as the customer's in-house representative: they assure that the product is built to meet quality standards.</p>
<h4>Role: how the SQA group improves quality</h4>
<ol><li><b>Prepares an SQA plan</b> for the project: evaluations, audits, standards, error reporting and records.</li>
<li><b>Participates in developing the project's software process description</b> and checks it against company policy and standards.</li>
<li><b>Reviews software engineering activities</b> to verify compliance with the defined process.</li>
<li><b>Audits designated work products</b> to check compliance with the defined process and reports the results.</li>
<li><b>Ensures that deviations are documented</b> and handled according to a documented procedure.</li>
<li><b>Records any noncompliance</b> and reports it to senior management; tracks the problems until resolved.</li>
<li>Coordinates the control and management of change and helps collect and analyse software metrics.</li></ol>
<p>Independence: the group reports to a manager outside the project, so quality problems are not hidden for the sake of the schedule.</p>
""")

add(5, "Risk information sheet: “Delivery deadline will be tightened”", "The RMMM plan and risk information sheet", """
<p><b>Question:</b> "Design a risk information sheet by refining the risk: 'Delivery deadline will be tightened'." Refine it first (CTC format: condition, transition, consequence), then fill the sheet.</p>
<h4>Refinement (condition, transition, consequence)</h4>
<ul><li><b>Condition:</b> the customer's market has a new competitor and the product is scheduled for release in 12 months.</li><li><b>Transition:</b> the customer/management announces that delivery must be 3 months earlier.</li><li><b>Consequence:</b> the team has less time for modeling, review and testing, so quality falls and the project overruns or ships with defects.</li></ul>
<h4>Risk information sheet</h4>
<table><tr><th>Field</th><th>Entry</th></tr>
<tr><td>Risk ID / date / probability / impact</td><td>R-07 / today / 60% / Critical (impact 2 on a 1-4 scale)</td></tr>
<tr><td>Description</td><td>Management or the customer may bring the delivery date forward.</td></tr>
<tr><td>Refinement / context</td><td>Competitor activity, market pressure, fixed-price contract; sub-conditions listed above.</td></tr>
<tr><td>Mitigation / monitoring</td><td>Build in increments so a useful core ships first; keep a 10% schedule buffer; keep key people; review the market and the customer's contact monthly; track velocity and the schedule weekly.</td></tr>
<tr><td>Management / contingency plan, trigger</td><td>Trigger: written request or a slip of more than 5% of the milestones. Plan: release the must-have features only, hire contract staff, defer the "could have" features to the next release.</td></tr>
<tr><td>Current status / originator / assigned to</td><td>Open / project manager / release manager</td></tr></table>
<p>Compare with the general risk information sheet in the previous step: the format is the same, only the entries change.</p>
""")
