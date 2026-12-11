from playwright.sync_api import sync_playwright
sp="C:/Users/srspo/AppData/Local/Temp/claude/s/935719117450/scratchpad/"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
    pg=b.new_page(viewport={"width":1400,"height":900})
    pg.goto("file:///C:/Users/srspo/software-engineering/study-material/case4.html");pg.wait_for_timeout(800)
    pg.evaluate("read()");pg.wait_for_timeout(500)
    els=pg.query_selector_all(".art svg")
    print(len(els))
    for i,e in enumerate(els): e.screenshot(path=f"{sp}d{i}.png")
    b.close()
