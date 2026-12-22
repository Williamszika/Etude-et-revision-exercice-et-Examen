#!/usr/bin/env python3
"""Plakat A3 : HTML -> controle -> un seul PDF leger + apercus PNG.
Nouveau :  python3 plakat.py neu <dossier>              copie plakat.css, polices et p1.html
Rendre  :  python3 plakat.py <dossier> <Nom-du-PDF> [p1 p2 ...]
Controles : hauteur, debordement, image absente ou sans legende, texte renverse, texte a remplacer.
Une image qui est un schema de texte (ABCDE, ISBAR) : ajouter data-schema dans <img>, elle n'a pas besoin de noms latins.
Code retour 1 s'il reste un probleme (le PDF est quand meme produit pour le regarder)."""
import io, pathlib, re, shutil, sys, tempfile
KIT = pathlib.Path(__file__).resolve().parent.parent / 'assets' / 'plakat'
W, H = 1123, 1587

def kit(d):
    d.mkdir(parents=True, exist_ok=True)
    if not (d / 'plakat.css').exists(): shutil.copy(KIT / 'plakat.css', d)
    shutil.copytree(KIT / 'fonts', d / 'fonts', dirs_exist_ok=True)

JS = """() => {const o=[];
 for(const e of document.querySelectorAll('body *')){const r=e.getBoundingClientRect();
  if(r.width && (r.right>1124||r.left<-1)) o.push('sort de la page : '+(e.className||e.tagName)+' '+e.textContent.trim().slice(0,30));
  const t=getComputedStyle(e).transform; if(t.startsWith('matrix(-1')) o.push('texte a l\\'envers : '+e.textContent.trim().slice(0,30));}
 for(const i of document.images){const n=i.getAttribute('src').replace('.klein.jpg','').slice(0,50); if(!i.naturalWidth) o.push('image absente : '+n);
  const s=i.closest('section,.bild,figure')||i.parentElement; if(!s.querySelector('.leg') && !i.hasAttribute('data-schema')) o.push('image sans noms allemand + latin : '+n);}
 return {h:document.documentElement.scrollHeight, o:[...new Set(o)].slice(0,12)}}"""

def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    if sys.argv[1] == 'neu':
        d = pathlib.Path(sys.argv[2]); kit(d)
        if not (d / 'p1.html').exists(): shutil.copy(KIT / 'vorlage.html', d / 'p1.html')
        print('Pret :', d / 'p1.html'); return
    from PIL import Image
    from playwright.sync_api import sync_playwright
    from pypdf import PdfReader, PdfWriter
    d = pathlib.Path(sys.argv[1]).resolve(); name = sys.argv[2].removesuffix('.pdf'); kit(d)
    num = lambda p: [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', p.stem)]
    pages = [d / f'{n}.html' for n in sys.argv[3:]] or sorted(d.glob('p*.html'), key=num)
    if not pages: sys.exit('Aucune page p*.html')
    bad = 0; out = PdfWriter()
    with tempfile.TemporaryDirectory() as t, sync_playwright() as pw:
        t = pathlib.Path(t) / 'w'; shutil.copytree(d, t, ignore=shutil.ignore_patterns('*.pdf', 'node_modules'))
        b = pw.chromium.launch()
        for p in pages:
            html = p.read_text(encoding='utf-8')
            for src in set(re.findall(r'<img[^>]+src="([^":]+)"', html)):
                f = t / src
                if f.exists() and f.suffix.lower() in ('.png', '.jpg', '.jpeg') and f.stat().st_size > 300_000:
                    im = Image.open(f)
                    if im.mode in ('RGBA', 'LA', 'P'):
                        im = im.convert('RGBA'); bg = Image.new('RGB', im.size, 'white'); bg.paste(im, mask=im.split()[3]); im = bg
                    im = im.convert('RGB'); im.thumbnail((1400, 1400)); j = f.with_name(f.name + '.klein.jpg'); im.save(j, quality=85)
                    html = html.replace(f'src="{src}"', f'src="{src}.klein.jpg"')
            q = t / p.name; q.write_text(html, encoding='utf-8')
            pg = b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=1.5)
            pg.goto(q.as_uri()); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
            r = pg.evaluate(JS); pb = r['o']
            if r['h'] > H: pb.insert(0, f"trop haut de {r['h'] - H} px : raccourcir le bloc le plus haut de la rangee")
            body = re.sub(r'<!--.*?-->', '', html, flags=re.S)
            v = re.findall(r'BLOCKTITEL|TITEL IN VERSALIEN|BILD\.png|LEHRKRAFT|\bLATEIN\*|DATUM|1/N', body)
            if v: pb.append('texte du modele a remplacer : ' + ', '.join(sorted(set(v))))
            pg.screenshot(path=str(d / f'{p.stem}.png'), full_page=True)
            pdf = PdfReader(io.BytesIO(pg.pdf(format='A3', print_background=True)))
            if len(pdf.pages) != 1: pb.append(f'{len(pdf.pages)} pages dans le PDF au lieu de 1')
            for x in pdf.pages: out.add_page(x)
            print(('OK  ' if not pb else 'A CORRIGER ') + p.name, f"hauteur {r['h']}/{H}"); [print('   -', x) for x in pb]
            bad += bool(pb); pg.close()
        b.close()
    f = d / f'{name}.pdf'; out.write(str(f)); print(f, f'{f.stat().st_size / 1e6:.1f} Mo')
    sys.exit(1 if bad else 0)
main()
