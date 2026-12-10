import sys
sys.path.insert(0, "/home/claude/etude-et-revision-exercice-et-examen/ressources")
import importlib.util
spec = importlib.util.spec_from_file_location("sk", "/home/claude/etude-et-revision-exercice-et-examen/ressources/plakat-stil-sketch.py")
sk = importlib.util.module_from_spec(spec); spec.loader.exec_module(sk)
from PIL import Image
Page = sk.Page; W = sk.W; H = sk.H
YEL, BLU, GRN, ORA, PNK, LIL = sk.YEL, sk.BLU, sk.GRN, sk.ORA, sk.PNK, sk.LIL
INK, GREY = sk.INK, sk.GREY
BLUE_T, RED_T, ORA_T, GRN_T, LIL_T = sk.BLUE_T, sk.RED_T, sk.ORA_T, sk.GRN_T, sk.LIL_T
L = 140; R = W - 140; CW = R - L
FOOT = "Myokardinfarkt · CE06 · Frau Domko · * = Ergänzung, nicht aus den Folien"

def img(p, path, x, y, w, cap=None):
    im = Image.open(path).convert("RGB")
    h = int(im.height * w / im.width)
    im = im.resize((w, h))
    p.im.paste(im, (x, y))
    p.d.rectangle([x - 6, y - 6, x + w + 6, y + h + 6], outline=INK, width=4)
    y2 = y + h + 14
    if cap:
        y2 = p.para(x, y2, cap, w, 40, GREY)
    return y2

def merke(p, y, t, size=52):
    lines = p.wrap(t, size, CW - 120)
    h = len(lines) * int(size * 1.2) + 110
    p.box(L, y, CW, h, LIL_T, (247, 242, 253))
    p.pill(L + 30, y + 20, "Merke", LIL, 48)
    yy = y + 100
    for ln in lines:
        p.text(L + 50, yy, ln, size); yy += int(size * 1.2)
    return y + h + 40

def tipp(p, y, t, size=50, title="Tipp:", col=ORA_T, fill=(255, 246, 232)):
    lines = p.wrap(t, size, CW - 120)
    h = len(lines) * int(size * 1.2) + 100
    p.box(L, y, CW, h, col, fill, dashed=True)
    p.text(L + 40, y + 18, title, 54, col, True)
    yy = y + 88
    for ln in lines:
        p.text(L + 50, yy, ln, size); yy += int(size * 1.2)
    return y + h + 40

pages = []

# ---------------- Seite 1: PDF 1 ----------------
p = Page(); p.title("MYOKARDINFARKT", "PDF 1 · 1. Stunde: Das Herz verstehen")
y = 490
p.pill(L, y, "Rätselfrage der Stunde", YEL, 56, 1); y += 120
y = p.para(L, y, "Wie hängen Mundhygiene und Herzinfarkt zusammen? Auflösung kommt am Ende der Reihe.", CW, 54, arrow=True)
y = p.para(L, y, "*Mögliche Idee: Bakterien aus entzündetem Zahnfleisch kommen ins Blut, fördern Entzündung in den Gefäßwänden und damit Ablagerungen (Arteriosklerose).", CW, 46, GREY, arrow=True) + 30

p.pill(L, y, "Aufbau der Herzwand", BLU, 56, 2); y0 = y + 130
yi = img(p, "/tmp/mi/img-herzwand.png", L + 10, y0, 900, "Abb. aus PDF 1, Folie 6 (gesund.bund.de)")
x2 = L + 980; yy = y0
rows = [("Endokard", "Herzinnenhaut – innen, kleidet die Höhlen und Klappen aus*"),
        ("Myokard", "Herzmuskel – die dickste, kräftigste Schicht"),
        ("Epikard", "Herzaußenhaut – liegt außen auf dem Muskel*"),
        ("Perikard", "Herzbeutel – schützt das Herz*")]
for a, b in rows:
    p.hl(x2, yy, a, PNK, 56, True); yy += 72
    yy = p.para(x2, yy, b, R - x2, 48, arrow=True) + 22
y = max(yi, yy) + 20
p.box(L, y, CW, 330, sk.RED_T, (255, 240, 238))
p.text(L + 40, y + 20, "Aufgabe des Myokards (Folie 7)", 58, RED_T, True)
yy = y + 100
for t in ["kräftige Muskelschicht, dickste Schicht der Herzwand",
          "„der Motor des Herzens“: hier wird die Pumpleistung vollbracht"]:
    yy = p.para(L + 40, yy, t, CW - 80, 52, arrow=True) + 8
