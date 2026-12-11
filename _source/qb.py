# Question-bank layer: tags every board step with the exam questions it answers (2 / 8 / 16 marks),
# inserts the extra steps the bank needs, and adds a "Question bank map" step to each module.
# Source of the questions: SE Question Bank.doc (22IT101001). A 16-mark question with parts (a)/(b) is tagged 8 + 8.
import re, html
from qbslides import SLIDES, AFTER

# (id, marks, question text, [step titles that answer it])
Q = {
1: [
 ("1a", 2, "Name the specialized process models.", ["Component-based development", "Formal methods and aspect-oriented development", "Specialized process models with examples"]),
 ("1b", 2, "Define software engineering and list the types of software.", ["What is software engineering?", "Types of software and attributes of good software"]),
 ("1c", 2, "Sketch software engineering layered technology.", ["Software engineering is a layered technology", "The four layers in detail"]),
 ("1d", 2, "List the different types of software myths.", ["Software myths: management", "Software myths: customer", "Software myths: practitioner"]),
 ("1e", 2, "Write the core Agile Modeling principles.", ["Agile Modeling (AM)"]),
 ("1f", 2, "Name the phases of Extreme Programming.", ["Extreme Programming (XP)"]),
 ("1g", 2, "Name the life cycle phases of DSDM.", ["Dynamic Systems Development Method (DSDM)"]),
 ("1h", 2, "Classify the generic process activities.", ["The five generic framework activities"]),
 ("1i", 2, "Categorize the phases of the Unified Process model.", ["Phases of the Unified Process"]),
 ("1j", 2, "Write the purpose of conducting Formal Technical Reviews.", ["Formal technical reviews: purpose"]),
 ("Q1a", 8, "Compare and contrast Agile Modeling and Agile Unified Process.", ["Agile Modeling (AM)", "Agile Unified Process (AUP)", "Compare the agile methods"]),
 ("Q1b", 8, "Three examples of projects amenable to the incremental model.", ["Incremental process model", "Three projects suited to the incremental model"]),
 ("Q2a", 8, "Explain the software engineering practice process in detail.", ["The essence of practice", "Questions to ask at each step", "Hooker's seven general principles"]),
 ("Q2b", 8, "Explain the Agile Unified Process (AUP).", ["Agile Unified Process (AUP)"]),
 ("Q3a", 8, "Demonstrate the umbrella activities of a software process.", ["Umbrella activities"]),
 ("Q3b", 8, "Explain the layers of the Unified Process model.", ["The Unified Process (UP)", "Phases of the Unified Process", "What happens in each phase"]),
 ("Q4a", 8, "Describe a process framework; are the same work tasks applied to all projects?", ["The process framework", "Identifying a task set", "Framework activities are the same, the work tasks are not"]),
 ("Q4b", 8, "Explain the incremental model with a neat sketch.", ["Incremental process model", "Incremental example: a word processor"]),
 ("Q5a", 8, "List and explain the Agile principles.", ["What is an agile process?", "The 12 agility principles"]),
 ("Q5b", 8, "Distinguish the Scrum method in Agile modeling.", ["Scrum", "Scrum patterns"]),
 ("Q6a", 8, "Inspect management myth and customer myth.", ["Software myths: management", "Software myths: customer", "Management myth versus customer myth"]),
 ("Q6b", 8, "Explain Extreme Programming (XP).", ["Extreme Programming (XP)", "XP planning: user stories", "XP design, coding and testing"]),
 ("Q7a", 8, "Explain the generic process framework activities.", ["The five generic framework activities", "The process framework"]),
 ("Q7b", 8, "Advantages and disadvantages of “good enough” software; speed over quality.", ["“Good enough” software: speed versus quality"]),
 ("Q8a", 8, "Attributes of good software; key challenges in software engineering.", ["Types of software and attributes of good software"]),
 ("Q8b", 8, "All phases of the Unified Process and the Incremental model, with sketch.", ["Phases of the Unified Process", "What happens in each phase", "Incremental process model"]),
 ("Q9a", 8, "Compare the different types of myths.", ["Software myths: management", "Software myths: customer", "Software myths: practitioner", "Management myth versus customer myth"]),
 ("Q9b", 8, "Explain the Waterfall model and the Incremental model.", ["The waterfall model (classic life cycle)", "Waterfall: the book's diagram", "Incremental process model", "Revision: compare the process models"]),
 ("Q10", 16, "Discuss the specialized process models with example.", ["Component-based development", "Formal methods and aspect-oriented development", "Specialized process models with examples"]),
],
2: [
 ("2a", 2, "What is requirements prioritization and negotiation?", ["Requirements prioritization and negotiation", "Negotiating requirements: win-win"]),
 ("2b", 2, "List the data modeling concepts of requirements modeling.", ["Data objects, attributes and relationships", "Cardinality and modality"]),
 ("2c", 2, "Draw the requirements change management process.", ["Requirements change management process"]),
 ("2d", 2, "List the non-functional classifications with examples.", ["Classification of non-functional requirements", "Functional and non-functional requirements"]),
 ("2e", 2, "Write the metrics for specifying non-functional requirements.", ["Metrics for specifying non-functional requirements"]),
 ("2f", 2, "Draw and describe the flow modeling notations.", ["Flow-oriented modeling: DFD symbols"]),
 ("2g", 2, "List the basic data modeling concepts.", ["Data objects, attributes and relationships", "Entity relationship diagram (ERD)"]),
 ("2h", 2, "What is included in the SRS document?", ["The software requirements document (SRS)"]),
 ("2i", 2, "Difference between requirements elicitation and analysis.", ["Elicitation versus analysis"]),
 ("2j", 2, "What is requirement modeling for Web apps?", ["How much analysis is enough for Web and mobile apps?", "Case study: the SafeHome web app"]),
 ("Q1a", 8, "Steps of the requirements elicitation and analysis process model.", ["Requirements engineering process: the activities", "Elicitation versus analysis", "Tasks 1 to 3: inception, elicitation, elaboration"]),
 ("Q1b", 8, "Compare functional and non-functional requirements with example.", ["Functional and non-functional requirements", "Classification of non-functional requirements"]),
 ("Q2a", 8, "Non-functional requirements for an on-line banking system.", ["Non-functional requirements of an on-line banking system"]),
 ("Q2b", 8, "Flow-oriented modeling concepts with example.", ["Flow-oriented modeling: DFD symbols", "DFD levels and balancing", "SafeHome DFD: level 0, 1 and 2"]),
 ("Q3a", 8, "Requirements validation checks and validation techniques.", ["Requirements validation: review questions", "Requirements validation: checks and techniques"]),
 ("Q3b", 8, "Short note on requirements management planning.", ["Requirements management planning", "Requirements management and monitoring"]),
 ("Q4a", 8, "Discuss (i) elicitation (ii) validation.", ["Tasks 1 to 3: inception, elicitation, elaboration", "Requirements engineering process: the activities", "Requirements validation: checks and techniques"]),
 ("Q4b", 8, "Types of checks on the requirements document; validation techniques.", ["Requirements validation: review questions", "Requirements validation: checks and techniques"]),
 ("Q5a", 8, "Define requirements engineering; the seven distinct tasks.", ["The seven tasks at a glance", "Tasks 1 to 3: inception, elicitation, elaboration", "Tasks 4 to 7: negotiation, specification, validation, management"]),
 ("Q5b", 8, "Elicitation and the analysis process in detail.", ["Requirements engineering process: the activities", "Collaborative requirements gathering: basic guidelines", "How the meeting runs", "Quality function deployment (QFD)", "Elicitation versus analysis"]),
 ("Q6a", 8, "Design UML models that supplement the use case.", ["Activity diagram", "Swimlane diagram", "Class-based elements: finding classes", "Behavioral elements: state and sequence diagrams"]),
 ("Q6b", 8, "Scenario-based modeling: refining a preliminary use case.", ["Scenario-based modeling: from narrative to steps", "Refining the use case: secondary scenarios and exceptions"]),
 ("Q7a", 8, "Structure of a Software Requirement Specification document.", ["The software requirements document (SRS)"]),
 ("Q7b", 8, "Data modeling concepts with example.", ["Data objects, attributes and relationships", "Cardinality and modality", "Entity relationship diagram (ERD)"]),
 ("Q8a", 8, "Activities of the requirements engineering process.", ["Requirements engineering process: the activities", "The seven tasks at a glance"]),
 ("Q8b", 8, "List and explain the analysis rules of thumb.", ["Analysis rules of thumb (Arlow and Neustadt)"]),
 ("Q9a", 8, "Three requirements modeling classes for Web and mobile apps.", ["How much analysis is enough for Web and mobile apps?", "Case study: the SafeHome web app"]),
 ("Q9b", 8, "Ways of writing the system requirements specification.", ["Ways of writing a system requirements specification"]),
 ("Q10a", 8, "Who is involved in a requirements review; review process model.", ["Requirements reviews: who takes part and how"]),
 ("Q10b", 8, "Six non-functional requirements to mention in the SRS.", ["Six non-functional requirements for an SRS", "Metrics for specifying non-functional requirements"]),
],
3: [
 ("3a", 2, "What is design engineering?", ["Design engineering: definition and importance", "From requirements model to design model"]),
 ("3b", 2, "Define abstraction and inheritance.", ["Abstraction", "Inheritance and the other design terms"]),
 ("3c", 2, "Importance of information hiding.", ["Information hiding"]),
 ("3d", 2, "Define design pattern.", ["Context, problem, forces, solution", "Frameworks and the pattern template"]),
 ("3e", 2, "Different types of software architectures.", ["Types of software architectures at a glance"]),
 ("3f", 2, "List design patterns.", ["Kinds of patterns", "Design patterns: a list to remember"]),
 ("3g", 2, "Recall software metrics.", ["Metrics in process and project domains", "Software measurement: direct and indirect"]),
 ("3h", 2, "Why is software measurement necessary?", ["Why software measurement is necessary"]),
 ("3i", 2, "List software metrics.", ["Software metrics: the list to remember"]),
 ("3j", 2, "Different types of software architectures.", ["Types of software architectures at a glance"]),
 ("Q1a", 8, "Analyze architectural styles and patterns; which suits a banking application?", ["Data-centered architecture", "Data-flow architecture", "Call-and-return architecture", "Object-oriented and layered architectures", "Architectural style for a banking application"]),
 ("Q1b", 8, "Describe design within the context of software engineering.", ["Design engineering: definition and importance", "From requirements model to design model"]),
 ("Q2a", 8, "Quality guidelines required during the design process.", ["Eight quality guidelines", "Three goals of a good design (McGlaughlin)"]),
 ("Q2b", 8, "Function Point metrics and their applications.", ["Function-oriented metrics: LOC versus FP"]),
 ("Q3a", 8, "Discuss any two architectural styles and patterns.", ["Data-centered architecture", "Data-flow architecture", "Call-and-return architecture", "Object-oriented and layered architectures"]),
 ("Q3b", 8, "Design process with a neat diagram and its major applications.", ["The design process: stages and diagram", "From requirements model to design model"]),
 ("Q4a", 8, "Short note on modular design.", ["Separation of concerns and modularity", "Functional independence: cohesion and coupling"]),
 ("Q4b", 8, "Structured analysis and structured design in detail.", ["Structured analysis and structured design"]),
 ("Q5a", 8, "Layered arrangement of modules in software design.", ["Layered arrangement of modules", "Object-oriented and layered architectures"]),
 ("Q5b", 8, "Characteristics of a good design.", ["Characteristics of a good design", "Eight quality guidelines"]),
 ("Q6a", 8, "Structured design versus detailed design.", ["Structured design versus detailed design"]),
 ("Q6b", 8, "Usage of design patterns in architectural design.", ["Pattern-based design in context", "Pattern-based design tasks", "Kinds of patterns"]),
 ("Q7a", 8, "Object-oriented design with an example.", ["Object-oriented design with an example"]),
 ("Q7b", 8, "What is software architecture? Its importance.", ["Why architecture is important", "What makes up a style"]),
 ("Q8a", 8, "Overview of the design process.", ["The design process: stages and diagram", "Generic task set for design"]),
 ("Q8b", 8, "Classify the various design concepts.", ["Abstraction", "Architecture and patterns", "Separation of concerns and modularity", "Information hiding", "Functional independence: cohesion and coupling", "Refinement, aspects and refactoring", "Design classes"]),
 ("Q9a", 8, "Stages in the design process.", ["The design process: stages and diagram"]),
 ("Q9b", 8, "What is the design process and why is it important?", ["The design process: stages and diagram", "Design engineering: definition and importance"]),
 ("Q10a", 8, "Decision-making techniques for software architecture design.", ["Decision-making techniques for architecture design", "Choosing and assessing a style"]),
 ("Q10b", 8, "Classify the metrics for software quality.", ["Four measures of quality (Gilb)", "Defect removal efficiency (DRE)", "Software metrics: the list to remember"]),
],
4: [
 ("4a", 2, "Define alpha and beta testing.", ["Alpha and beta testing"]),
 ("4b", 2, "Differentiate testing and debugging.", ["Testing versus debugging"]),
 ("4c", 2, "Draw the software testing strategy for conventional software.", ["The big picture: testing spiral"]),
 ("4d", 2, "Types of black-box testing.", ["Black-box testing and graph-based methods", "Equivalence partitioning", "Boundary value analysis", "Orthogonal array testing"]),
 ("4e", 2, "Purpose of verification and validation testing.", ["Verification and validation"]),
 ("4f", 2, "Types of integration testing and approaches.", ["Integration testing: big bang versus incremental", "Top-down integration", "Bottom-up integration"]),
 ("4g", 2, "Different types of system testing.", ["System testing"]),
 ("4h", 2, "Techniques of white-box testing.", ["Black-box and white-box views", "Basis path testing" if False else "Three ways to compute V(G)", "Control structure testing"]),
 ("4i", 2, "Three main debugging strategies.", ["Debugging strategies"]),
 ("4j", 2, "Compare validation and verification.", ["Verification and validation"]),
 ("Q1a", 8, "Analyze white-box and black-box testing.", ["Black-box and white-box views", "Black-box testing and graph-based methods"]),
 ("Q1b", 8, "Importance of validation test criteria.", ["Validation testing"]),
 ("Q2a", 8, "Who performs the validation test: developer or user? Justify.", ["Who tests the software?", "Alpha and beta testing", "Validation testing"]),
 ("Q2b", 8, "Is unit testing possible in all life-cycle phases? Justify.", ["Unit testing across the life cycle", "What unit testing checks"]),
 ("Q3", 16, "Basis path testing and control structure testing with example.", ["Three ways to compute V(G)", "Four steps to derive test cases", "Worked example from the book: procedure average", "Control structure testing"]),
 ("Q4", 16, "Strategic approach and strategic issues to software testing.", ["Verification and validation", "Characteristics of a testing strategy", "Who tests the software?", "When are we done testing?"]),
 ("Q5a", 8, "Different types of system testing.", ["System testing"]),
 ("Q5b", 8, "Validation testing methods.", ["Validation testing", "Alpha and beta testing"]),
 ("Q6a", 8, "Basis path testing with example.", ["Three ways to compute V(G)", "Four steps to derive test cases", "Worked example from the book: procedure average"]),
 ("Q6b", 8, "Strategic approach to software testing.", ["Verification and validation", "Characteristics of a testing strategy", "The big picture: testing spiral"]),
 ("Q7a", 8, "Test strategies for conventional software.", ["The big picture: testing spiral", "What unit testing checks", "Integration testing: big bang versus incremental", "Validation testing", "System testing"]),
 ("Q7b", 8, "Two test strategies for object-oriented software.", ["Object-oriented testing strategy", "OO test-case design"]),
 ("Q8a", 8, "Use of drivers and stubs in unit testing.", ["Unit test environment: drivers and stubs"]),
 ("Q8b", 8, "Different types of testing in control structure testing.", ["Control structure testing"]),
 ("Q9a", 8, "Differences between verification and validation.", ["Verification and validation"]),
 ("Q9b", 8, "Define debugging; explain the debugging process.", ["The debugging process", "Why debugging is difficult", "Debugging strategies", "Correcting the error", "Testing versus debugging"]),
 ("Q10a", 8, "Different test strategies for object-oriented design.", ["Object-oriented testing strategy", "OO test-case design", "Random and partition testing of a class", "Interclass testing and behaviour models"]),
 ("Q10b", 8, "Compare black-box and white-box testing.", ["Black-box and white-box views", "Black-box testing and graph-based methods"]),
],
5: [
 ("5a", 2, "Define reengineering.", ["Software reengineering process model", "Software maintenance and supportability"]),
 ("5b", 2, "Define reactive and proactive risk strategies with example.", ["Reactive versus proactive"]),
 ("5c", 2, "List the types of software risks.", ["What is a software risk? Categories"]),
 ("5d", 2, "Draw the software reengineering process model.", ["Software reengineering process model"]),
 ("5e", 2, "Define forward and reverse engineering.", ["Reverse engineering", "Restructuring and forward engineering"]),
 ("5f", 2, "Write the SQA activities of software.", ["SQA tasks", "Elements of SQA"]),
 ("5g", 2, "Measures of reliability and availability with formulae.", ["Measuring reliability"]),
 ("5h", 2, "Objectives of formal technical review.", ["FTR: objectives and the review meeting"]),
 ("5i", 2, "Define risk mitigation.", ["Mitigation, monitoring and management"]),
 ("5j", 2, "Draw the business process reengineering (BPR) model.", ["Business process reengineering model"]),
 ("Q1a", 8, "RMMM plan and risk information sheet with neat diagram.", ["The RMMM plan and risk information sheet", "Mitigation, monitoring and management"]),
 ("Q1b", 8, "Software reliability.", ["Measuring reliability"]),
 ("Q2a", 8, "SQA tasks, goals and metrics.", ["SQA tasks", "SQA goals, attributes and metrics"]),
 ("Q2b", 8, "Reverse engineering.", ["Reverse engineering"]),
 ("Q3", 16, "Risk mitigation, monitoring and management with example.", ["Mitigation, monitoring and management", "Cost of RMMM and the 80-20 rule", "The RMMM plan and risk information sheet"]),
 ("Q4a", 8, "Risk identification in detail.", ["The risk item checklist", "Is the project at serious risk? Eleven questions", "Impact assessment table"]),
 ("Q4b", 8, "Risk projection.", ["Four projection steps", "The risk table", "Risk exposure: the book's worked example"]),
 ("Q5a", 8, "Role of a software quality assurance group.", ["The role of the SQA group", "Elements of SQA"]),
 ("Q5b", 8, "SQA tasks.", ["SQA tasks"]),
 ("Q6a", 8, "Measures of availability and reliability.", ["Measuring reliability"]),
 ("Q6b", 8, "Steps of the business process engineering model with sketch.", ["Business process reengineering model"]),
 ("Q7a", 8, "Define SQA; list and explain SQA activities.", ["Elements of SQA", "SQA tasks"]),
 ("Q7b", 8, "Risk information sheet for “Delivery deadline will be tightened”.", ["Risk information sheet: “Delivery deadline will be tightened”", "The RMMM plan and risk information sheet"]),
 ("Q8", 16, "Need for formal technical reviews; planning and guidelines.", ["FTR: objectives and the review meeting", "Review guidelines", "Defect amplification model"]),
 ("Q9a", 8, "Software reengineering process model with its activities.", ["Software reengineering process model"]),
 ("Q9b", 8, "Code restructuring versus data restructuring.", ["Restructuring and forward engineering"]),
 ("Q10a", 8, "Steps of the business process engineering model with sketch.", ["Business process reengineering model"]),
 ("Q10b", 8, "SQA tasks.", ["SQA tasks"]),
],
}

