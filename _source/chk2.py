from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
    pg=b.new_page(viewport={"width":1280,"height":720})
    for f in("module3","case1"):
        pg.goto(f"file:///C:/Users/srspo/software-engineering/study-material/{f}.html");pg.wait_for_timeout(800)
        print(f,pg.inner_text("#top").replace("\n"," "),pg.evaluate("[...document.querySelectorAll('#top .on')].map(e=>e.title)"),pg.evaluate("document.getElementById('top').getBoundingClientRect().height"))
        pg.screenshot(path=f"C:/Users/srspo/AppData/Local/Temp/claude/s/935719117450/scratchpad/{f}.png",clip={"x":0,"y":0,"width":1280,"height":70})
    b.close()
