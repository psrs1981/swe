# Explains the labels of Figures 1.1 and 1.2, quoting textbook pp. 5-6 (verified before writing).
import re, pymupdf
b = pymupdf.open("../26338727.pdf")
def norm(t): return re.sub(r"[^a-z0-9]", "", t.replace("\ufb01", "fi").replace("\ufb02", "fl").lower())
book = norm("".join(x["text"] for i in (35, 36) for bl in b[i].get_text("dict")["blocks"] if bl["type"] == 0 for l in bl["lines"] for x in l["spans"] if x["size"] >= 8.3 and x["font"].startswith("Impressum")))
Q = {
 "infant": "hardware exhibits relatively high failure rates early in its life (these failures are often attributable to design or manufacturing defects)",
 "steady": "defects are corrected and the failure rate drops to a steady-state level (hopefully, quite low) for some period of time.",
 "wear": "the failure rate rises again as hardware components suffer from the cumulative effects of dust, vibration, abuse, temperature extremes, and many other environmental maladies. Stated simply, the hardware begins to wear out.",
 "bath": "The relationship, often called the \u201cbathtub curve,\u201d",
 "nowear": "Software is not susceptible to the environmental maladies that cause hardware to wear out.",
 "det": "As changes are made, it is likely that errors will be introduced, causing the failure rate curve to spike",
 "rise": "Slowly, the minimum failure rate level begins to rise\u2014the software is deteriorating due to change.",
 "spare": "There are no software spare parts.",
}
bad = [k for k, v in Q.items() if norm(v) not in book]
assert not bad, bad
q = lambda k: f"\u201c\u2026{Q[k]}\u201d"
hard = f'''<h3>Words in Figure 1.1: what do they mean?</h3>
<table><tr><th style="width:24%">Term</th><th>Textbook explanation <small>(pp. 5\u20136)</small></th><th style="width:25%">Simple example</th></tr>
<tr><td>\u201cInfant mortality\u201d</td><td>{q("infant")}</td><td>A new mobile phone that stops working in the first week because of a factory fault.</td></tr>
<tr><td>Steady state (flat part)</td><td>{q("steady")}</td><td>The repaired or replaced phone then works well for a long time.</td></tr>
<tr><td>\u201cWear out\u201d</td><td>{q("wear")}</td><td>After some years the battery swells and the buttons stop responding.</td></tr>
<tr><td>\u201cBathtub curve\u201d</td><td>The book\u2019s name for this shape: high, then low, then high again, like the side view of a bathtub.</td><td></td></tr></table>
<p class="mut">\u201cInfant mortality\u201d is borrowed from the idea of babies being most at risk soon after birth: a new product is most likely to fail early.</p>'''
soft = f'''<h3>Software: does not wear out, but deteriorates</h3>
<table><tr><th style="width:24%">Term</th><th>Textbook explanation <small>(p. 6)</small></th></tr>
<tr><td>No wear out</td><td>\u201c{Q["nowear"]}\u201d</td></tr>
<tr><td>Spikes (side effects)</td><td>{q("det")}\u201d</td></tr>
<tr><td>Deterioration</td><td>\u201c{Q["rise"]}\u201d</td></tr>
<tr><td>No spare parts</td><td>\u201c{Q["spare"]}\u201d A failure points to an error in design or coding, so it must be corrected, not replaced.</td></tr></table>'''.replace("\u201d\u201d", "\u201d")

P = "src/d1.html"; s = open(P, encoding="utf-8").read()
if "Words in Figure 1.1" not in s:
    s = s.replace("{{fig:1.2|", hard + "\n{{fig:1.2|", 1)
    a = s.index("{{fig:1.2|"); z = s.index("}}", a) + 2
    s = s[:z] + "\n" + soft + s[z:]
    open(P, "w", encoding="utf-8").write(s)
print("added")
