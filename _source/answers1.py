# Definition-type quiz and 2-mark answers use the verified textbook wording from defs1.py
import re, html
src = open("defs1.py", encoding="utf-8").read()
ns = {}; exec(src.split("bad = [")[0], ns)
q = {t: v for rows in ns["D"].values() for t, v in rows}
def t(k): return "“" + ("…" if q[k][0].islower() else "") + html.escape(q[k], quote=False) + f'” <small class="pg">Textbook p. {ns["page_of"](q[k])}</small>'
A = {
 "Define software engineering.": t("Software engineering"),
 "What is a process pattern?": t("Process pattern"),
 "What is project velocity?": t("Project velocity"),
 "What is a sprint?": "Sprints " + t("Sprints"),
 "What is refactoring?": t("Refactoring"),
 "What are umbrella activities? Give three.": t("Umbrella activities") + "<br>Examples: risk management, software quality assurance, software configuration management.",
}
s = open("src/d1.html", encoding="utf-8").read(); done = []
for ques, ans in A.items():
    s, n = re.subn(r"(<details><summary>(?:\d\. )?" + re.escape(ques) + r"</summary>).*?(</details>)", lambda m: m.group(1) + ans + m.group(2), s, flags=re.S)
    done.append((ques, n))
open("src/d1.html", "w", encoding="utf-8").write(s)
print(done)
