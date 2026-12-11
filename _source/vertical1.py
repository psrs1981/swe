"""One-time: turn the side-by-side drawings of Module 1 (src/d1.html) into vertical ones."""
import re
from vlist import rows, head, art

d = open("src/d1.html", encoding="utf-8").read()
ARTS = re.findall(r'<div class="art"><svg.*?</div>', d, re.S)
assert len(ARTS) == 24, len(ARTS)

# drawings that only repeated the boxes in the same step: their icons move into those boxes
ICONS = {0: "🧭 📏 📊", 1: "👥 🕸️ 🚨 ⏳", 2: "💬 🗺️ 📐 🏗️ 🚀", 5: "👂 🧠 ⌨️ 🔍", 6: "💎 ✂️ 🔭 🤝 🔮 ♻️ 🤔"}
for n, icons in ICONS.items():
    icons = icons.split()
    start = d.rfind("<slide ", 0, d.index(ARTS[n]))
    end = d.index("</slide>", start)
    s = d[start:end].replace(ARTS[n], "")
    main, sep, more = s.partition("<more>")
    k = re.search(r'class="(cards[^"]*|flow[^"]*)"', main).start()
    count = 0
    def put(m):
        global count
        if count >= len(icons):
            return m.group(0)
        count += 1
        return f"{m.group(1)}{icons[count-1]} "
    main = main[:k] + re.sub(r"(<div><b>|<li>(?:<b>)?)", put, main[k:])
    assert count == len(icons), (n, count)
    d = d[:start] + main + sep + more + d[end:]

NEW = {
 3: art(head("🏠 Small project: 6 tasks · light and informal"), head("🏙️ Large project: 12 tasks · deep and formal"), head("🎯 Same goal")),
 4: art(rows([("😟", "Problem", "customer needs are unclear"), ("📋", "Process pattern", "name, context, solution"), ("😃", "Proven solution", "reuse it, do not reinvent")], True)),
 7: art(rows([("🔺", "3 people = 3 communication lines", ""), ("🕸️", "8 people = 28 lines", "adding people adds many more lines")], True)),
 10: art(rows([("👍", "Benefit", "users see it early"), ("⚠️", "Danger", "rough version becomes the product")])),
 11: art(rows([("🔵", "Inner loops: explore the idea", "Concept"), ("🟢", "Middle loops: build the product", "New product"), ("🟣", "Outer loops: improve the product", "Enhancement"), ("🏁", "Ends only at retirement", "")], True)),
 13: art(rows([("📦", "Ready-made COTS components", ""), ("🧩", "Your application (architecture)", "Login, Payment, Maps, Search"), ("✅", "Less time, less cost", "")], True)),
 15: art(head("UNIFIED PROCESS (uses UML)"), rows([("🧑‍💻", "Use-case driven", "the user's view"), ("🏛️", "Architecture-centric", "a strong structure"), ("🔁", "Iterative and incremental", "release by release")])),
 16: art(head("🤸 Agility"), rows([("🔄", "Change arrives", ""), ("⚡", "Respond quickly", ""), ("📦", "Deliver working software", ""), ("🗣️", "Customer feedback", "")], True), head("🔁 then the cycle repeats from the top")),
 17: "",
 18: art(head("🧑‍💻 Driver writes code · 🧐 Partner reviews it"), rows([("🧪", "Write unit test", ""), ("⌨️", "Write code", ""), ("♻️", "Refactor", ""), ("🔗", "Integrate and test", "")], True)),
 19: art(head("⏱ 15 minutes, every day, led by the Scrum master"), rows([("✅", "What did you do?", ""), ("🚧", "Any obstacles?", ""), ("🎯", "What next?", "")])),
 20: art(head("🗑️ Seven wastes to throw away"), rows([("🧩", "Half-done work", ""), ("➕", "Extra features", ""), ("📚", "Relearning", ""), ("🤲", "Handoffs", ""), ("⏳", "Delays", ""), ("🔀", "Task switching", ""), ("🐞", "Defects", "")])),
 22: art(rows([("🧳", "Heavy models", "slow the team"), ("🎒", "Only useful models", "travel light: “just barely good”")], True)),
 23: art(head("❌ Usual way: put errors in, remove them later"), rows([("🔴", "Analyze → Design → Code → Test → Debug", "")]), head("✅ Cleanroom: keep errors out"), rows([("🟢", "Specify (boxes) → Design → Verify correctness → Use testing → Certify", "")])),
}
for n, html in NEW.items():
    assert ARTS[n] in d, n
    d = d.replace(ARTS[n], html)

# the pictures that stay (iceberg, timeline, gauge, aspects, 80/20 bars): larger lettering
for n in (8, 9, 12, 14, 21):
    big = re.sub(r'font-size="(\d+)"', lambda m: f'font-size="{max(int(m.group(1)), 23) if int(m.group(1)) < 30 else m.group(1)}"', ARTS[n])
    d = d.replace(ARTS[n], big)
open("src/d1.html", "w", encoding="utf-8").write(d)
