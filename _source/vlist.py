"""Illustrations as one vertical column of large rows (readable on small monitors)."""
from art1_lib import C

NOTE = '<span class="vn">Illustration drawn for this course (not a textbook figure)</span>'

def rows(items, arrows=False):
    li = "".join(
        f'<li style="--k:{C[i % 8]}"><i>{ic}</i><div><b>{t}</b>{f"<span>{s}</span>" if s else ""}</div></li>'
        for i, (ic, t, s) in enumerate(items))
    return f'<ul class="vl{" arrows" if arrows else ""}">{li}</ul>'

def head(text):
    return f'<p class="vh">{text}</p>'

def art(*parts):
    return f'<div class="art">{"".join(parts)}{NOTE}</div>'
