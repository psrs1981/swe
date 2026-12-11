"""One-time: add the cue-card answers and picture styles to case/m1.txt."""
A = """What is software?|HR cannot learn the screening rules or maintain the system safely: nobody knows why the program behaves as it does.
What is software engineering?|Recruitment: time from application to offer. Auction: number of failed bids per day.
Why do we need software engineering?|Usually the wrong auction winner: money and trust are lost and it is hard to undo. A late mail can be sent again, though it may still cost a good candidate.
Software engineering is a layered technology|The tool finds problems, but nobody insists they are fixed. Faulty bidding still goes live.
The four layers in detail|Start at the quality focus (agree that no bid may be lost), then check the process and method for saving bids, then the tools.
Meet the two case studies|Recruitment: technical managers, HR, job seekers, interviewers. Auction: sellers, purchasers, the website owner.
What is the software process?|Activity: construction. Action: build the confirmation feature. Task: write the e-mail message template.
The five generic framework activities|Communication, when we talk to HR and learn how applications arrive.
Umbrella activities|Configuration (change) management.
The process framework|Test cases and a test report.
Process flow|Evolutionary: users' needs become clear only after they try each version. Another choice is fine with good reasons.
Identifying a task set|When a large company hires many people for many roles, with several departments and strict rules.
Process patterns|RequirementsGathering for recruitment; Prototyping for the auction.
Class activity and check|Quality assurance and configuration management (risk management is also correct).
The essence of practice|Understanding the problem: many jump straight to coding.
Questions to ask at each step|Recruitment: may one candidate apply for two posts? Auction: what if the winner does not pay?
Hooker's seven general principles|Principle 5, be open to the future.
How a project starts: SafeHome|Recruitment: HR wants to screen applications quickly and fairly. Auction: sellers want more buyers and a better price.
Software myths: management|2 people have 1 line; 8 people have 28 lines, using n(n−1)/2.
Software myths: customer|No. A new field changes little. Several currencies change prices, bid comparison, payment and records.
Software myths: practitioner|Any honest myth is right if the student links it to a case and states the reality.
Prescriptive process models|Recruitment: the procedure is already defined and ordered.
The waterfall model (classic life cycle)|They are understood well at the start and will change very little.
Waterfall: the book's diagram|Each item in the chain is a work product, passed to the next activity.
Waterfall: when it fails|Late discovery that buyers dislike bidding: the whole product depends on it.
The V-model|Pay the cut-off price for an open item: the buyer becomes owner, gets a confirmation, and the auction for it closes (closing it is an assumption to confirm).
Incremental process model|Recruitment: vacancy posting and application. Auction: registration, login and listing (bidding follows at once).
Incremental example: a word processor|Nothing can be paid for until items can be listed and won.
Prototyping|The bidding page, tried by real purchasers (or the HR dashboard, tried by HR).
Prototyping: benefits and dangers|This is only a model to learn what you need. It is not ready for real use.
The spiral model (Boehm)|The auction: it has money, timing and load risks.
Spiral: across the whole life of software|When it is replaced or no longer needed, for example when the company moves to a new platform.
Concurrent model|A change request from the customer.
A word of caution on evolutionary models|Fix the release dates, agree what each release contains, and put new wishes in the next one.
Component-based development|Successful and failed payments, correct amount, no double charge, and the security of the connection.
Formal methods and aspect-oriented development|Recruitment: application, results, offer details. Auction: login, bidding, payment.
The Unified Process (UP)|Apply: job seeker. Shortlist, schedule and publish: HR. Register: any user. List: seller. Bid and buy: purchaser.
Phases of the Unified Process|Transition.
What happens in each phase|It is the real foundation that construction builds on, not a prototype.
What is agility?|No. Agile teams plan, and re-plan often.
Agility and the cost of change|Recruitment: small increments. Auction: automated tests with continuous integration.
What is an agile process?|Recruitment: how many will apply. Auction: which payment methods users will want.
The 12 agility principles|Example: sustainable pace, so no night work before the drive. Welcome change, so accept new bidding rules.
Extreme Programming (XP)|6 stories per release.
XP planning: user stories|One good order: upload, filter, view offer. Auction: list item, place bid, buy at cut-off.
XP design, coding and testing|The rule that a bid must be higher is our assumption. The problem statement says only that the highest bidder wins.
Scrum|The product owner, with the customer's priorities.
Scrum patterns|Each student says what was done, the obstacle, and what is next. Keep it under three minutes.
Lean Software Development|Passing the short list on paper from HR to the technical team and waiting for it to come back.
Dynamic Systems Development Method (DSDM)|Recruitment: apply and short-list. Auction: list, bid, declare the winner.
Agile Modeling (AM)|To agree how an auction moves from open to closed to sold before coding it.
Agile Unified Process (AUP)|The four phases: inception, elaboration, construction, transition.
Compare the agile methods|Example: Scrum for recruitment (fixed date, clear backlog); XP for auction (frequent change, heavy testing).
The cleanroom strategy|Recruitment: eligibility check. Auction: declaring the winner.
Cleanroom process model|Test effort follows how often users really do each thing, so the failures they are likely to meet are found first.
Box structure specification|Black: payment in, ownership out. State: item status and cut-off price. Clear: if the item is open and the amount equals the price, record the sale.
Box structure refinement|Yes, if each box has a clear input, output and state: this is referential transparency.
Revision: compare the process models|Requirements will change, and users would see nothing until the end.
Which model would you choose?|Any model is acceptable if the reasons match the project's stability, risk and deadline."""
answers = dict(l.split("|", 1) for l in A.split("\n"))

STYLE = {"What is software?": "tree Software", "What is software engineering?": "tree Software engineering", "Software engineering is a layered technology": "steps",
 "What is the software process?": "tree Software process", "The five generic framework activities": "steps", "Umbrella activities": "tree Umbrella activities",
 "The process framework": "steps", "The essence of practice": "steps", "The waterfall model (classic life cycle)": "steps", "The V-model": "steps",
 "Incremental process model": "steps", "The spiral model (Boehm)": "steps", "The Unified Process (UP)": "tree Unified Process", "What happens in each phase": "steps",
 "Extreme Programming (XP)": "steps", "Scrum": "tree Scrum", "Box structure specification": "steps", "Component-based development": "tree Application",
 "Hooker's seven general principles": "tree Principles applied", "Formal methods and aspect-oriented development": "tree Specialised methods"}

out, title = [], None
for line in open("case/m1.txt", encoding="utf-8").read().split("\n"):
    if line.startswith("## "):
        title = line[3:].strip()
        out.append(line)
        if title in STYLE:
            out.append("@" + STYLE[title])
        continue
    out.append(line)
    if line.startswith("? "):
        out.append("! " + answers.pop(title))
assert not answers, list(answers)
open("case/m1.txt", "w", encoding="utf-8").write("\n".join(out))
