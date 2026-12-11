import sys,pathlib
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for name in sys.argv[1:]:
        pg=b.new_page(viewport={'width':1123,'height':1587},device_scale_factor=1.5)
        pg.goto(pathlib.Path(name+'.html').resolve().as_uri()); pg.wait_for_timeout(800)
        h=pg.evaluate("document.documentElement.scrollHeight")
        print(name,'height',h,'(max 1587)')
        pg.screenshot(path=name+'.png',full_page=True)
        pg.pdf(path=name+'.pdf',format='A3',print_background=True)
    b.close()
