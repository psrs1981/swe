from playwright.sync_api import sync_playwright
base="file:///C:/Users/srspo/software-engineering/study-material/"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
    pg=b.new_page(viewport={"width":1280,"height":720})
    pg.goto(base+"module3.html");pg.wait_for_timeout(500)
    for title in ("Module 2 classes","Module 1 case studies","Module 1 classes"):
        pg.click(f'#top a[title="{title}"]');pg.wait_for_timeout(800)
        print(title,"->",pg.url.split("/")[-1],"| on:",pg.evaluate("[...document.querySelectorAll('#top .on')].map(e=>e.title).join('; ')"))
    b.close()