def label(qid, n):
    return qid if qid[0].isdigit() and len(qid) == 2 and qid[1].isalpha() else qid

def tags_for(n):
    t = {}
    for qid, marks, text, steps in Q[n]:
        for s in steps:
            t.setdefault(s, []).append((marks, qid))
    return t

def badge(items, n):
    by = {}
    for m, q in items:
        by.setdefault(m, []).append(("2-mark " + q) if m == 2 else ("Q" + q.lstrip("Q")))
    cls = {2: "m2", 8: "m8", 16: "m16"}
    out = []
    for m in (2, 8, 16):
        if m in by:
            word = {2: "2 marks", 8: "8 marks (part of a 16-mark question)", 16: "16 marks"}[m]
            out.append(f'<span class="{cls[m]}"><b>⭐ Important for {word}:</b> ' + ", ".join(by[m]) + "</span>")
    return '<div class="qbm">' + "".join(out) + "</div>"

def apply(n, src):
    # 1. insert the new steps
    for title, body in SLIDES.get(n, {}).items():
        frag = f'<slide t="{html.escape(title, quote=False)}">\n{body.strip()}\n</slide>\n'
        anchor = AFTER[n][title]
        m = re.search(r'<slide t="' + re.escape(anchor) + r'">.*?</slide>\n?', src, re.S)
        if not m:
            raise SystemExit(f"M{n}: anchor not found: {anchor}")
        src = src[:m.end()] + frag + src[m.end():]
    # 2. placeholder for the map, before the module summary (last step)
    last = list(re.finditer(r'<slide t="[^"]*">', src))[-1]
    src = src[:last.start()] + '<slide t="Question bank map: where every question is answered">\n@@MAP@@\n</slide>\n' + src[last.start():]
    # 3. index steps
    index, c, k = {}, 0, 0
    for m in re.finditer(r'<session ([^>]*)>|<slide t="([^"]*)"', src):
        if m.group(1) is not None:
            c += 1; k = 0
        else:
            k += 1; index[html.unescape(m.group(2))] = (c, k)
    # 4. map
    rows = []
    missing = []
    for qid, marks, text, steps in Q[n]:
        for s in steps:
            if s not in index:
                missing.append((qid, s))
        where = "; ".join(f"Class {index[s][0]} · Step {index[s][1]} {s}" for s in steps if s in index)
        rows.append(f'<tr><td><b class="mk m{marks}">{marks}</b></td><td>{"Q" + qid.lstrip("Q") if not qid[0].isdigit() or len(qid) > 2 else qid}</td><td>{text}</td><td>{where}</td></tr>')
    if missing:
        raise SystemExit(f"M{n}: steps not found: {missing}")
    table = ('<p>Every question of the question bank (SE Question Bank, 22IT101001) for this module, with the steps of this board that answer it. '
             '<b class="mk m2">2</b> = 2-mark question, <b class="mk m8">8</b> = one part of a 16-mark question, <b class="mk m16">16</b> = a whole 16-mark question. '
             'A 2-mark answer is 3 to 4 lines (definition, list or small figure). Questions marked 16 or 8 need the full steps, with the figure.</p>'
             '<table><tr><th>Marks</th><th>Question</th><th>Asked</th><th>Learn it from</th></tr>' + "".join(rows) + "</table>")
    src = src.replace("@@MAP@@", table)
    # 5. badges
    tags = tags_for(n)
    tags["Question bank map: where every question is answered"] = []
    for s in tags:
        if s not in index:
            raise SystemExit(f"M{n}: tag target not found: {s}")
    def put(m):
        t = html.unescape(m.group(1))
        return m.group(0) + ("\n" + badge(tags[t], n) if tags.get(t) else "")
    src = re.sub(r'<slide t="([^"]*)">', put, src)
    return src
