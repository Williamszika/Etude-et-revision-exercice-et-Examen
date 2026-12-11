import sys,pathlib
from playwright.sync_api import sync_playwright
src,out=sys.argv[1],sys.argv[2]
u=pathlib.Path(src).resolve().as_uri()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1123,'height':1587},device_scale_factor=2)
    pg.goto(u); pg.wait_for_timeout(900)
    # height of first page = position of first page-break element
    h=pg.evaluate("(()=>{const e=[...document.querySelectorAll('div')].find(d=>d.style.breakBefore=='page');return e?e.offsetTop:document.documentElement.scrollHeight})()")
    print('page1 height px',h,'(max 1587)')
    pg.screenshot(path=out+'.png',clip={'x':0,'y':0,'width':1123,'height':1587})
    pg.pdf(path=out+'.pdf',format='A3',print_background=True)
    b.close()
