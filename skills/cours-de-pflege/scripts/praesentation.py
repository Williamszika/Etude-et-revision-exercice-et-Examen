#!/usr/bin/env python3
"""PowerPoint modifiable a partir d'un folien.json, avec controle et images PNG.
  python3 praesentation.py beispiel > folien.json      modele a remplir
  python3 praesentation.py folien.json Nom.pptx
Les images sont cherchees a cote du folien.json. Code retour 1 s'il reste un probleme."""
import json, pathlib, re, shutil, subprocess, sys, tempfile
S = {'klinik-blau': ('FFFFFF','1F3864','262626','2E75B6','Calibri Light','Calibri'), 'salbei': ('F7F7F2','3F6B5A','404040','8FB39F','Georgia','Calibri'),
     'schlicht': ('FFFFFF','262626','404040','C0392B','Arial','Arial'), 'warm': ('FBF7F0','5B4636','3A3A3A','D9822B','Cambria','Calibri'),
     'dunkel': ('1E2A38','FFFFFF','E6E6E6','4FC3F7','Segoe UI','Segoe UI')}
BSP = {"stil": "klinik-blau", "name": "Williams", "kurs": "KURS", "datum": "DATUM", "quellen": ["Kursunterlagen Frau/Herr …, CE …, S. …"], "folien": [
 {"typ": "titel", "titel": "THEMA", "notizen": "Guten Morgen. Ich heiße Williams und spreche heute über …"},
 {"typ": "punkte", "titel": "Gliederung", "punkte": ["Definition", "Ursachen", "Pflege"], "notizen": "Zuerst erkläre ich …, danach …, zum Schluss …"},
 {"typ": "bild", "titel": "Lage", "bild": "bild.png", "namen": "Schilddrüse – Glandula thyroidea", "quelle": "Kursunterlagen, S. X", "punkte": ["liegt vor der Luftröhre"], "notizen": "Auf dem Bild sieht man …"},
 {"typ": "vergleich", "titel": "Vergleich", "spalten": ["", "A", "B"], "zeilen": [["Puls", "…", "…"]], "notizen": "Der wichtigste Unterschied ist …"},
 {"typ": "schluss", "titel": "Fragen?", "notizen": "Vielen Dank. Haben Sie Fragen?"}]}