y += 370

p.pill(L, y, "Aufgabe des Herzens (Kniebeugen-Versuch)", GRN, 56, 3); y += 125
y = p.para(L, y, "Bei Kniebeugen schlägt das Herz schneller: Die Muskeln brauchen mehr Sauerstoff, also muss das Herz mehr Blut pumpen.*", CW, 50, arrow=True)
y = p.table(L, y + 10, [560, 1080, 560], [["Blut", "Weg (Video, Folie 9–10)*", "Farbe"],
    ["sauerstoffarm", "Körper → Hohlvenen → rechter Vorhof → rechte Kammer → Lungenarterie → Lunge", ("blau", BLUE_T)],
    ["sauerstoffreich", "Lunge → Lungenvenen → linker Vorhof → linke Kammer → Aorta → Körper", ("rot", RED_T)]],
    46, [None, None, None])
y = p.para(L, y + 10, "Das Herz ist eine Pumpe: Es hält den Kreislauf in Gang und versorgt jede Zelle mit Sauerstoff und Nährstoffen.*", CW, 50, arrow=True)
p.foot(FOOT, "1/5"); pages.append(p)

# ---------------- Seite 2: PDF 1 Herzkranzgefäße + PDF 2 Herz ----------------
p = Page(); p.title("HERZKRANZGEFÄSSE", "PDF 1 Folie 12 · PDF 2 Folie 4–5")
y = 490
p.pill(L, y, "Die Herzkranzgefäße (Koronararterien)", BLU, 56, 4); y += 130
y = img(p, "/tmp/mi/img-kranz.png", L + 450, y, 1300, "Abb. aus PDF 1, Folie 12 (Schwegler/Lucius, Der Mensch, Thieme 2015)") + 20
for t in ["Das Herz pumpt Blut für den ganzen Körper, aber der Herzmuskel selbst bekommt sein Blut über eigene Gefäße: die Herzkranzgefäße.*",
          "Sie entspringen direkt aus der Aorta und liegen wie ein Kranz auf dem Herzen.*"]:
    y = p.para(L, y, t, CW, 50, arrow=True) + 6
y = p.table(L, y + 20, [820, 1380], [["Gefäß", "versorgt vor allem …*"],
    ["rechte Herzkranzarterie (A. coronaria dextra)", "rechte Herzkammer, Hinterwand"],
    ["linke Herzkranzarterie (A. coronaria sinistra)", "teilt sich, versorgt die starke linke Kammer"],
    ["R. interventricularis anterior (RIVA)", "Vorderwand und Herzscheidewand – Verschluss = großer Vorderwandinfarkt"]],
    46, [BLU, BLU])
y += 20
p.pill(L, y, "Das Herz von innen", PNK, 56, 5); y += 130
yi = img(p, "/tmp/mi/img-herz.png", L + 10, y, 820, "Abb. aus PDF 2, Folie 3 (Thieme)")
x2 = L + 900; yy = y
for t in ["4 Räume: 2 Vorhöfe, 2 Kammern", "rechts: sauerstoffarmes Blut (blau)", "links: sauerstoffreiches Blut (rot)",
          "4 Klappen: Trikuspidal-, Pulmonal-, Mitral-, Aortenklappe – sie lassen das Blut nur in eine Richtung fließen*",
          "Die linke Kammer hat das dickste Myokard: Sie pumpt in den ganzen Körper.*"]:
    yy = p.para(x2, yy, t, R - x2, 48, arrow=True) + 14
y = max(yi, yy) + 20
merke(p, y, "Herzkranzgefäß zu → Herzmuskel bekommt keinen Sauerstoff → Herzinfarkt.")
p.foot(FOOT, "2/5"); pages.append(p)

# ---------------- Seite 3: PDF 2 Krankheitsbild ----------------
p = Page(); p.title("WAS PASSIERT BEIM INFARKT?", "PDF 2 · 2. Stunde: Krankheitsbild", PNK)
y = 490
p.pill(L, y, "Vom Verschluss zum Infarkt", PNK, 56, 6); y += 130
yi = img(p, "/tmp/mi/img-infarkt.png", L + 10, y, 1150, "Abb. aus PDF 2, Folie 5 (Stiftung Gesundheitswissen)")
x2 = L + 1230; yy = y
for t, c in [("Ablagerungen (Plaque) in der Gefäßwand", None), ("Plaque reißt ein*", None), ("Blutgerinnsel verstopft das Herzkranzgefäß", RED_T),
             ("Herzmuskel bekommt zu wenig Sauerstoff", None), ("Muskelgewebe stirbt ab", RED_T)]:
    yy = p.para(x2, yy, t, R - x2, 50, c or INK, bold=bool(c), arrow=True) + 14
