from playwright.sync_api import sync_playwright
import pathlib
u=pathlib.Path('plakat.html').resolve().as_uri()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1123,'height':1587},device_scale_factor=2)
    pg.goto(u); pg.wait_for_timeout(800)
    h=pg.evaluate("document.documentElement.scrollHeight"); print('height px',h,'(A3=1587)')
    pg.screenshot(path='Plakat-Schilddruese.png',full_page=False)
    pg.pdf(path='Plakat-Schilddruese.pdf',format='A3',print_background=True)
    b.close()
