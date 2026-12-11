# usage: python check.py N outdir  -> renders every card of module N into contact sheets
import re, sys, subprocess
from PIL import Image
n, out = int(sys.argv[1]), sys.argv[2]
p = open(f"../study-material/module{n}.html", encoding="utf-8").read()
cards = re.findall(r'<article class="card".*?</article>', p, re.S)
which = [i for i in range(len(cards)) if 'class="art"' in cards[i] or "<figure" in cards[i] or "<img" in cards[i]]
if len(sys.argv) > 3:
    which = [int(x) for x in sys.argv[3].split(",")]
edge = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
head = '<meta charset="utf-8"><base href="file:///C:/Users/srspo/software-engineering/study-material/"><link rel="stylesheet" href="board.css"><body class="read" style="--c:#4f46e5">'
body = "".join(f'<div style="break-inside:avoid;display:inline-block;width:100%">{cards[i]}</div>' for i in which)
open(out + "/all.html", "w", encoding="utf-8").write(head + '<div style="column-count:4;column-gap:20px;width:4400px;zoom:1">' + body + "</div>")
subprocess.run([edge, "--headless=new", "--disable-gpu", "--allow-file-access-from-files", f"--user-data-dir={out}/edge",
                "--window-size=4440,9000", "--virtual-time-budget=8000", f"--screenshot={out}/all.png", f"file:///{out}/all.html"], capture_output=True)
im = Image.open(out + "/all.png").convert("RGB")
im.resize((im.width * 2 // 5, im.height * 2 // 5)).save(out + "/sheet.png")
print(len(which), "cards")