y = max(yi, yy) + 30
p.pill(L, y, "KHK · ACS · HI – die drei Begriffe*", YEL, 56, 7); y += 125
y = p.table(L, y, [420, 1780], [["Kürzel", "Bedeutung"],
    ["KHK", "koronare Herzkrankheit: Herzkranzgefäße werden langsam eng (Arteriosklerose) → Angina pectoris bei Belastung"],
    ["ACS", "akutes Koronarsyndrom = Notfall: instabile Angina pectoris, NSTEMI oder STEMI"],
    ["HI", "Herzinfarkt (Myokardinfarkt): Gefäß verschlossen, Herzmuskel stirbt ab. *HI kann auch Herzinsuffizienz heißen – Frau Domko fragen."]],
    46, [YEL, YEL])
y = p.para(L, y + 5, "KHK (eng) → ACS (akut) → Herzinfarkt (zu) → Folge möglich: Herzinsuffizienz*", CW, 52, RED_T, True) + 30
p.pill(L, y, "Gruppenarbeit: 4 Plakate (Folie 7–8)", GRN, 56, 8); y += 125
y = p.table(L, y, [520, 1680], [["Gruppe", "Leitfragen und Kern-Antwort*"],
    ["1 Risiko + Symptome", "beeinflussbar: Rauchen, Bluthochdruck, Cholesterin, Diabetes, Bewegungsmangel, Übergewicht · nicht beeinflussbar: Alter, Geschlecht, Familie · Mann: vernichtender Brustschmerz, Ausstrahlung linker Arm · Frau: oft Luftnot, Übelkeit, Oberbauch-, Rückenschmerz"],
    ["2 Diagnostik", "12-Kanal-EKG in den ersten Minuten: STEMI = ST-Hebung, NSTEMI = keine ST-Hebung · Labor: Troponin, mehrmals im Verlauf abnehmen · Bildgebung: Herzecho, Herzkatheter"],
    ["3 Behandlung + Pflege (deine Gruppe)", "Sofort: Notruf, Oberkörper hoch, Ruhe, Vitalzeichen, EKG, Zugang, O2 nur bei SpO2 < 90 % · Eingriffe: Herzkatheter mit Stent (PCI), Bypass-OP, Lyse · Überwachung: Monitor, Rhythmus, RR, Schmerz, Einstichstelle"],
    ["4 Beratung", "Rauchstopp, gesunde Ernährung, Bewegung · Medikamente jeden Tag nehmen (z. B. ASS, Statin) · Warnzeichen kennen → sofort 112"]],
    42, [GRN, GRN])
p.foot(FOOT, "3/5"); pages.append(p)

# ---------------- Seite 4: PDF 3 Fall Frau Schneider ----------------
p = Page(); p.title("FALL FRAU SCHNEIDER", "PDF 3 · 3. Stunde: Fallarbeit", ORA)
y = 490
p.pill(L, y, "Ausgangssituation (Folie 4–6)", ORA, 56, 9); y += 125
y = p.para(L, y, "64 Jahre, 09:15 Uhr Notaufnahme, seit 35 Min.: starke Luftnot, Übelkeit, drückendes, brennendes Gefühl im Oberbauch und zwischen den Schulterblättern. Unruhig, blass, kaltschweißig.", CW, 50, arrow=True) + 10
y = p.para(L, y, "Ehemann: „Ich dachte, sie hat sich den Magen verdorben.“ Sein eigener Infarkt: klassischer Brustschmerz mit linkem Arm.", CW, 50, arrow=True) + 25
y = p.table(L, y, [700, 760, 740], [["Befund", "Wert im Fall", "Was bedeutet das?*"],
    ["Blutdruck", "170/95 mmHg", "zu hoch: Stress, Schmerz, Hypertonie"],
    ["Puls", "112/min", ("Tachykardie (> 100)", RED_T)],
    ["Atemfrequenz", "24/min", ("Tachypnoe (> 20)", RED_T)],
    ["SpO2", "89 % unter Raumluft", ("zu niedrig → O2 geben", RED_T)],
    ["Haut", "blass, feucht-kühl", "Stressreaktion, Kreislauf belastet"],
    ["EKG", "neue ST-Hebungen", ("STEMI!", RED_T)],
    ["Troponin T", "deutlich erhöht", ("Herzmuskel ist geschädigt", RED_T)]],
    44, [ORA, ORA, ORA])