def main():
    if sys.argv[1:] == ['beispiel']: print(json.dumps(BSP, ensure_ascii=False, indent=1)); return
    if len(sys.argv) != 3: sys.exit(__doc__)
    from pptx import Presentation
    from pptx.dml.color import RGBColor
    from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
    from pptx.opc.constants import RELATIONSHIP_TYPE as RT
    from pptx.util import Inches as I, Pt
    from PIL import Image
    src = pathlib.Path(sys.argv[1]).resolve(); out = pathlib.Path(sys.argv[2]).resolve(); d = json.loads(src.read_text(encoding='utf-8'))
    if d.get('stil') not in S: sys.exit('stil : ' + ', '.join(S))
    bg, ct, cx, ca, ft, fx = S[d['stil']]; C = RGBColor.from_string
    p = Presentation(); p.slide_width, p.slide_height = I(13.333), I(7.5); m = p.slide_master
    # polices dans le theme : modifiables d'un clic dans PowerPoint
    th = m.part.part_related_by(RT.THEME); b = th.blob.decode('utf-8')
    for tag, f in (('majorFont', ft), ('minorFont', fx)): b = re.sub(rf'(<a:{tag}>\s*<a:latin typeface=")[^"]*', rf'\g<1>{f}', b)
    b = re.sub(r'(<a:accent1>\s*<a:srgbClr val=")[0-9A-Fa-f]{6}', rf'\g<1>{ca}', b); th._blob = b.encode('utf-8')
    m.background.fill.solid(); m.background.fill.fore_color.rgb = C(bg)
    def box(s, l, t, w, h): s.left, s.top, s.width, s.height = I(l), I(t), I(w), I(h)
    L = p.slide_layouts; POS = {0: {0: (.9, 2.3, 11.5, 1.5), 1: (.9, 4, 11.5, 1.2)}, 1: {0: (.7, .45, 11.9, 1), 1: (.7, 1.7, 11.9, 4.9)},
        3: {0: (.7, .45, 11.9, 1), 1: (.7, 1.7, 4.9, 4.9), 2: (5.9, 1.7, 6.7, 4.3)}, 5: {0: (.7, .45, 11.9, 1)}}
    for i, q in POS.items():
        for ph in L[i].placeholders:
            k = ph.placeholder_format.idx
            if k in q: box(ph, *q[k])
    for ph in list(m.placeholders) + [x for i in POS for x in L[i].placeholders]:
        if ph.placeholder_format.idx in (10, 11, 12) or ph.placeholder_format.type in (13, 15, 16): ph._element.getparent().remove(ph._element)
    def fmt(tf, size, col, bold=None, left=True):
        for a in tf.paragraphs:
            if left: a.alignment = PP_ALIGN.LEFT
            a.font.size = Pt(size); a.font.color.rgb = C(col)
            if bold is not None: a.font.bold = bold
    pb, bq = [], []
    F = list(d['folien']); qi = len(F) - (1 if F and F[-1]['typ'] == 'schluss' else 0); F.insert(qi, {'typ': '_q', 'titel': 'Quellen und Bildquellen', 'notizen': '-'})
    for n, f in enumerate(F, 1):
        t = f['typ']; say = lambda x: pb.append(f'Folie {n} « {f["titel"]} » : {x}')
        if t not in ('titel', 'punkte', 'bild', 'vergleich', 'schluss', '_q'): sys.exit(f'type inconnu : {t}')
        s = p.slides.add_slide(L[{'titel': 0, 'schluss': 0, 'bild': 3, 'vergleich': 5}.get(t, 1)]); T = s.shapes.title; T.text = f['titel']
        T.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE; fmt(T.text_frame, 44 if t in ('titel', 'schluss') else 34, ct)
        if len(f['titel']) > 55: say('titre trop long')
        P = f.get('punkte', [])
        if t == '_q': P = d.get('quellen', []) + bq
        if t in ('titel', 'schluss'):
            sub = s.placeholders[1]; sub.text = ' · '.join(x for x in (d.get('name'), d.get('kurs'), d.get('datum')) if x) if t == 'titel' else ''
            if sub.text_frame.text: fmt(sub.text_frame, 22, cx)
            else: sub._element.getparent().remove(sub._element)
        elif t in ('punkte', 'bild', '_q'):
            k = s.placeholders[1]
            if P:
                k.text = '\n'.join(P); fmt(k.text_frame, 15 if t == '_q' else 24, cx)
                for a in k.text_frame.paragraphs: a.space_after = Pt(5 if t == '_q' else 12)
            else: k._element.getparent().remove(k._element)
            if t != '_q':
                if len(P) > 5: say(f'{len(P)} puces (5 au plus)')
                for x in P:
                    if len(x.split()) > 8: say(f'puce trop longue ({len(x.split())} mots) : {x[:40]}')
        if t == 'bild':
            h = s.placeholders[2]; z = src.parent / f.get('bild', '')
            if z.is_file():
                w0, h0 = Image.open(z).size; q = min(6.7 / w0, 4.3 / h0); w, hh = w0 * q, h0 * q
                h._element.getparent().remove(h._element); pic = s.shapes.add_picture(str(z), I(5.9 + (6.7 - w) / 2), I(1.7 + (4.3 - hh) / 2), I(w), I(hh))
                pic._element.nvPicPr.cNvPr.set('descr', f.get('namen') or f['titel'])
                if w0 < 700: say(f'image petite ({w0} px), peut etre floue')
            else: h.text = 'Bild einfügen: ' + f.get('suche', f['titel']); fmt(h.text_frame, 18, cx); say('image introuvable, cadre « Bild einfügen » laisse')
            if not f.get('quelle'): say('image sans source')
            if not re.search(r'\S [–-] \S', f.get('namen', '')): say('image sans noms allemand – latin (champ namen)')
            c = s.shapes.add_textbox(I(5.9), I(6.1), I(6.7), I(.8)); c.text_frame.word_wrap = True
            c.text_frame.text = f.get('namen', '') + '\nQuelle: ' + f.get('quelle', '?'); fmt(c.text_frame, 12, cx)
            bq.append(f"Bild Folie {n}: {f.get('quelle', '?')}")
        if t == 'vergleich':
            R = [f['spalten']] + f['zeilen']; nc = len(f['spalten'])
            if any(len(r) != nc for r in R): sys.exit(f'Folie {n} : nombre de colonnes different')
            if len(R) > 7: say(f'{len(R)} lignes, tableau trop long')
            g = s.shapes.add_table(len(R), nc, I(.7), I(1.8), I(11.9), I(.6 * len(R))).table
            for i, r in enumerate(R):
                for j, x in enumerate(r):
                    c = g.cell(i, j); c.text = str(x); c.fill.solid(); c.fill.fore_color.rgb = C(ca if i == 0 else bg); c.vertical_anchor = MSO_ANCHOR.MIDDLE
                    fmt(c.text_frame, 18, 'FFFFFF' if i == 0 and d['stil'] not in ('salbei', 'dunkel') else ('1E2A38' if i == 0 else cx), i == 0 or j == 0)
        if n > 1:
            c = s.shapes.add_textbox(I(12.2), I(6.95), I(.7), I(.35)); c.text_frame.text = str(n); fmt(c.text_frame, 11, cx, left=False); c.text_frame.paragraphs[0].alignment = PP_ALIGN.RIGHT
        no = f.get('notizen', '').strip(); s.notes_slide.notes_text_frame.text = '' if no == '-' else no; w = len(no.split())
        if not no: say('pas de notes (Sprechtext)')
        elif t in ('punkte', 'bild', 'vergleich') and f['titel'] != 'Gliederung' and w < 40: say(f'Sprechtext court ({w} mots, viser 90 a 130)')
    if not d.get('quellen'): pb.append('aucune source (quellen)')
    p.save(str(out)); print(out.name, len(F), 'Folien')
    with tempfile.TemporaryDirectory() as t:
        r = subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', t, str(out)], capture_output=True, text=True) if shutil.which('soffice') else None
        q = pathlib.Path(t) / (out.stem + '.pdf')
        if q.exists() and shutil.which('pdftoppm'): subprocess.run(['pdftoppm', '-r', '60', '-png', str(q), str(out.with_suffix('')) + '-Folie'], check=True); print('Images de controle :', out.stem + '-Folie-*.png')
        else: pb.append('rendu PNG impossible : regarder le fichier autrement')
    print('OK' if not pb else 'A CORRIGER'); [print('   -', x) for x in pb]; sys.exit(bool(pb))
main()