y += 10
p.pill(L, y, "Risikofaktoren von Frau Schneider", YEL, 56, 10); y += 120
for t in ["Hypertonie und Hypercholesterinämie – Medikamente oft unregelmäßig genommen",
          "Diabetes mellitus Typ 2 seit 8 Jahren", "Raucherin, ca. 20 Zigaretten/Tag, wenig Bewegung",
          "Vater mit 58 Jahren am plötzlichen Herztod gestorben (familiäre Belastung)"]:
    y = p.para(L, y, t, CW, 48, arrow=True) + 4
y += 20
tipp(p, y, "Frauen haben oft keine typischen Brustschmerzen! Luftnot, Übelkeit, Oberbauch- und Rückenschmerz können ein Herzinfarkt sein. Diagnose hier: STEMI → sofort Herzkatheter.*", title="Achtung:", col=RED_T, fill=(255, 240, 238))
p.foot(FOOT, "4/5"); pages.append(p)

# ---------------- Seite 5: PDF 3 Notfallmanagement ----------------
p = Page(); p.title("NOTFALLMANAGEMENT", "PDF 3 · Folie 7–13: ABCDE · ISBAR · CRM", LIL)
y = 490
p.pill(L, y, "ABCDE-Regel (InPASS)", LIL, 56, 11); y += 125
yi = img(p, "/tmp/mi/img-abcde.png", L + 10, y, 900, "Abb. aus PDF 3, Folie 8")
x2 = L + 980; yy = y
for t in ["A Atemweg frei? Sie spricht → ja*", "B Atmung: AF 24, SpO2 89 % → O2*", "C Kreislauf: Puls 112, RR 170/95, EKG, Zugang*",
          "D Neurologie: wach, unruhig*", "E Entkleiden: Haut blass, kaltschweißig*"]:
    yy = p.para(x2, yy, t, R - x2, 46, arrow=True) + 8
y = max(yi, yy) + 25
p.pill(L, y, "ISBAR – strukturiert übergeben", BLU, 56, 12); y += 125
y = img(p, "/tmp/mi/img-isbar.png", L + 360, y, 1500, "Abb. aus PDF 3, Folie 10 (InPASS InFact 2025)") + 10
y = p.para(L, y, "*Beispiel: I Pflegeschüler Williams, ZNA. S Frau Schneider, 64, Luftnot, Oberbauchschmerz, SpO2 89 %. B Hypertonie, Diabetes, Raucherin, EKG: ST-Hebungen, Troponin erhöht. A Ich denke, das ist ein Herzinfarkt. R Bitte kommen Sie sofort.", CW, 46) + 25
p.pill(L, y, "CRM – Crew Resource Management", GRN, 56, 13); y += 120
y = p.para(L, y, "15 Handlungsprinzipien für die Kommunikation im Team: Teamarbeit verbessern, Stress reduzieren, Patientensicherheit erhöhen.", CW, 48, arrow=True) + 10
crm = ["1 Kenne deine Arbeitsumgebung", "2 Antizipiere, plane voraus", "3 Hilfe früh anfordern", "4 Führen oder gutes Teammitglied sein",
       "5 Arbeit verteilen (10-für-10)", "6 Alle Ressourcen mobilisieren", "7 Sicher kommunizieren", "8 Alle Infos nutzen",
       "9 Fixierungsfehler vermeiden", "10 Zweifeln, doppelt prüfen", "11 Merkhilfen nutzen", "12 Immer neu bewerten (10-für-10)",
       "13 Gute Teamarbeit", "14 Aufmerksamkeit lenken", "15 Prioritäten dynamisch setzen"]
cw = CW // 3
for i, t in enumerate(crm):
    c, r = i % 3, i // 3
    p.text(L + c * cw, y + r * 64, t, 44)
y += 5 * 64 + 30
merke(p, y, "Notfall: Ruhe bewahren, nach ABCDE einschätzen, Hilfe früh holen, mit ISBAR übergeben, im Team nach CRM handeln.", 50)
p.foot(FOOT, "5/5"); pages.append(p)

out = sys.argv[1]
for i, pg in enumerate(pages):
    pg.im.save(f"/tmp/mi/plakat-{i+1}.png")
pages[0].im.save(out, save_all=True, append_images=[pg.im for pg in pages[1:]], resolution=300)
print("ok")
