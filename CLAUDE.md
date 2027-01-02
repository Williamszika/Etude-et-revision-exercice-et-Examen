# Arbeitsanweisungen für dieses Repo

Nutzerin: französischsprachige Pflegeauszubildende, 2. Lehrjahr, generalistische
Ausbildung, NRW. Erklärungen auf Französisch, Fachinhalte und Beispiele auf Deutsch.

**Grundregel für alles in diesem Repo:** nichts erfinden. Keine Paragraphen, Normen,
Zahlen oder Quellen nennen, die nicht in ihren eigenen Unterlagen (PDFs im Repo) stehen.

**JOURNAL — seit 02.12.2026, gilt für jedes Gespräch:** Alles, was Williams und Claude zusammen tun, wird in `journal/` festgehalten — Tag, Datum, Uhrzeit (Europe/Berlin), Thema, Ergebnis, Offenes. Prüfungen zusätzlich in `journal/examens.md`, Stundenpläne in `journal/emplois-du-temps.md`. Am Ende jedes Austauschs committen und pushen. Regeln: `journal/README.md`.

**AUFNAHMEN AUS DEM UNTERRICHT — seit 10.12.2026:** Schickt sie eine Aufnahme/Transkript der Lehrkraft (*„Wenn ich eine Aufnahme mache, du benutzt, was die Lehrerin sagt, damit du mir gut erklären kannst, und auch eine gute Zusammenfassung mit allen Punkten“*): 1. Aussagen der Lehrkraft als Hauptquelle nehmen (Transkriptfehler korrigieren und benennen), 2. einfach erklären (B1, FR-Hilfen), 3. Mitschrift in `schulung-*/mitschrift-*-DATUM.md` laufend ergänzen, 4. am Ende des Themas eine vollständige Zusammenfassung mit **allen** Punkten im Plakat-Stil (`ressources/plakat-stil.md`), Ergänzungen mit *.

**SKILL cours-de-pflege — seit 11.12.2026:** Für jede Arbeit an ihren Pflege-Kursen (PDFs, Plakate, Präsentationen, Aufnahmen, Klausuren, Prüfungen) immer den Skill `cours-de-pflege` benutzen und nach `skills/cours-de-pflege/` (journal, HISTORIQUE, apprentissages) protokollieren.

**PESR-FORMAT — seit 07.12.2026, für jedes Pflegeproblem in Übungen, Fällen und Planungen:** P · E · S · R als Punkte, dann EIN Satz „[P] …, weil [E] … Das zeigt sich daran, dass [S] … Er/Sie kann [R] …“, dann Ziel; potenziell = keine Symptome, sondern Risikofaktoren. Details: `ressources/pesr-format.md`.

---

## Deutsch täglich — Neustart am 16.10.2026: das B1-Programm zweimal, sechs Tage die Woche, bis 20.05.2027

Diese Anweisung gilt **immer** und hat Vorrang vor älteren Routine-Texten.

### ★★★ NEUSTART AM 27.12.2026 — gewinnt gegen alle Datums- und Lektionsangaben weiter unten

Ihr Wunsch am 27.12.2026 (Sprachanruf): *„J'aimerais qu'on reprenne tout à zéro. Tout ce qui était passé, tu
supprimes tout."* Auf Nachfrage gewählt: **nur Deutsch täglich löschen** (Pflege-Material unangetastet) und
**gleicher Plan**. Dann präzisiert: *„on reprend à partir de demain lundi … sur le même lien"* →
**Lektion 1 = Montag 28.12.2026** (heute, Sonntag 27.12., ist noch nichts), **derselbe Artifact-Link** (keine
neue URL). Lektion-1-Inhalt schreibt die Morgenroutine (ihr Wunsch: *„la routine du matin le génère demain"*).

| | |
|---|---|
| Gelöscht | die **18 Lektionen** 16.10.–06.12.2026 aus `lektionen/` (Git-Historie, nicht zurückholen ohne ihre Bitte). Pflege-Material unberührt. |
| Lektion 1 | **Montag 28.12.2026** (27.12. = VORHER, nichts) |
| Takt | **jeder zweite Tag** ab Lektion 1 (kein Mo–Sa-Vorlauf mehr): 28.12. L1 · 29.12. Übungstag · 30.12. L2 · … |
| Pausen | **`pausen.json` geleert** — alle früheren Pausen hinfällig |
| Programm | unverändert **99 Lektionen**, B1 einmal (29 Blöcke × 3), Kurse B1.1 (L1–45) / B1.2 · Wochenende = Prüfung (09.12-Regel gilt weiter) |
| Ende | **L99 = Montag 12.07.2027** (aus `heute.py --plan`) |

Gerechnet wird weiter **nur** in `heute.py`: jetzt **`START = 2026-12-28`**, **`WECHSEL = 2026-12-26`** (vor
START, damit ab Lektion 1 der Zwei-Tage-Takt gilt, ohne Mo–Sa-Vorlauf). Geprüft: 28.12. = LEKTIONSTAG L1,
30.12. = L2. **Alle Datums-, `START`- und Lektionsangaben weiter unten (16.10.2026, WECHSEL 23.10., die
Pausen- und Kurs-Datumstabellen) sind damit für die Zeitrechnung überholt** — die Inhaltsregeln der Lektionen
(Blöcke, B1, nichts erfinden, Wochenend-Prüfung) gelten unverändert. `b1.html`/`einstufungen.json` tragen die
alten Daten noch; bei nächster Gelegenheit nachziehen.

### ★★★ SEIT 02.01.2027: nur der SONNTAG ist Prüfungstag — gewinnt gegen „Sa + So = Prüfung"

Ihr Wunsch am 02.01.2027: *„on fait l'examen que le dimanche, les autres jours on fait comme d'habitude."*
Also: **Sonntag = Prüfungstag** (die ganze Wochenprüfung, Teil 1 + 2), **keine Lektion**. Die übrigen Tage
laufen **wie gewohnt** weiter — eine Lektion **jeden zweiten Tag** (Lektion · Übungstag · Lektion …), der
Samstag ist ein ganz normaler Tag in diesem Takt.

`heute.py`: neu **`ist_pruefungstag(d)` = Sonntag**; `ist_lektionstag` schließt den Sonntag aus und zählt den
Zwei-Tage-Takt **über die Nicht-Sonntage** (`_lernindex`), `probe_am` → immer False. Der `status` kennt die
neue Art **`PRUEFUNGSTAG`**. Das Template rechnet identisch (`istPruefungstag`/`istLektionsTag`), `baueTage`
macht aus jedem Sonntag einen `typ:'pruefung'`-Tag mit eigener Seite (`renderPruefungSeite`, 📝-Reiter). Weil
rund ein Tag pro Woche aus dem Lektionstakt fällt, **endet L99 jetzt am 13.08.2027** (statt 12.07.). Geprüft:
02.01. Übungstag · 03.01. PRÜFUNG · 04.01. L4 · 11.01. L7. JS `node --check` sauber, Seite lädt ohne Fehler.
**Die Sa-+-So-Teilung der 09.12-Regel unten ist damit überholt** — die Prüfung ist **ein Tag, der Sonntag**;
Inhalt, Format (alle Teile) und „von ihr ausgelöst" bleiben wie im 09.12-Abschnitt.

### ★★★ SEIT 09.12.2026: Wochenende = Prüfung — gewinnt gegen die „Probeprüfung jeden zweiten Samstag“

Ihr Wunsch am 09.12.2026: *„les samedis et les dimanches soient pour les examens. Examen 1, partie 1,
samedi, examen partie 2, dimanche … dimanche nuit, on puisse me noter … ça va composer tout ce qu'on a
appris pendant la semaine, du lundi au vendredi … comme à l'examen niveau B1 qu'on fait en classe ou bien
le niveau B2.“*

| | |
|---|---|
| Lern­tage | **Montag–Freitag** — die normalen Lektionen (unverändert, derselbe Inhalt und Takt) |
| **Samstag** | **Prüfung Teil 1** |
| **Sonntag** | **Prüfung Teil 2** |
| Uhrzeit | **ab ~22:00**, bei Spätdienst auch später (22:30/23:00) — sie sagt es dazu |
| Inhalt | **alles aus der laufenden Woche (Mo–Fr)** — Wortschatz, Grammatik, Lesen, Hören, Schreiben, Sprechen |
| Format | **wie ihre echte B1/B2-Prüfung**: vollständig, alle Teile (Lesen · Hören · Sprachbausteine · Schreiben · Sprechen), echtes Format/Punkte wie im `probe`-/telc-Block oben |
| Korrektur | **Sonntag nachts** — Inhalt **und** Sprache (die 7 Baustellen), mit Note |

**Sie löst jede Prüfung selbst aus.** *„je te le dirai alors que je serai prêt … à partir du vendredi ou
bien le jeudi, je pourrais te dire l'examen du samedi, dimanche.“* Also: **Donnerstag/Freitag** sagt sie
Bescheid, ob und wann das Wochenende geprüft wird (nach ihrem Dienstplan), dann wird die Prüfung **für
dieses Wochenende** gebaut und positioniert. **Kein fester Termin, keine automatische Routine dafür** — nur
auf ihr Signal. Erst dann die Prüfung schreiben (Teil 1 + Teil 2), nicht auf Vorrat.

**Das ersetzt für das Wochenende die alte Regel „Probeprüfung jeden zweiten Samstag“.** Die Mechanik des
`probe`-Blocks und das telc-Format bleiben die Quelle; neu ist nur: **jedes** Wochenende, **auf zwei Tage
geteilt**, über den **ganzen Wochenstoff**, von ihr ausgelöst. Nimmt Wirkung **nach der Pause** (Reprise
29.12.2026) — das erste Mal, wenn sie es sagt. Die `heute.py`/Template-Mechanik wird **nicht auf Vorrat
umgebaut**; die Wochenend-Prüfung entsteht auf ihr Signal.

### ★★★ SEIT 23.10.2026: jeden zweiten Tag, das B1-Programm einmal — gewinnt gegen alles darunter

Ihr Wunsch am 23.10.2026: *„J'aimerais que on puisse faire Täglisch Deutsch, une fois chaque deux jours …
Ce qui me permettra de bien étudier."* Auf Nachfrage gewählt: **„B1 une fois“** und **„strictement 1 jour sur 2“**.

| | |
|---|---|
| Bis 23.10.2026 | Mo–Sa, Lektion 1–7 (unverändert; 18.10. war Ruhetag) |
| **Ab 23.10.2026** | **jeder zweite Tag ist Lektionstag, auch sonntags** (23.10., 25.10., 27.10. …). Der Tag dazwischen ist Übungstag — keine Datei, die Seite baut ihn selbst. **Kein Sonntags-Ruhetag mehr.** |
| Programm | **einmal**: 29 Blöcke × 3 = Lektion 1–87 (L87 = **01.04.2027 = Zwischenprüfung**, Pause dort nur auf ihren Wunsch), Wiederholung L88–99 |
| Ende | **Sonntag 25.04.2027 = Lektion 99** → Abschlussprüfung B1 |
| Kurse | **B1.1 = Thema 1–15 = L1–45** (bis 07.01.2027, Modultest B1.1) · **B1.2 = Thema 16–29 + Wiederholung = L46–99** |
| Probeprüfung | jeder Samstag, der Lektionstag ist (= jeder zweite Samstag), erstmals **31.10.2026** |
| Stunden | 99 × 75 Min ≈ **124 h** — in der Goethe-Spanne 112–225 h (Internetquelle), am unteren Rand. Nicht schönrechnen. |
| Wortfeld | `themaNr = ((block − 1) mod 16) + 1`; `zyklus` hat jetzt `takt`, `wechsel`, `kurs` statt `durchgang`/`ruhetag` |

Gerechnet wird weiter **nur** in `heute.py` (`WECHSEL`, `TAKT = 2`, `DURCHGAENGE = 1`, `LEKTIONEN_GESAMT = 99`,
`KURS_B11 = 45`); Template (`istLektionsTag()`), App (`Zyklus.istLektionstag`, Felder `wechsel`/`takt`/`kursB11` in
`app-daten.json`) und `b1.html` rechnen dasselbe — 37 App-Tests grün, Sollwerte aus `heute.py`. Eine verschiebende
Pause schiebt den Zwei-Tage-Takt (nach der Pause kommt sofort eine Lektion).
**Pause 24.10.–15.11.2026** (ihr Wunsch vom 24.10.: *„mettre une pause et on reprends le Mercredi prochain
automatiquement“*; am 26.10. verlängert: *„on va continuer le lundi prochain“*): 24.10. mitzählend (`zaehlt`, war ohnehin
Übungstag), 25.10.–01.11. verschiebend. **Am 31.10.2026 noch einmal verlängert** (*„On repousse le Deutsch Täglich pour
2 semaines“*): verschiebend **bis 15.11.2026** (22 Pausentage) → **Mo 16.11. = L8**, erste Probe **28.11.**, L45 =
**Fr 29.01.2027**, L87 = **Fr 23.04.2027** (drei Wochen nach der Zwischenprüfung), L99 = **Mo 17.05.2027**.
`coach/fortschritt.md` (Wiederholung L1–L7) mitgezogen. `b1.html` (PLAN neu aus `heute.py`) und `einstufungen.json` sind mitgezogen. **Alles weiter unten über zwei
Durchgänge, 186 Lektionen, 20.05.2027, Mo–Sa und Sonntags-Ruhetag ist damit überholt.** Die Inhaltsregeln der
Lektionen gelten unverändert. Die App auf dem iPhone kennt den neuen Takt erst nach dem nächsten `flutter run`
(`app/IPHONE.md`); am 23.10.2026 war ihr Mac-Speicher voll („No space left on device“) — erst Platz schaffen.

### ★★★ SEIT 04.11.2026: jede Grammatik gründlich erklären — und wirklich alles von B1

Ihre Frage am 04.11.2026: *„Wenn ich die B1-Lektionen fertig mache, … habe ich alle Grammatiken von B1 durchgeführt oder gibt
es noch was? Ich möchte, dass du für jede Grammatik so gut erklärst, damit ich verstehen kann … alle Grammatiken von B1 muss da sein.“*

**1. Pflichtfeld `grammatik.verstehen` in jeder Lektion** (die Vorlage rendert es als Kasten „Verstehen — Schritt für Schritt“):

```json
"verstehen": {"warum": "FR: wozu die Regel dient, wann sie gebraucht wird",
  "schritte": [{"titel": "1 · … (DE, **fett**)", "fr": "Erklärung auf Französisch", "de": "optional", "beispiele": ["deutsche Sätze mit **fett**"]}],
  "franzoesisch": "FR: was wie im Französischen ist und was anders",
  "fallen": [{"falsch": "…", "richtig": "…", "baustelle": 3, "warum": "FR"}],
  "merksatz": "ein deutscher Merksatz",
  "check": [{"frage": "…", "loesung": "…"}]}
```

**Thema-Tag 1 (entdecken): ausführlich** — 4–6 Schritte (bilden + gebrauchen), 3–4 Fallen, 4 Kontrollfragen. **Tag 2 und 3: kurz** —
2–3 Schritte zur Erinnerung, 2 Fallen (bevorzugt ihre echten aus `fehlerheft.json`), 3 Kontrollfragen. Beispiele B1, aus Alltag und
Pflege; keine neuen Grammatikthemen hineinziehen. Vorbild: Lektion 1, 4 und 7 (am 04.11.2026 nachgetragen).

**2. Ergänzt, ohne den Kalender zu ändern** (meine Einschätzung nach üblichen B1-Lehrplänen, **nicht aus ihren Unterlagen**):
lassen + Infinitiv → **Block 4** · Satzreihenfolge Dativ vor Akkusativ, Pronomen zuerst → **Block 5** · irgendwo/irgendwer → **Block 9** ·
Adjektive mit Präposition (stolz auf, zufrieden mit) → **Block 12** · bis, solange → **Block 18** · **Modalpartikeln** (doch, mal, ja,
eben) → **Lektion 88** · **Sätze mit es** (es gibt, es geht um, es ist wichtig, dass …) → **Lektion 89**. Damit ist der frühere Satz
„Modalpartikel und es bleiben draußen“ weiter unten **überholt**. In `b1.html` eingetragen.

### ★ NEUSTART AM 16.10.2026 — dieser Abschnitt gewinnt gegen alles weiter unten

**★★ ZULETZT GEÄNDERT AM 15.10.2026 ABENDS — gilt vor der Tabelle darunter:** Sie fragte, in wie vielen Monaten
sie *„largement couvrir tout le programme de B1 deux fois“* kann, bekam drei Optionen und wählte **„on fait le B“:
zwei volle Durchgänge, je drei Lektionen pro Thema.**

| | |
|---|---|
| **Durchgang 1 = Kurs B1.1** | Lektion **1–87**, 16.10.2026 – 25.01.2027, Blöcke 1–29 × 3 → **Modultest B1.1 am 25.01.2027** |
| **Durchgang 2 = Kurs B1.2** | Lektion **88–174**, 26.01. – 06.05.2027, **dieselben 29 Blöcke × 3**, `zyklus.durchgang: 2` — gleiche Regel, aber **neuer Text, neues Verb, neue Vokabeln, längere Sätze, weniger Französisch, mehr freies Schreiben und Aufgaben mit Uhr**; nie eine Lektion aus Durchgang 1 kopieren. Das Wortfeld läuft weiter: `themaNr = ((block − 1 + 29·(durchgang − 1)) mod 16) + 1` (Block 1 in D2 → Thema 14) |
| **Wiederholung** | Lektion **175–186**, 07.05. – 20.05.2027 |
| **Ende** | **Donnerstag, 20.05.2027 = Lektion 186** → **Abschlussprüfung B1**, dann B2 nur nach Bestehen |
| **Stunden** | 186 × 75 Min ≈ **232 h** — am oberen Ende der Goethe-Spanne (112–225 h, Internetquelle), leicht darüber |
| **Achtung** | Ihre **Zwischenprüfung am 01.04.2027** liegt in Durchgang 2. Eine Pause dort ist ihr angeboten, **nicht** eingetragen — nur auf ihren Wunsch in `pausen.json`. |

Die Zahlen „105 Lektionen“, „15.02.2027“, „Lektion 88–105 Wiederholung“, „Modultest 14.12.2026“ und „L1–51 = B1.1“
**weiter unten in diesem Abschnitt sind damit überholt.** `heute.py` (`DURCHGAENGE = 2`) rechnet das alles.

**Am 15.10.2026 hat sie gesagt:** *„J'aimerais qu'on reprenne le [Deutsch täglich] et cette fois-ci qu'on le
reprenne à zéro, mais à partir de demain, pour avoir le niveau B1 … savoir parler, savoir écrire, savoir
comprendre, savoir lire … Est-ce que cela peut faire quatre mois?"* Auf Nachfrage hat sie gewählt:
**„Effacer, recommencer à L1“ · „75 min, 6 jours/7“ · „4 mois → 15.02.2027“.**

| | |
|---|---|
| Start | **Freitag, 16.10.2026 = Lektion 1** |
| Lektionstag | **jeder Tag außer Sonntag** (und außer Einträgen in `pausen.json`) |
| Sonntag | **Ruhetag** — keine Datei; die Seite zeigt „Ruhetag“ + freiwilligen Wochenrückblick |
| Grammatik | die **29 Blöcke** (Liste unten), je **drei** Lektionen: Thema-Tag **1 entdecken · 2 üben · 3 anwenden** → Lektion 1–87 (bis 25.01.2027) |
| Wiederholung | Lektion **88–105** (26.01.–15.02.2027), kein neuer Stoff, wie die frühere „Januarphase“ |
| Ende | **Montag, 15.02.2027 = Lektion 105** |
| Probeprüfung | **jeden zweiten Samstag**, erstmals **24.10.2026** (`heute.py` meldet `"probe": true`) |
| Zeit | **75 Min pro Lektionstag in zwei Blöcken** — Block 1 (45): Wiederholen 5 · Neue Vokabeln 10 · Grammatik 10 · Lesen und schreiben 20 · Block 2 (30): Diktat 10 · Sprechen 10 (Shadowing + 60-s-Aufnahme) · Im Leben 5 · Mein Fehlerheft 5 |
| Stunden | 105 × 75 Min ≈ **131 Stunden** |

**Die Rechnung, die ihr gesagt wurde:** Goethe-Institut (Internetquelle, keine Norm): A2 → B1 = 150–300 UE ≈
**112–225 Zeitstunden**. Ihre Optionen: 60 Min × 6 Tage ≈ 105 h in vier Monaten (knapp unter der Untergrenze) ·
**75 Min × 6 Tage ≈ 130 h (in der Spanne, ihr Wahl)** · 90 Min ≈ 155 h. Stress senkt das Behalten, das Leben auf
Deutsch hilft — beides steht in keiner Zahl. **Ob B1 erreicht ist, sagt die Messung, nicht der Kalender.**

**Messungen** (`einstufungen.json`): **keine Startmessung** · **14.12.2026** Zwischenmessung · **15.02.2027** Abschluss.
**Am 15.10.2026 hat sie den Einstufungstest am Start abgelehnt:** *„Laissez tomber le test de niveau. J'ai déjà mon
niveau A2. Et je veux passer au niveau B1."* Messung 1 steht auf `entfallen`, der Hinweis „Test de niveau“ erscheint
nicht mehr. **A2 ist ihre Angabe und die Arbeitsgrundlage — nicht wieder einen Starttest vorschlagen.** Die beiden
späteren Messungen prüfen B1, nicht A2; ob sie die macht, entscheidet sie, wenn es so weit ist.

**Kursaufbau wie an einer Sprachschule — ihr Wunsch vom 15.10.2026:** *„comme une personne qui a … eu son
certificat de niveau A2 … il doit passer au niveau B1 … si j'arrive à valider … je passe au niveau B1. Et après, on
fera du niveau B1 au niveau B2."* Also: **A2 ✓** → **Kurs B1.1** (L1–51, 16.10.–14.12.2026, Abschluss **Modultest
B1.1**) → **Kurs B1.2** (L52–105, 15.12.2026–15.02.2027, Abschluss **Abschlussprüfung B1**) → **Kurs B2** erst nach
bestandener B1-Prüfung. **Bestehensregel:** Lesen, Hören, Schreiben, Sprechen je einzeln ab **60 %** (Grenze aus ihrem
telc-Handbuch); alle vier bestanden = B1 bestanden. Fehlt eine Fertigkeit → gezielte Zusatzlektionen, dann erneut
prüfen — **nicht durchwinken**. Die Seite zeigt „Kurs B1.1/B1.2“ statt „Etappe B1“ (Grenze `lektion <= 51` im
Template). Beide Prüfungen sind **noch zu schreiben** (vor dem 14.12. bzw. 15.02.) — eigene Aufgaben im Format der
echten Prüfungen, **kein offizielles Zertifikat**, und so muss es auf der Prüfungsseite stehen. Festgehalten in
`einstufungen.json` → `versetzung`.

**Gerechnet wird nur in `deutsch-taeglich/heute.py`** (`--plan` listet alle 105 Lektionstage mit Thema).
Den `zyklus`-Block **genau so übernehmen**, wie `heute.py` ihn ausgibt — neue Felder: `takt: 1`, `ruhetag: 0`
(JS-Sonntag), `themenTage: 3`. **Alle Formeln weiter unten mit `t = (heute − 2026-09-11)`, „jeden zweiten Tag“,
„zwei Lektionen pro Thema“, „72 Lektionen“, „Januarphase ab 05.01.“ sind überholt.** Die Inhaltsregeln (Blöcke,
`kurzregel`, `vokabeln` 15–18, `lesen` 150–200 Wörter mit AFB II/III, `leben`, `deklination`, B1-Niveau, nichts
erfinden, nichts wiederholen) gelten unverändert.

**Gelöscht** wurden die zwölf Lektionen vom 11.09.–03.10.2026 (Git-Historie, nicht zurückholen ohne ihre Bitte) und
die Pausen vom Oktober. **Ist `lektionen/` leer** (Lektion 1), dient `deutsch-taeglich/routine/muster-lektion.json`
**nur als Strukturvorlage** (Block- und Feldnamen) — ihr Inhalt ist die alte Lektion 12 und darf nicht wiederverwendet
werden. Ab Lektion 2 ist wie immer die neueste Datei in `lektionen/` die Vorlage.

**Routinen:** Die 06:10-Routine (`trig_01KgKkk4N3ZASV42ErFjhbHz`) hat am 15.10.2026 den neuen Text bekommen. Der Prompt
der 05:27-Routine (`trig_01VRtDx16gERnHrg4kP8fNEc`) ließ sich von hier aus **nicht** ändern (nur aus ihrer eigenen
Sitzung); er verweist aber auf `heute.py` und auf diese Datei, und sein Ablauf passt: Sonntag meldet `heute.py`
als `UEBUNGSTAG` (`ruhetag: true`) → nichts schreiben.

**Ansicht seit 16.10.2026 wieder wie früher — ihr Wunsch:** *„je veux que ça soit comme l'ancienne version"*
(nach *„je ne sais pas comment bosser là-dessus"*). Auf ihre Rückfrage gewählt: **„La page comme avant“** — die
Lektion steht wieder **Block für Block untereinander** (Verb · Wort · Vokabeln · Grammatik + Kurzregel · Kette ·
Lesen · Training · Leben · Fertigkeit · Probe · Aussprache · Diktat · Übersetzung · „Antworten sammeln“), **ohne**
Tagesplan in acht Schritten, ohne „fertig“-Haken, ohne Wiederholungskarten und Fehlerheft auf der Lektionsseite;
der Übungstag ebenfalls ohne Schritte. **Der Kalender bleibt neu** (Mo–Sa, zwei Durchgänge, 20.05.2027); der
Sonntag zeigt weiter die Ruhetag-Seite. Die Blöcke `kurzregel` usw. werden weiter geschrieben. **Den Tagesplan
nicht wieder einbauen, außer sie bittet darum.** Die Tabelle „Zeit … 75 Min in zwei Blöcken“ oben ist nur noch
Richtwert, nicht mehr Seitenaufbau.

**Die App** (`app/lib/logik/zyklus.dart`) ist **seit dem 15.10.2026 angepasst** (ihre Bitte *„mettre a jour l'app sur
le iphone“*): Klasse `Takt` in `daten/modelle.dart`, Lektion Mo–Sa, Sonntag = Ruhetag (☾), drei Lektionen pro Thema,
zwei Durchgänge, Pausen mit `zaehlt`; Etikett „Kurs B1.1/B1.2 · Durchgang n“. `build.py` schreibt dafür `ruhetag`,
`proThema`, `durchgaenge` und `lektionenGesamt` aus `heute.py` in `app-daten.json`. `flutter analyze` sauber,
**34 Tests grün** (Sollwerte aus `heute.py --plan`). **Auf ihr iPhone kommt das nur, wenn sie auf dem Mac den
Befehl aus `app/IPHONE.md` ausführt** — von hier aus kann ich nichts installieren. Die Vorschauseite
`app/vorschau/` ist **nicht** angepasst (Stand September).


### ⏸ Pausen — seit dem 03.10.2026 rechnet nur noch `heute.py`

**Am 03.10.2026 hat sie gesagt:**

> *„stopper le täglich deutsch pour une semaine a compter de demain. apres les 7 jours, il
> reprend automatiquement."*

**Am 05.10.2026 verlängert:** *„stopper le täglich deutsch jusqu'au 18/10/2026 et a partir du
19, il reprend automatiquement."* Dafür wurde nur `bis` in `pausen.json` geändert.

**Pause: 04.10. – 18.10.2026 (15 Tage).** An Pausentagen gibt es **keine Lektion und keinen Übungstag**;
die Seite zeigt sie als ⏸. **Pausentage zählen im Plan nicht mit** — der ganze Kalender rückt um
fünfzehn Tage nach hinten, **keine Lektion fällt aus**:

| | |
|---|---|
| 03.10. | Lektion 12 (letzte vor der Pause) |
| 04.–18.10. | ⏸ Pause |
| 19.10. | ⏸ Pause — aber **mitzählend** (`"zaehlt": true` in `pausen.json`): dieser Tag wäre der Übungstag gewesen; er fällt weg, ohne den Plan zu verschieben. Ihr Wunsch vom 05.10.: *„pour que je reprenne le 20"* |
| **20.10.** | **Lektion 13** — Block 7, Adjektivdeklination, Thema-Tag 1 |
| Etappe endet | **15.02.2027** statt 31.01.2027 |

**Die Formel `t = (heute − 2026-09-11).days` überall in dieser Datei gilt deshalb nur noch
abzüglich der Pausentage.** Gerechnet wird **ausschließlich** in `deutsch-taeglich/heute.py`
(liest `deutsch-taeglich/pausen.json`): `python3 deutsch-taeglich/heute.py` sagt PAUSE,
UEBUNGSTAG oder LEKTIONSTAG und gibt an Lektionstagen den fertigen `zyklus`-Block aus.
`build.py`, `pruefen.py`, die Seite und beide Routinen fragen dort nach. Am 03.10. gegen alle
zwölf vorhandenen Lektionen geprüft: null Abweichungen.

**Eine neue Pause** = ein Eintrag in `pausen.json`, sonst nichts. Die Messtermine
(06.11., 31.12., 31.01.) sind **nicht** verschoben — das entscheidet sie, wenn es so weit ist.
**Die App** rechnet mit dem wirksamen Start aus `app-daten.json` und zeigt die richtige
Lektionsnummer; Pausentage erscheinen dort aber als Übungstage (die App kennt das Wort „Pause“
noch nicht — dafür bräuchte es eine neue App-Version).

### Der Tagesplan — seit dem 05.10.2026, ab Lektion 13

Sie bat um Vorschläge, *„afin que je puisse bien étudier, bien comprendre et bien m'exercer
aussi et sans soucis"*, und sagte dann zu allen: *„oui fais tout pour que je reprenne le 20"*.
Ausgangslage: Eine Lektion hatte **15 Blöcke** (~50 000 Zeichen) für 60 Minuten — sie wusste
nicht, wo anfangen und wann sie fertig ist. **Die Inhalte bleiben alle; die Seite ordnet sie.**

**Lektionstag = sieben Pflichtschritte, 60 Minuten, je mit Haken „fertig“:**

| # | Schritt | Min | Blöcke |
|---|---|---|---|
| 1 | Wiederholen | 5 | 3 Wörter der vorigen Lektion (FR → DE, automatisch) + fällige Wörter |
| 2 | Neue Vokabeln | 10 | `vokabeln` |
| 3 | Grammatik | 10 | **`kurzregel`** + `grammatik` + `deklination` |
| 4 | Lesen und schreiben | 15 | `lesen` |
| 5 | Diktat | 10 | `diktat` |
| 6 | Im Leben | 5 | `leben` |
| 7 | Sprechen | 5 | `aussprache` + 60-Sekunden-Aufnahme 🎙️ |

Danach sichtbar: `probe` (samstags). **Eingeklappt als „Bonus“:** `verb`, `wortschatz`, `satzbau`,
`training`, `telc`, `uebersetzung`. Die Blöcke werden **weiter geschrieben** wie bisher — nur
nicht mehr als Pflicht angezeigt.

**Übungstag = drei Schritte, 30 Minuten:** Wörter wiederholen 10 · Mein Fehlerheft 5 · Übungen
zur letzten Lektion 15. **Sonntag** zusätzlich der **Wochenrückblick** (Grammatikthemen der
Woche, ihre Kurzregeln, wie viele Wörter sitzen, Mini-Test mit 10 Wörtern). Alles automatisch
aus den Lektionen — dafür wird nichts geschrieben.

**Neues Pflichtfeld ab Lektion 13: `kurzregel`** — direkt nach `grammatik`:

```json
"kurzregel": {"fr": "die Regel in EINEM französischen Satz, Schlüsselwörter **fett**",
              "de": "dieselbe Regel kurz auf Deutsch",
              "beispiele": ["drei deutsche Beispielsätze mit **fett** markierter Stelle", "…", "…"]}
```

Vorbild ist Lektion 12 (`2026-10-03.json`, dort am 05.10. nachgetragen). Nur Grammatik, die
wirklich in dieser Lektion behandelt wird — kein neuer Stoff.

**Wiederholung im Abstand (im Browser, `localStorage`):** Jedes Wort aus `vokabeln` kommt ab dem
Tag nach seiner Lektion in die Wiederholung; richtig → nächste Stufe (1 · 2 · 4 · 7 · 15 · 30
Tage), falsch → morgen wieder. Höchstens **15 Karten pro Tag**. Läuft nur auf dem Gerät, auf dem
sie die Seite öffnet (iPhone ≠ Mac). Die App hat das **nicht**.

**Ihr Fehlerheft — `deutsch-taeglich/fehlerheft.json`. Pflicht bei jeder Korrektur:** Schickt sie
Antworten (der Knopf „📤 Antworten sammeln“ macht daraus einen Text), wird **jeder echte Fehler**
dort eingetragen — `{datum, falsch, richtig, baustelle (1–7), kettenglied (1–5, nur bei
Deklination), regel (ein Satz Französisch)}`, neueste zuerst. Nur ihre wirklichen Fehler, nie
erfundene. Danach `build.py`, committen, veröffentlichen. Die Übungstage zeigen fünf davon.

**Hinweis „Test de niveau“:** steht auf Lektions- und Pausenseiten, solange in
`einstufungen.json` eine Messung `"status": "offen"` hat.

**Die Aufnahme 🎙️ ist ungeprüft auf ihrem Gerät:** Ob der Artifact-Rahmen auf dem iPhone das
Mikrofon freigibt, ist nicht getestet. Die Seite sagt sonst selbst: App „Sprachmemos“ nehmen.

### Neustart am 11.09.2026 — der einzige gültige Anfang

**Am 10.09.2026 abends hat sie alles zurückgesetzt:**

> *„On reprend tout à partir de demain. Tout ce qui a été fait auparavant doit être effacé."*

**Deshalb ist `deutsch-taeglich/lektionen/` leer.** Die fünf Lektionen vom 05.09., 07.09.,
08.09., 09.09. und 10.09.2026 sind gelöscht — sie stehen weiterhin in der **Git-Historie**
(`git log -- deutsch-taeglich/lektionen/`), aber sie gehören **nicht** zurück in den
Arbeitsbaum, außer sie bittet ausdrücklich darum.

**Gelöscht wurde ausschließlich Deutsch täglich.** Ihr Pflege-Material (`Wissen/`, `PDFs*/`,
`schulung-*/`, `klausuren/`, `lernhub/`, `schulung-pflegeplanung/`) ist **unangetastet** — das
war nie gemeint und darf auch künftig nicht gelöscht werden, wenn sie „alles" sagt, solange das
Gespräch von Deutsch täglich handelt. Im Zweifel **nachfragen**, bevor etwas außerhalb von
`deutsch-taeglich/` verschwindet.

**Die erste Lektion der neuen Etappe ist der 11.09.2026.** Alles unten — Takt, Themenblöcke,
Messungen — rechnet ab diesem Datum.

**Die Routine läuft weiter jeden Morgen um 5:30**, aber sie schreibt **nicht jeden Tag eine
neue Lektion**, sondern **jeden zweiten**.

**Ab dem 08.09.2026 schreibt die Routine jeden Tag eine Lektion.** Der Weg dorthin in ihren
eigenen Worten: erst *„Je me sens a l'aise lorsque tu m'enseigne un jour et deux jours
d'exercices"* — daraus wurde der Drei-Tage-Takt. Dann nannte sie ihr Niveau (**A2**) und wollte
**B1 in zwei Monaten**. Ihr wurde vorgerechnet, dass der Drei-Tage-Takt dafür rund 41 Stunden
ergibt, ein Lerntag pro Tag dagegen rund 62. Ihre Antwort am 08.09.2026:

> *„oui, une leçon par jour"*

**Der Takt, den sie am 10.09.2026 festgelegt hat:**

> *„j'ai dit une leçon chaque deux jours et cela jusqu'à en Décembre. C'est-à-dire qu'en
> Décembre, je dois savoir parler, écrire, écouter et comprendre la grammaire, le vocabulaire,
> savoir former toutes sortes de phrases du niveau B1."*

**Damit gilt: jeder zweite Tag ab dem 11.09.2026 ist ein Lektionstag, der Tag dazwischen ist
Übungstag.** Die Etappe endet am **31.01.2027**.

| Fall | Was die 5:30-Routine tut |
|---|---|
| **`(heute − 2026-09-11).days` ist gerade und ≥ 0** | **Neue Lektion schreiben**, bauen, **committen**, veröffentlichen |
| **`…` ist ungerade** | **Übungstag — keine neue Datei.** Nur `build.py`, committen, veröffentlichen |
| **Lektionstag **und** Samstag** | dieselbe volle Lektion bekommt **den `probe`-Block dazu** (alle zwei Wochen, erstmals am **19.09.2026**) |
| **`lektionen/<heute>.json` existiert schon** | **nicht anfassen.** Nur `build.py`, committen, veröffentlichen |

**Die Übungstage sind wieder Teil des Plans.** An einem Übungstag entsteht **keine** Datei in
`lektionen/`; die Vorlage baut den Übungstag aus dem leeren Tag von selbst und zeigt nur die
Übungen der letzten Lektion (siehe Abschnitt „Die Übungstage"). Trotzdem bauen, committen und
veröffentlichen, damit die Seite aktuell ist.

**Es gibt keinen Vorlauf mehr.** Lektion 1 ist der 11.09.2026, und die Zählung fängt dort
wirklich bei 1 an.

### Etappe 1 — erst B1, dann B2. Sie hat A2.

**Am 08.09.2026 hat sie ihr Niveau genannt und das Ziel geändert:**

> *„je connais mon niveau j'ai le A2. je veux que tu m'enseignes le B1 selon le plan de Deutsch
> täglich pendant 2 mois afin que je puisse comprendre toute la grammaire, le vocabulaire, les
> verbes et comment les employer, savoir écrire, lire et comprendre, savoir parler et écouter.
> Niveau B1. pendant 2 mois."*

Deshalb ist Deutsch täglich in **zwei Etappen** geteilt:

| Etappe | Ziel | Zeitraum | Lektionen |
|---|---|---|---|
| **1 — läuft** | **A2 → B1** | **11.09.2026 – 31.01.2027** (knapp 5 Monate) | **72 — eine jeden zweiten Tag** |
| 2 — danach | B1 → B2, dann telc Deutsch B2 | ohne festes Datum | 16 pro Durchgang |

### Der Takt — zwei Lektionen pro Thema, 11.09.2026 bis 31.01.2027

Jedes Grammatikthema bekommt **zwei Lektionen**, und weil zwischen zwei Lektionen ein Übungstag
liegt, dauert ein Thema **vier Kalendertage**.

| | |
|---|---|
| Lektionstage | jeder zweite Tag ab **11.09.2026** — insgesamt **72** |
| Übungstage | die 72 Tage dazwischen |
| Themenblöcke | **29**, je **2 Lektionen** = 4 Kalendertage |
| Grammatik-Phase, Teil 1 | **11.09. – 02.12.2026** — Blöcke 1–21, Lektionen 1–42 |
| Grammatik-Phase, Teil 2 | **04.12.2026 – 03.01.2027** — Blöcke 22–29, Lektionen 43–58 |
| **Januar: Wiederholungsphase** | **05.01. – 31.01.2027** — 14 Lektionen, kein neuer Stoff |
| Lektionen gesamt | **72** |

**Die zwei Lektionen eines Themas haben feste Rollen:**

| Lektion | Rolle | Was anders ist |
|---|---|---|
| **1 · entdecken** | die Regel kennenlernen | Regel ausführlich erklärt, viele Beispiele, viel französische Hilfe |
| **2 · anwenden** | die Regel benutzen | kaum Erklärung, ganze Aufgaben, freier Text, Umformungen, die typischen Fehler |

Das Feld `zyklus` bekommt dafür `themenTag` (**1 oder 2**) und `themaBlock` (**1–21**). Die
Vorlage zeigt „Thema-Tag 1 von 2" in der Zyklusleiste.

**Der Januar ist keine Verlängerung, sondern der Beweis.** Ab dem 05.01.2027 kommt **kein neues
Grammatikthema** mehr. Die 14 Januarlektionen wiederholen gezielt das, was in den
Probeprüfungen und in ihren eingeschickten Texten schwach war — ganze Aufgaben, freies Schreiben,
Sprechen, Hören unter Zeit. Der `zyklus` trägt dort `phase: "Wiederholung"` statt `themaBlock`.

**Die Verlängerung bis Ende Januar ist ihre Entscheidung vom 19.09.2026:** *„On prolonge jusqu'a
a la fin de mois de Janvier afin que tout ce qui manque puisse est integrer."* Vorher endete die
Etappe am 31.12.2026 mit 56 Lektionen und 21 Blöcken. Die acht neuen Blöcke 22–29 tragen genau
die elf Lücken, die am selben Tag gefunden wurden — sie mussten vorher in die Anwenden-Lektionen
der Blöcke 2–21 hineingequetscht werden und haben jetzt **eigene Lektionen**. Die
Wiederholungsphase behält ihre **14 Lektionen**, sie rutscht nur vom Dezember in den Januar.

**Die Rechnung, die ihr gesagt wurde und die stehen bleiben muss:** 72 Lektionen × 60 Minuten
= **72 Stunden**, plus 72 Übungstage × 30 Minuten = **36 Stunden** → **rund 108 Stunden**.
Bis zum 19.09.2026 waren es 84 (56 Lektionen bis zum 31.12.2026); die Verlängerung bis Ende
Januar bringt **24 Stunden dazu**, ohne dass sich der Takt oder die Zeit pro Tag ändert. Sie hat
sich bewusst für weniger Stunden und mehr Ruhetage entschieden; **das ist ihre Entscheidung und
wird nicht kommentiert oder angemahnt** — aber die Zahl wird auch nicht schöngerechnet.

Planseite: `deutsch-taeglich/b1.html` →
`https://claude.ai/code/artifact/9ed33853-7d8f-4ee5-a756-b9ef186c99bc` (Favicon 🪜). Dort stehen
die 29 Themenblöcke mit Datum, die vollständige B1-Grammatikliste und die ehrliche Rechnung.

**Ihr Niveau A2 ist von ihr genannt, nicht gemessen.** Das steht so in `einstufungen.json` unter
`startniveau`. Messung 1 (der Einstufungstest) soll zeigen, ob A2 für alle fünf Fertigkeiten gilt.
Bis dahin: **A2 als Arbeitsannahme behandeln, nicht als Messwert ausgeben.**

**Was in der Etappe 1 anders ist — das gilt für jede Lektion bis zum 08.11.2026:**

- **Niveau B1, nicht B2.** Verben, Wortschatz, Texte, Aufgaben: alles auf **A2/B1**. Kein
  B2-Wortschatz als Tagesverb (*sich auszeichnen durch*, *verzichten auf* sind zu hoch), keine
  B2-Nominalisierungen als Pflichtstoff. B2-Wörter dürfen als Beispiel vorkommen, nie als Lernziel.
- **Der `lesen`-Text ist 150–200 Wörter lang** und in kurzen Sätzen geschrieben; die
  Wortschatztabelle nennt **A2** oder **B1** im Feld `niveau`.
- **Kein telc-B2-Prüfungstraining.** Der Block heißt weiter `telc` (die Vorlage rendert ihn so),
  trägt aber ein eigenes Etikett im Feld `badge`, z. B.
  `"Fertigkeit des Tages · Lesen · Niveau B1"`, und übt die **Fertigkeit** statt das Prüfungsformat.
  Keine telc-Punktzahlen, keine „1,5 Punkte pro Item", kein Subtest-Vokabular.
- **`zyklus` bekommt vier neue Felder:** `etappe: "B1"`, `gesamt: 29` (die 29 Themenblöcke),
  `grammatik` und `grammatikNr`. `start` ist **2026-09-11**,
  `lektion` zählt durchgehend **von 1 bis 72**. **Kein `durchgang`** in der Etappe 1.
- **Die Probeprüfung am Samstag** bleibt, aber auf **B1-Niveau** und ohne telc-Punktwerte. Weil
  jetzt jeder Tag ein Lektionstag ist, ist der Samstag **immer** eine volle Lektion **plus**
  `probe` — es gibt keine reinen Probeprüfungs-Dateien mehr.
- **Runde 2 wiederholt die Themen, nicht die Lektionen.** Gleiches Grammatikthema, **neuer Text,
  neues Verb, neue Vokabeln, neue Aufgaben** — niemals eine alte Lektion kopieren. In Runde 2
  längere Sätze, weniger französische Hilfe, mehr freies Schreiben und Aufgaben mit Uhr.
- **Dasselbe gilt innerhalb eines Themenblocks:** Tag 1, 2 und 3 haben dieselbe Regel, aber
  **nichts anderes** darf sich wiederholen.

### Die 29 Grammatikblöcke der Etappe B1 — je zwei Lektionen

`grammatikNr = themaBlock` (1 … 29), in dieser Reihenfolge — **jedes Thema zwei Lektionen lang**.
Das ist die vollständige B1-Grammatik; **nichts davon darf ausfallen**, denn genau darauf beruht
die Zusage, dass sie am Ende das ganze B1-Programm gesehen hat. Die Liste läuft **einmal**
durch — dafür steht der ganze Januar als Wiederholung dahinter.

**Die Blöcke 1–21 sind der ursprüngliche Plan** (11.09. – 02.12.2026). **Die Blöcke 22–29 sind
am 19.09.2026 dazugekommen** (04.12.2026 – 03.01.2027), als die Verlängerung bis Ende Januar
beschlossen wurde; sie tragen die elf Lücken, die der Vergleich mit den öffentlichen
B1-Referenzen gezeigt hat.

1. Verbstellung und Satzklammer (Position 2, W-Fragen, Ja/Nein-Fragen)
2. Nebensätze: weil, dass, wenn/als, obwohl, damit
3. Perfekt und Präteritum — regelmäßig, unregelmäßig, trennbar, sein/haben
4. Modalverben in allen Zeiten
5. Das Kasussystem: Nominativ, Akkusativ, Dativ — Artikel und Pronomen
6. Wechselpräpositionen und feste Präpositionen
7. Adjektivdeklination — nach bestimmtem, unbestimmtem und ohne Artikel
8. Komparativ, Superlativ, Vergleiche (als/wie, je … desto)
9. Possessiv-, Demonstrativ- und Indefinitpronomen
10. Reflexive Verben — Akkusativ und Dativ
11. Trennbare und untrennbare Verben, Infinitiv mit *zu*
12. Verben mit Präpositionen, da- und wo-Komposita
13. Relativsätze — Nominativ, Akkusativ, Dativ
14. Infinitiv mit zu, um … zu, ohne … zu
15. Passiv Präsens und Präteritum
16. Konjunktiv II — würde, könnte, hätte, wäre
17. Genitiv und Genitivpräpositionen (wegen, während, trotz)
18. Temporale Nebensätze und Plusquamperfekt (nachdem, bevor, während, seitdem)
19. Konnektoren auf Position 1 (deshalb, trotzdem, sonst, außerdem, dann)
20. Indirekte Fragen mit *ob* und W-Wort
21. Wiederholung — die zehn Fehler, die B1 kosten, an einem ganzen Text

**Ab hier die acht neuen Blöcke — 04.12.2026 bis 03.01.2027:**

22. Futur I (*werden* + Infinitiv) — Vorhersage und Vermutung · dazu *nicht/nur brauchen … zu*
23. n-Deklination — *der Patient → den Patienten*, *der Kollege*, *der Mensch* · dazu *falls*
24. Partizipien als Adjektive und Adjektive als Nomen — *der schlafende Patient*, *der Kranke* ·
    dazu die Adjektivendungen im Genitiv
25. Passiv Perfekt und Passiv mit Modalverben — *ist gelagert worden*, *muss gelagert werden*
26. Konjunktiv II der Vergangenheit und irreale Sätze — *hätte gemacht*, *wäre gewesen*,
    irreale Bedingung, irrealer Wunsch, *als ob*
27. Zweiteilige Konnektoren — *sowohl … als auch*, *nicht nur … sondern auch*, *weder … noch*,
    *entweder … oder*, *zwar … aber* · dazu *indem* und *sodass*
28. Relativsätze mit Präposition, *was* und *wo* · dazu *(an)statt … zu* und *ohne dass*
29. Wortbildung — Vorsilben, Nachsilben, Komposita

#### Die elf Lücken — gefunden am 19.09.2026, ab dem 04.12. mit eigenen Blöcken

**Am 19.09.2026 hat sie gefragt, ob mit diesem Plan wirklich die ganze B1-Grammatik
drankommt.** Nachgeschlagen wurde in öffentlichen B1-Referenzen (Goethe-/ÖSD-Zertifikat B1
Wortliste 2016; Lehrwerksübersichten B1.1/B1.2; telc-B1-Grammatikliste). **Das sind
Internetquellen, nicht ihre eigenen Unterlagen** — sie dürfen als Orientierung dienen, nie als
Norm zitiert werden, und das Prüfungsformat kommt weiterhin **ausschließlich** aus
`deutsch-taeglich/telc-quellen/`.

Der Vergleich hat **elf Lücken** gezeigt. **Am selben Tag hat sie die Etappe bis Ende Januar
verlängert, damit jede Lücke eine eigene Lektion bekommt** statt in eine Anwenden-Lektion
gequetscht zu werden. Daher die Blöcke 22–29.

**Trotzdem wird jede Lücke zweimal berührt** — und das ist Absicht, nicht Doppelung:

| Lücke | **erstes Mal:** kurz erwähnt in Block | **zweites Mal:** eigener Block | Warum es sie besonders trifft |
|---|---|---|---|
| **Futur I** | 3 Perfekt/Präteritum | **22** | fehlte ganz |
| **n-Deklination** (*der Patient → den Patienten*) | 5 Kasussystem | **23** | ihre häufigsten Nomen; trifft Baustelle 1 **und** 2 direkt |
| **Partizipien als Adjektive · Adjektive als Nomen · Genitivendungen** | 7 Adjektivdeklination | **24** | fehlte ganz |
| **Passiv Perfekt · Passiv mit Modalverb** (*muss gelagert werden*) | 15 Passiv | **25** | steht in jedem Pflegetext |
| **Konjunktiv II der Vergangenheit · irreale Sätze · als ob** | 16 Konjunktiv II | **26** | Plan nannte nur die Gegenwartsformen |
| **zweiteilige Konnektoren · indem · sodass** | 19 Konnektoren | **27** | fehlte ganz; *je … desto* steht schon in Block 8 |
| **Relativsatz mit Präposition · was/wo** | 13 Relativsätze | **28** | Plan nannte nur Nom./Akk./Dat. |
| **(an)statt … zu · ohne dass** | 14 Infinitiv mit zu | **28** | Plan nannte nur um…zu, ohne…zu |
| **Wortbildung** | 21 Wiederholung | **29** | trifft Baustelle 5 (*Pflege dienst*) |
| **falls** | 2 Nebensätze | **23** | fehlte in der Aufzählung |
| **nicht/nur brauchen … zu** | 4 Modalverben | **22** | fehlte ganz |

**Die Erwähnung im frühen Block ist ein Satz, keine Lektion** — ein Beispiel im `grammatik`-Block
oder im Text, mit dem Hinweis „das kommt später ganz dran". Der **eigene Block** ist die volle
Behandlung mit Regel, Aufgaben, Kettensätzen und Text. **Das ist kein Verstoß gegen „nichts
zweimal"** — diese Regel gilt für **Wörter und Übungen**, nicht für eine Grammatikregel. Genau
dieser Abstand von Wochen ist der Grund, warum es hängen bleibt.

**Was bewusst draußen bleibt:** **Modalpartikel** (*doch, mal, ja, eben*) und **Ausdrücke mit
„es"** stehen in manchen B1.2-Übersichten, gehören aber zum Hörverstehen und zur Umgangssprache,
nicht zur geprüften Satzbildung. Sie dürfen in Texten vorkommen und dort erklärt werden, sind
aber **kein Lernziel** und **kein Vokabeleintrag**.

**Und die Grenze, die dabei nicht verwischt wird:** Diese Liste macht den Plan *vollständiger*,
nicht *ausreichend*. Ob B1 erreicht ist, sagt die Messung — nicht die abgehakte Themenliste.

Der **Wortschatz** kommt weiter aus den 16 Themenbereichen, **pro Themenblock**:
`themaNr = ((themaBlock − 1) mod 16) + 1`. Die zwei Lektionen eines Themas bleiben im **selben**
Wortfeld — die 15–18 Vokabeln bauen aufeinander auf. In der Januarphase wird der Bereich
gewählt, der am wenigsten sitzt.

**Über die zwei Lektionen darf sich kein Wort und keine Übung wiederholen.** Gleiches Thema
heißt: neuer Text, neues Verb, neue Vokabeln aus demselben Wortfeld, neue Aufgaben.

**Die Fokus-Rotation bleibt**, nur unter B1-Namen: `REIHE[(lektion − 1) mod 5]` mit
Leseverstehen → Hörverstehen → Sprachbausteine → Schriftlicher Ausdruck → Mündlicher Ausdruck.
Im `telc`-Block heißen sie in der Etappe 1 schlicht **Lesen · Hören · Grammatik im Text ·
Schreiben · Sprechen**.

**Am Ende der Etappe (31.01.2027):** ehrlich sagen, ob B1 erreicht ist, in welchen Fertigkeiten
nicht, und ob Etappe 2 anfängt oder B1 verlängert wird. **Nicht behaupten, B1 sei erreicht, weil
72 Lektionen abgearbeitet sind** — das entscheiden die Messungen, nicht der Kalender.
Gemessen wird: **11.09.2026 · 06.11.2026 · 31.12.2026 · 31.01.2027**. Die Verlängerung bringt
eine **vierte** Messung: die vom 31.12. ist jetzt eine Zwischenmessung am Ende der
Grammatik-Phase, die vom **31.01.2027** ist die **Abschlussmessung** der Etappe.

**Sie hat für den Dezember ein klares Ziel formuliert:** *„en Décembre, je dois savoir parler,
écrire, écouter et comprendre la grammaire, le vocabulaire, savoir former toutes sortes de
phrases du niveau B1."* Der Plan ist genau darauf gebaut — Grammatik komplett bis zum 03.01.2027,
Januar als reine Anwendungs- und Wiederholungsphase. **Aber:** Ob sie es dann *kann*, sagt die
Abschlussmessung am **31.01.2027**, nicht der Plan. Diesen Unterschied nie verwischen — und ihr
auch nie vorher versprechen, dass der Kalender automatisch B1 bedeutet.

**Hinweis zu ihrem Dezember-Ziel:** Sie hat am 10.09. gesagt, sie wolle *„en Décembre"* so weit
sein. Mit der Verlängerung vom 19.09. liegt das Ende jetzt **einen Monat später**. Das war ihre
eigene Entscheidung und ist kein Rückschritt — die Grammatik ist trotzdem am **03.01.2027**
vollständig, und der zusätzliche Monat ist reine Anwendung. **Nicht so tun, als sei das
Dezember-Ziel weiterhin das Ziel.**

**Der Zeit-Hinweis, der ihr gegeben wurde und der stehen bleiben muss:** Der jetzige Plan ergibt
**rund 108 Stunden** (72 Lektionen à 60 Min + 72 Übungstage à 30 Min). Die übliche Schätzung für
A2 → B1 liegt bei **150–200 Stunden** (**allgemeine Schätzung, nicht aus ihren Unterlagen, nie
als Tatsache darstellen**).

**Am 19.09.2026 nachgeprüft — die Schätzung hat jetzt eine Quelle.** Das Goethe-Institut nennt
als Voraussetzung **A2: 200–350 Unterrichtseinheiten à 45 Minuten**, **B1: 350–650 UE** (jeweils
kumulativ ab null). Die Strecke **A2 → B1** ist also die Differenz: **150–300 UE = rund 112–225
Zeitstunden.** Ihr Plan sind seit der Verlängerung vom 19.09.2026 **108 Stunden = 144 UE** —
das liegt **weiterhin unter** der Untergrenze von 150 UE, aber nur noch knapp: Der Abstand ist
von **38 UE auf 6 UE** geschrumpft. **Nicht schönrechnen und nicht „im Rahmen" nennen** — 144
ist weniger als 150. Am 19.09.2026 stand hier einmal fälschlich „innerhalb der Spanne"; das war
falsch gerechnet und ist korrigiert.
**Internetquelle (goethe.de), nicht ihre Unterlagen**, und es sind Erfahrungswerte, keine Norm:
Vorkenntnisse, Muttersprache und Alltag in Deutschland verschieben die Zahl in beide Richtungen.
Sie lebt und arbeitet auf Deutsch — das zählt in keiner dieser Zahlen mit. **Nicht als Mahnung
verwenden, nur als Antwort, wenn sie fragt.** Ihre Entscheidung vom 10.09. steht.

Ihr Weg dahin, in ihren eigenen Entscheidungen: 41 h → 62 h → 128 h → **84 h**. Die vierte
Fassung liegt wieder **unter** der Schätzung. Das wurde ihr am 10.09. offen gesagt, zusammen mit
dem Hebel (täglich statt jeden zweiten Tag). **Sie hat entschieden — dabei bleibt es, ohne
Nachhaken.**

Trotzdem gilt unverändert: Ob das **Können** in allen vier Fertigkeiten mitkommt, entscheidet die
**Messung**, nicht der Kalender und nicht die Zahl der abgearbeiteten Lektionen. **Nie B1
behaupten, bevor es gemessen ist.**

**Und ein Wort zur Belastung:** Sie ist Auszubildende im Schichtdienst. Wenn ein Tag ausfällt,
ist das kein Scheitern — die Vorlage macht daraus von selbst einen Übungstag, und die Zählung
läuft weiter. Nicht mahnen, nicht aufrechnen.

### Kein Prüfungstermin — das Niveau entscheidet

**Am 08.09.2026 hat sie den Februartermin gestrichen.** Sie ist **nicht angemeldet** und will es
erst, wenn sie so weit ist:

> *„et annuler l'objectif de l'examen, Je ne me suis pas encore inscris. C'est toi qui me diras
> si je peux m'inscrire pour passer l'examen ou non selon mon niveau."*

Daraus folgt für alles in diesem Abschnitt:

- **Kein Countdown mehr.** Das Feld `bisPruefung` wird in neuen Lektionen **weggelassen**; die
  Vorlage zeigt es nur noch, wenn es dasteht. Keine Seite darf „noch X Tage bis zur Prüfung"
  anzeigen.
- **Keine Endspurt-Phase**, keine Termin-Tabelle, kein „bis Februar".
- Statt Datum zählt der **Durchgang**: Durchgang 1 = die 16 Themen zum ersten Mal (16 Lektionen),
  Durchgang 2 = dieselben Themen härter, Durchgang 3 = ganze Prüfungsteile unter Zeit. Ein
  Durchgang dauert 16 Lektionen = 48 Tage, egal wann er anfängt.
- Das Feld `zyklus` bekommt dafür `durchgang` (1, 2, 3 …) statt `bisPruefung`.

### Die Anmeldung — wann ich sie freigebe

Sie hat mir diese Entscheidung ausdrücklich übertragen. Die Regel, damit sie überprüfbar bleibt
und nicht Gefühlssache ist:

**Anmelden erst, wenn der Einstufungstest in zwei aufeinanderfolgenden Messungen bei allen fünf
Fertigkeiten B2 zeigt** — Lesen, Hören, Sprachbausteine, Schreiben und Sprechen. Zwei Messungen,
weil eine einzelne gute Messung ein Zufall sein kann.

**Gemessen wird alle acht Wochen** mit `deutsch-taeglich/einstufung.html`. Jede Messung wird in
`deutsch-taeglich/einstufungen.json` festgehalten (Datum, fünf Ergebnisse, eine Zeile Kommentar),
damit die Entwicklung sichtbar ist und die Prognose auf echten Zahlen beruht statt auf einer
Tabelle aus dem Internet.

**Bis dahin gilt: keine Zahl behaupten, die nicht gemessen ist.** Wenn sie fragt, wie lange es
noch dauert, wird gerechnet — mit ihren letzten beiden Messungen — und offen gesagt, wie unsicher
die Rechnung ist.

### Ihre vier Festlegungen vom 08.09.2026

Sie hat auf Nachfrage entschieden — **das gilt, bis sie es ändert:**

| Frage | Ihre Antwort | Was daraus folgt |
|---|---|---|
| Zeit pro Tag | **60 Min Lerntag / 30 Min Übungstag** (≈ 97 Stunden bis zur Prüfung) | Der volle Plan mit drei Durchgängen wird nicht gekürzt. |
| Aktuelles Niveau | **„Ich weiß nicht, wo ich stehe."** | Deshalb **Einstufungstest** am 08.09. — siehe unten. Vor dem Ergebnis keine Stufe behaupten. |
| Welche Prüfung | **telc Deutsch B2 (allgemein)**, nicht Pflege | Die 16 Themen aus Anhang T bleiben das Rückgrat. Pflegebeispiele bleiben Beispiele. |
| Sprechpartner | **keinen** | Mündlich läuft über **aufgenommene Monologe** und **Dialoge, in denen sie beide Rollen laut spricht**. Teil 2 und Teil 3 der echten Prüfung sind eine Paarprüfung — das wurde ihr ausdrücklich gesagt. |

### Der Einstufungstest — `deutsch-taeglich/einstufung.html`

→ `https://claude.ai/code/artifact/ea512258-b4a4-47d8-8959-12d7cd441bf9` (Favicon 📏)

Fünf Fertigkeiten **einzeln** gemessen, je auf drei Stufen (A2 / B1 / B2), eine Stufe gilt ab
**60 %** als geschafft (die Bestehensgrenze aus ihrem Handbuch). Selbst auswertbar: Lesen, Hören,
Sprachbausteine. Von Hand zu korrigieren: **drei Diktatblöcke**, eine **kurze E-Mail** (90 Wörter,
vier Leitpunkte) und ihre **Selbsteinschätzung zum Sprechen** (sie nimmt sich 60 Sekunden auf —
ich kann die Aufnahme nicht hören, das steht so auf der Seite).

**Format aus dem Handbuch, Aufgaben selbst geschrieben** — das steht auf der Seite ausdrücklich
drin. Es ist kein offizieller telc-Test und darf nie als solcher bezeichnet werden.

**Bis ihre Ergebnisse da sind:** keine Lektion so schreiben, als wäre ihr Niveau bekannt. Sobald
sie die drei Prozentzahlen, die Diktate, die E-Mail und die Sprech-Einschätzung schickt, wird
daraus der Startpunkt von Durchgang 1 festgelegt — und die Schwierigkeit der täglichen Diktate.

### Diktat — jeden Tag, auch an Übungstagen

Sie hat gesagt: *„Je dois etre fort en dictee."* Das Diktat ist zugleich das billigste Training
gegen ihre teuerste Schwäche: **Hörverstehen und Mündlicher Ausdruck sind zusammen 150 von 300
Punkten.** Deshalb steht das Diktat **in jeder Lektion und an jedem Übungstag** — an Übungstagen
rendert die Vorlage es ohnehin mit.

### Das Ziel: erst B1, dann B2, dann die Prüfung telc Deutsch B2

Deutsch täglich ist **kein allgemeiner Sprachkurs mehr**, sondern ein Weg in zwei Etappen:
zuerst **A2 → B1** (bis 08.11.2026, siehe oben), danach **B1 → B2** und erst ganz zum Schluss
die Prüfung **telc Deutsch B2**. **Ein Prüfungstermin steht nicht fest und wird nicht gesetzt.**
Daraus folgt:

- **In der Etappe 1 liegen alle Themen auf A2/B1-Niveau.** Die B2-Regeln weiter unten in dieser
  Datei (B2-Wortschatz, telc-Prüfungsformat, Punktwerte) gelten **erst ab Etappe 2**. Wo sich
  etwas widerspricht, gewinnt der Abschnitt „Etappe 1".
- **Jede** Lektion hat einen Block `telc` — in Etappe 1 als **Fertigkeit des Tages** (mit
  eigenem `badge`), ab Etappe 2 als Prüfungstraining im telc-Format.
- Die Beispiele dürfen aus dem Pflegealltag kommen (siehe unten), müssen es aber nicht — auf B1
  zählt der Alltag insgesamt: Telefonieren, Ämter, Wohnen, Einkaufen, Freizeit.

### Das offizielle Prüfungsformat — Quelle im Repo

Das **Handbuch telc Deutsch B2** (telc gGmbH, 8. Auflage 2019) und der **Übungstest 1** samt
Audio liegen in `deutsch-taeglich/telc-quellen/`. **Alle Angaben zur Prüfung nur von dort
nehmen — nichts schätzen.** Referenzseite: `deutsch-taeglich/pruefung.html`
(`https://claude.ai/code/artifact/46864e04-1000-4201-8cf3-d76d6c889c1d`).

**300 Punkte gesamt** — Schriftliche Prüfung 225 (75 %), Mündliche Prüfung 75 (25 %).

| Subtest | Teile und Aufgabentypen | Zeit | Punkte | Anteil |
|---|---|---|---|---|
| 1 Leseverstehen | T1 Globalverstehen 5 Zuordnungen (5 P/Item) · T2 Detailverstehen 5 Multiple-Choice mit 3 Optionen (5 P) · T3 Selektives Verstehen 10 Zuordnungen (2,5 P) | 90 Min zusammen mit Subtest 2 | 75 | 25 % |
| 2 Sprachbausteine | T1 **Grammatik** 10 Multiple-Choice, 3 Optionen, Inputtext ist eine halbformelle/informelle **E-Mail oder ein Brief** (1,5 P) · T2 **Lexik** 10 Zuordnungen im Lückentext, Inputtext Zeitungsartikel (1,5 P) | — | 30 | 10 % |
| 3 Hörverstehen | T1 5 Richtig-Falsch (5 P) · T2 10 Richtig-Falsch (2,5 P) · T3 5 Richtig-Falsch (5 P) | ca. 20 Min | 75 | 25 % |
| 4 Schriftlicher Ausdruck | **eine halbformelle E-Mail** an Firma/Person/Büro als **Antwort auf eine Anzeige**, **vier Leitpunkte**, eine Aufgabe aus zwei zur Wahl, **mindestens 150 Wörter** | 30 Min | 45 | 15 % |
| 5 Mündlicher Ausdruck | T1 **Über Erfahrungen sprechen** (7 Themen zur Wahl, eines zu Hause vorbereitet, Monolog + Dialog) · T2 **Diskussion** über einen kontroversen Zeitungsartikel · T3 **Gemeinsam etwas planen** — je ca. 5 Min, je 25 P, Paarprüfung | 20 Min Vorbereitung, ca. 15 bzw. 25 Min | 75 | 25 % |

**Bestehen:** in **beiden** Prüfungsteilen getrennt 60 % — **135 von 225** schriftlich **und**
**45 von 75** mündlich. Noten: 270–300 sehr gut · 240–269,5 gut · 210–239,5 befriedigend ·
180–209,5 ausreichend · 0–179,5 nicht bestanden.

**Bewertungskriterien Schreiben:** 1. Berücksichtigung der Leitpunkte · 2. Kommunikative
Gestaltung · 3. Formale Richtigkeit.
**Bewertungskriterien Sprechen:** 1. Ausdrucksfähigkeit · 2. Aufgabenbewältigung ·
3. Formale Richtigkeit · 4. Aussprache und Intonation.

**Die 16 Prüfungsthemen (Anhang T):** Angaben zur eigenen Person · Der menschliche Körper,
Gesundheit und Körperpflege · Wohnen · Orte · Tägliches Leben · Essen und Trinken · Erziehung,
Ausbildung, Lernen · Arbeit und Beruf · Geschäfte, Handel, Konsum · Dienstleistungen · Natur und
Umwelt · Reise und Verkehr · Freizeit und Unterhaltung · Medien und moderne Informationstechniken ·
Gesellschaft, Staat, Regierung · Beziehungen zu anderen Menschen und Kulturen.

Pflegebeispiele sind **prüfungskonform** (Themen 2 und 8), aber die Lektionen müssen auch die
anderen vierzehn Themen streifen — besonders für die Diskussion in Teil 2 der Mündlichen Prüfung.

Artifact-URL (nie ändern): `https://claude.ai/code/artifact/e499dbe3-e198-410a-94d3-9393e6b27c84`
**Am 16.09.2026 hat der Dienst zusätzlich eine Kurzform ausgegeben:**
`https://claude.ai/artifact/VEG6xxSiffnjp9r7dEdQV1`. Das ist **dieselbe Seite**, nicht
eine zweite — geprüft mit `Artifact action:"list"`, es gibt nur ein „Deutsch täglich".
Beide Adressen führen dorthin; die lange bleibt die eingetragene.
Favicon: 🇩🇪 — beim Republish **nicht** mitschicken.
Branch: `claude/nursing-exam-prep-workflow-gvn5u0`

### Regel 0 — nichts überschreiben, und an Übungstagen gar nichts schreiben

Seit dem 08.09.2026 gibt es **nur noch einen** Fall, in dem keine neue Lektion entsteht:

- `deutsch-taeglich/lektionen/<HEUTIGES-DATUM>.json` **existiert schon** → diese Datei
  **nicht** anfassen, **nichts** überschreiben.

Dann: nur `python3 deutsch-taeglich/build.py` ausführen, veröffentlichen, committen, fertig.
An allen anderen Tagen wird eine Lektion geschrieben — jeden Tag.

### Ablauf

0. **Zuerst retten, dann arbeiten.** Das ist der Fehler, der bisher am häufigsten passiert ist
   (31.08., 01.09., 02.–04.09., 05.09., 07.09., 09.09., 10.09., **21.09.**): Die Routine
   veröffentlicht eine Lektion, aber sie committet sie nie — beim nächsten Build ist sie weg.
   Also **vor allem anderen**:
   `Artifact action:"read"` auf die Deutsch-täglich-URL, `const LEKTIONEN` aus der gespeicherten
   Datei ziehen und **jede** Lektion, deren Datum nicht in `lektionen/` liegt, dort als JSON
   anlegen. Erst danach weitermachen.

   **Und wenn das heutige Datum darunter ist, ist der Tag damit erledigt:** dann wird
   **keine neue Lektion geschrieben**, sondern nur gebaut, committet, veröffentlicht und mit
   `pruefen.py` nachgewiesen. Wird dieser Schritt übersprungen, entstehen **zwei Lektionen für
   denselben Tag** — genau das ist am 21.09.2026 passiert.
1. `ls deutsch-taeglich/lektionen/`, die **neueste** Lektion lesen.
   Ihr Block `zyklus` sagt, wo wir stehen: `{woche, gesamt: 16, thema, themaNr, tag, fokus,
   start, lektion, durchgang}`.
2. **Rechnen, nicht raten** — `e = (heute − 2026-09-08).days`:
   - `lektionen/<heute>.json` existiert schon → **nichts schreiben**, direkt zu Schritt 4
   - sonst → **Lektionstag** (jeder Tag ist einer), weiter mit Schritt 3
   - ist heute **Samstag**, bekommt die Lektion zusätzlich den `probe`-Block
3. Neuen Zustand aus dem **heutigen Datum** berechnen — `t = (heute − 2026-09-11).days`:
   - **Ist `t` ungerade → Übungstag.** Keine Datei schreiben, weiter mit Schritt 4.
   - **Etappe 1 (bis einschließlich 31.01.2027), `t` gerade:**
     `lektion` = `t // 2 + 1` (1 … 72) · `etappe` = `"B1"` · `gesamt` = `29` · `takt` = `2`
     `themaBlock` = `t // 4 + 1` (1 … 29) · `themenTag` = `(t // 2) mod 2 + 1` (**1 oder 2**)
     `grammatikNr` = `themaBlock` · `grammatik` = das Thema dazu aus der Liste oben
     `themaNr` = `((themaBlock − 1) mod 16) + 1` · `thema` = das Thema dazu
     `start` = `"2026-09-11"` · `themenStart` = `"2026-09-11"` · **kein `durchgang`**, **keine `runde`**
   - **Ab `t >= 116` (also ab dem 05.01.2027): Wiederholungsphase.** Kein `themaBlock`, kein
     `grammatikNr`; stattdessen `phase: "Wiederholung"` und `grammatik` = das Thema, das
     wiederholt wird (das schwächste aus den Probeprüfungen und ihren Texten). `thema` frei
     wählbar aus den 16 Bereichen.
   - **Der `themenTag` bestimmt den Zuschnitt der Lektion** (entdecken / anwenden — siehe Tabelle
     oben). Bei `t < 0` gibt es noch nichts zu schreiben.
   - **Etappe 2 (danach):** `lektion` weiterzählen, `etappe` = `"B2"`, `gesamt` = `16`,
     `durchgang` = `((lektion − 1) // 16) + 1`, `start` = der Starttag der Etappe 2.
   - immer: `woche` = `e // 7 + 1` (nur Anzeige) · `tag` = heutiger Wochentag auf Deutsch ·
     `fokus` = `REIHE[(lektion − 1) mod 5]`
   - **Kein `bisPruefung`.** Es gibt keinen Termin.
   Dann `deutsch-taeglich/lektionen/<YYYY-MM-DD>.json` schreiben — Struktur **exakt** wie in
   der neuesten vorhandenen **Lektion vom gleichen Typ** (volle Lektion bzw. reine
   Probeprüfung), gleiche Block- und Feldnamen, nur neuer Inhalt.
4. `python3 deutsch-taeglich/build.py`
5. **ERST COMMITTEN, DANN VERÖFFENTLICHEN.**
   `git add -A && git commit && git pull --rebase origin <branch> && git push -u origin <branch>`

   **Diese Reihenfolge ist am 10.09.2026 bewusst umgedreht worden.** Vorher stand der Commit
   hinter dem Publish — und genau deshalb ist er **acht Mal** ausgefallen (31.08., 01.09.,
   02.–04.09., 05.09., 07.09., 09.09., 10.09.): Die Routine veröffentlichte die Lektion, brach
   danach ab oder lief in ein Limit, und die Lektion lag nur noch im Artifact. Jedes Mal musste
   sie von Hand aus dem veröffentlichten HTML zurückgeholt werden.

   **Der Publish ist der Schritt, der schiefgehen darf — der Commit nicht.** Ist die Lektion
   committet, ist sie sicher; ein fehlender Publish wird beim nächsten Lauf von selbst
   nachgeholt. Umgekehrt gilt das nicht.
6. Veröffentlichen: erst `Artifact` mit `action:"read"` auf die URL oben (sonst wird der
   Publish als veraltet abgelehnt), dann publish mit `file_path deutsch-taeglich/index.html`
   und derselben `url`. Danach **`deutsch-taeglich/wortschatz.html`** mit ihrer eigenen `url`
   mitveröffentlichen — sie ist beim Build neu entstanden.
7. `git status` muss sauber sein. Ist er es nicht, war Schritt 5 unvollständig — nachholen.
8. **Nachweisen, nicht annehmen.** Nach dem Publish noch einmal `Artifact action:"read"` auf
   die Deutsch-täglich-URL, dann:

   ```bash
   python3 deutsch-taeglich/pruefen.py <die gespeicherte artifact-…html>
   ```

   Das Skript prüft neun Dinge und endet mit Exitcode 0 nur, wenn alle neun stimmen: die Datei
   liegt im Arbeitsbaum · git verfolgt sie · sie ist committet · `origin/<branch>` steht auf
   demselben Commit · der Inhalt im Commit ist derselbe wie auf der Platte · das HTML enthält
   `LEKTIONEN` · das heutige Datum steht darin · und Seite und Repo sind **Wort für Wort
   identisch**. Weicht etwas ab, nennt es den Block. **Erst bei Exitcode 0 gilt der Tag als
   fertig** — vorher wird ihr nicht gemeldet, die Lektion sei da.

   An einem Übungstag sagt das Skript selbst, dass es nichts nachzuweisen gibt.

### Schritt 0 und Schritt 8 gehören zusammen — ihre Anweisung vom 21.09.2026

> *„il faut toujours la publier dans le dépôt et verifier si elle as été publier"*

**Am 21.09.2026 ist der Fehler zum neunten Mal passiert** (nach dem 31.08., 01.09., 02.–04.09.,
05.09., 07.09., 09.09., 10.09.): Die 5:30-Routine hat die Lektion 6 veröffentlicht und nie
committet. Diesmal kam ein zweiter Schaden dazu: Weil **Schritt 0 übersprungen** wurde, war
nicht aufgefallen, dass es die Lektion schon gab — und es entstand **eine zweite Lektion für
denselben Tag**. Aufgelöst wurde es zugunsten der veröffentlichten Fassung; die zweite liegt in
der Historie von Commit `5bf7deb`.

**Daraus folgt eine Klammer, die nicht aufgeht:**

| | |
|---|---|
| **Schritt 0 — vor dem Schreiben** | `Artifact action:"read"`, `LEKTIONEN` ansehen. Steht das **heutige** Datum schon darin, wird **nichts Neues geschrieben** — die Lektion wird ins Repo zurückgeholt, geprüft und committet. Das ist Regel 0, nur eine Stufe früher: **Regel 0 gilt nicht nur für die Datei in `lektionen/`, sondern auch für die Lektion im Artifact.** |
| **Schritt 8 — nach dem Publish** | `pruefen.py`. Exitcode 0 oder der Tag ist nicht fertig. |

**Die zwei Sätze, die dabei nie wieder verwechselt werden dürfen:** „Ich habe sie
veröffentlicht" heißt **nicht** „sie ist gesichert". Gesichert ist sie, wenn sie im Commit auf
`origin` liegt. Und „ich habe sie committet" heißt **nicht** „sie ist auf ihrer Seite". Beides
wird einzeln nachgewiesen, mit dem Skript, nicht aus dem Gedächtnis.

### Die Ursache der neun Ausfälle — gefunden am 23.09.2026

> **Überholt am 25.09.2026:** Die Erklärung unten war unvollständig. Die eigentliche Ursache
> war, dass die Routine-Sitzungen **kein Repo angehängt** hatten und nie pushen konnten —
> siehe „Die eigentliche Ursache aller zehn Ausfälle" weiter unten.

Sie fragte: *„mais pourquoi cela avais échouer"*. Die Antwort stand nicht im Repo, sondern **in
der Routine selbst** (`trig_016JhNDqnRTPczpcX5TPsGi3`, täglich `30 3 * * *` UTC).

**Ihr Prompt war seit dem 26.08.2026 nicht mehr geändert worden.** Alles, was seitdem in dieser
Datei beschlossen wurde, kam bei ihr nie an. Der alte Text (gesichert in
`deutsch-taeglich/routine/prompt-alt-2026-08-26.md`) verlangte unter anderem:

| Der alte Prompt sagte | `CLAUDE.md` sagt seitdem |
|---|---|
| **erst veröffentlichen (Schritt 3), dann committen (Schritt 4)** | **erst committen, dann veröffentlichen** — seit 10.09. |
| **jeden Tag** eine Datei, 5-Tage-Zyklus mit `satzbau` | **jeden zweiten Tag**, 29 Themenblöcke, kein `satzbau` |
| Diktat jeden zweiten Tag, **Niveau B2** | Diktat in jeder Lektion, **B1** |
| kein Schritt 0, kein Nachweis | Schritt 0 retten, Schritt 8 `pruefen.py` |

Die Routine bekam also **zwei widersprüchliche Anleitungen** — ihren Prompt und `CLAUDE.md` —
und musste jeden Morgen raten, welche gilt. Die Reihenfolge „erst publizieren, dann committen"
aus dem alten Prompt erklärt die Ausfälle vom 31.08. bis 21.09. vollständig.

**Am 23.09.2026 lief sie um 05:34 Berlin, 14 Minuten lang, und meldete „SUCCEEDED"** — aber es
landete **nichts** auf `origin` und **nichts** auf der Seite. „SUCCEEDED" heißt nur, dass die
Sitzung ohne Absturz endete, nicht, dass eine Lektion entstanden ist. **Was sie in diesen 14
Minuten genau getan hat, ist nicht einsehbar** — das Protokoll der Sitzung ist von hier aus nicht
lesbar. Das nicht als geklärt ausgeben.

**Neuer Prompt seit dem 23.09.2026:** `deutsch-taeglich/routine/prompt.md` — kurz, verweist für
alle Inhalte auf `CLAUDE.md`, und legt nur die Reihenfolge fest: retten → rechnen → schreiben →
bauen → **committen** → **veröffentlichen** → **`pruefen.py`**. **Regel ab jetzt:** Wird der
Ablauf hier geändert, wird **am selben Tag** geprüft, ob `prompt.md` und die Routine noch dazu
passen. Eine Anweisung, die nur in `CLAUDE.md` steht, erreicht die 5:30-Routine nur, wenn ihr
Prompt sie dorthin schickt.

### Der zehnte Ausfall — 25.09.2026, und das Netz dagegen

**Trotz des neuen Prompts ist es am 25.09.2026 wieder passiert.** Die Routine lief
05:34–05:43 Berlin, meldete „SUCCEEDED" — und auf `origin` und auf der Seite war **nichts**.
Aufgefallen ist es **ihr**, nicht uns: *„pourquoi le täglisch Deutcg ne continue pas ?"*
Lektion 8 wurde von Hand geschrieben (Commit `3bd641d`) und mit `pruefen.py` nachgewiesen.

**Was sichtbar ist** (aus den Sitzungsdaten, nicht aus dem Protokoll): rund **54 000
Ausgabe-Token** — also sehr wahrscheinlich die ganze Lektion — und **kein einziger Commit**.

### Die eigentliche Ursache aller zehn Ausfälle — gefunden am 25.09.2026

**Die Routine-Sitzungen hatten nie das Repository angehängt.** Die Sitzung vom 25.09. zeigt in
ihren Daten **keine `sources` und keine `outcomes`** — die Hauptsitzung dagegen hat beides
(Repo + Branch mit Push-Recht). Eine Routine mit „frischer Sitzung pro Lauf" startet ohne Repo;
sie konnte das öffentliche Repo höchstens lesen und das Artifact veröffentlichen (dafür braucht
es kein Git), aber **nie pushen**.

**Der Beweis im Log:** Seit dem 29.08.2026 (so weit reicht der Klon) stammen **alle 184
Commits** auf dem Branch aus **einer einzigen Sitzung** — der Hauptsitzung. **Keine einzige
Lektion wurde je von der Routine gepusht.** Jede Lektion in `lektionen/` ist von Hand gerettet
oder geschrieben worden. Das erklärt alle zehn Ausfälle vollständig — auch die neun, die am
23.09. dem alten Prompt zugeschrieben wurden. **Der alte Prompt war falsch, aber er war nicht
die Ursache;** die Reihenfolge „erst committen" hätte ohne Push-Recht nichts gerettet.

**Die Reparatur, auf ihre Anweisung** *„reparte tout afin que cela ne se répète pas"*:

| | |
|---|---|
| **Routine-Sitzung mit Repo** | `session_01N2nNNcM7V6vRXgfzwcRS2h` („🇩🇪 Deutsch täglich — Routine-Sitzung (mit Repo)"), angelegt mit Repo **und** `outcome_branch` = unser Branch. **Push getestet:** Commit `a697d01` „Routine-Sitzung: Push-Test" kam aus ihr. |
| **5:30** | `trig_01XoXWWfZfjRZUdjhbhyUjDK`, `CRON_TZ=Europe/Berlin 27 5 * * *`, feuert **in diese Sitzung** (nicht mehr in eine frische). Arbeitet `routine/prompt.md` ab. |
| **Kontrolle 07:10** | `trig_01E2xpXSBNKDg1VAuXSMCjjL`, `CRON_TZ=Europe/Berlin 10 7 * * *`, **dieselbe Sitzung**, arbeitet `routine/kontrolle.md` ab: `pruefen.py`, Exit 0 → nichts tun, sonst nachholen. |
| **Sicherungscommit** | `routine/prompt.md`: Lektions-JSON **sofort nach dem Schreiben** committen und pushen, vor dem Build. Nie mit einer Frage enden. |
| **alte Routine** | `trig_016JhNDqnRTPczpcX5TPsGi3` ist **ausgeschaltet, nicht gelöscht** (Historie bleibt). **Nicht wieder einschalten** — sie hat kein Repo. |

**Regel ab jetzt:** Eine Routine, die committen soll, feuert **in eine Sitzung mit
angehängtem Repo und Branch** — nie in eine frische Sitzung ohne `sources`. Wer eine neue
Routine anlegt, prüft das mit einem Push-Test, **bevor** er sie für fertig erklärt.

**Ergebnis 27.09.2026 (Lektion 9):** Das **Sichern** hat funktioniert — die Routine-Sitzung hat
die Lektion selbst gepusht (`0d5d0c4` Sicherung, `033fcb0` Build). Das **Veröffentlichen** nicht:
Die Sitzung hing an **„Waiting on permission: Artifact"**. Eine Sitzung, die von hier aus
angelegt wird, erbt den Modus `default`; `auto` ist von hier aus verboten, und auch
`extra_allowed_tools: ["Artifact"]` hilft nicht (am selben Tag getestet, ebenfalls blockiert).
Lektion 9 wurde von Hand veröffentlicht und mit `pruefen.py` nachgewiesen.

### Seit dem 27.09.2026: zwei Routinen, zwei Aufgaben

Eine Sitzung **mit Repo** kann pushen, aber nicht ohne Genehmigung veröffentlichen. Eine
**frische** Routine-Sitzung läuft in `auto` und kann veröffentlichen, hat aber kein Repo zum
Pushen. Also getrennt:

| Zeit (Berlin) | Routine | Sitzung | Aufgabe |
|---|---|---|---|
| **05:27** | `trig_01VRtDx16gERnHrg4kP8fNEc` (seit 03.10.2026, mit Pausen; der alte `trig_012qYcB2ikqi4b1a7r2iFKBZ` ist **aus**, nicht gelöscht) | `session_01QDve65qv6wNYfYhzvKYct3` (Repo + Branch, Push getestet: `0ffb703`) | schreiben → **Sicherungscommit** → build → push. **Benutzt `Artifact` überhaupt nicht** — auch Lesen hing am 27.09. an einer Genehmigung. Schritt 0 (retten) entfällt dort, weil die 06:10-Routine nie eine Lektion schreibt, die nicht schon im Repo liegt. |
| **06:10** | `trig_01KgKkk4N3ZASV42ErFjhbHz` | frisch pro Lauf, `auto` | öffentliches Repo klonen → build → **beide Seiten veröffentlichen** → `pruefen.py`. **Schreibt nie eine Lektion**, pusht nie. Fehlt an einem Lektionstag die JSON, meldet sie ⚠️ per Push. |

**Getestet am 27.09.2026 abends:** Die 06:10-Routine lief in `auto`, hat beide Seiten
veröffentlicht, `pruefen.py` danach 9/9. Der erste **echte** Doppellauf ist der 28.09. (Übungstag)
bzw. 29.09. (Lektion 10) — erst dann ist es bewiesen.

**Gelöscht bzw. aus:** `trig_01XoXWWfZfjRZUdjhbhyUjDK` und `trig_01E2xpXSBNKDg1VAuXSMCjjL`
(beide feuerten in `session_01N2nNNcM7V6vRXgfzwcRS2h`, die am Publish hing — gelöscht, weil ein
Prompt nur aus der eigenen Sitzung geändert werden darf). `trig_016JhNDqnRTPczpcX5TPsGi3` bleibt
aus. **Der Prompt einer Routine lässt sich nur aus der Sitzung ändern, in die sie postet** — von
woanders: löschen und neu anlegen (Name, Zeit und Ein/Aus gehen überall).

**Regel 0 gilt für die Kontrolle genauso:** Liegt `lektionen/<heute>.json` schon da, wird sie
nicht überschrieben. Die Kontrolle ist ein Netz, keine zweite Autorin.

### Der Wochenrhythmus — kein Grammatik-Zyklus mehr

**Die alten 13 Grammatikthemen sind abgeschafft.** Deutsch täglich folgt jetzt der Prüfung
selbst. **Jede Lektion gehört einem der 16 telc-Themen aus Anhang T** — `themaNr = lektion − 1`,
gedeckelt auf 16 — und **jeder dritte Kalendertag** ist ein Lektionstag. Das Thema hängt also an
der **Lektionsnummer**, nicht mehr an der Kalenderwoche.

**Die Fokus-Rotation.** Der Fokus hängt **nicht am Wochentag**, sondern an der **Nummer der
Lektion**, und läuft im Kreis:

`Leseverstehen → Hörverstehen → Sprachbausteine → Schriftlicher Ausdruck → Mündlicher Ausdruck`

```
t          = (heute - 2026-09-11).days
Lektionstag  ⇔  t gerade und t >= 0
lektion    = t // 2 + 1        # 1 … 72
themaBlock = t // 4 + 1        # 1 … 29, je zwei Lektionen
fokus      = REIHE[(lektion - 1) mod 5]
```

Etappe B1: Lektion 1 (11.09.) Lesen · 2 (13.09.) Hören · 3 (15.09.) Grammatik im Text ·
4 (17.09.) Schreiben · 5 (19.09.) Sprechen **+ Probeprüfung** · 6 (21.09.) wieder Lesen …

**Wichtig: Fokus und Thema laufen absichtlich auseinander.** Der Fokus wechselt mit **jeder
Lektion**, das Grammatikthema nur mit **jedem zweiten Block**. Innerhalb eines Themas übt sie
dieselbe Regel also in **zwei verschiedenen Fertigkeiten** — zum Beispiel einmal im Schreiben und
einmal im Hören. Genau das verankert eine Regel.

Der Block `zyklus` sieht ab Lektion 1 so aus:

```json
"zyklus": {"woche": 1, "gesamt": 29, "etappe": "B1", "takt": 2,
           "thema": "Angaben zur eigenen Person", "themaNr": 1,
           "grammatik": "Verbstellung und Satzklammer", "grammatikNr": 1,
           "themaBlock": 1, "themenTag": 1,
           "tag": "Freitag", "fokus": "Leseverstehen",
           "start": "2026-09-11", "themenStart": "2026-09-11", "lektion": 1}
```

Und in der Januarphase (ab dem 05.01.2027):

```json
"zyklus": {"woche": 18, "gesamt": 29, "etappe": "B1", "takt": 2,
           "phase": "Wiederholung", "thema": "…", "themaNr": …,
           "grammatik": "Adjektivdeklination — Wiederholung",
           "tag": "Freitag", "fokus": "Schriftlicher Ausdruck",
           "start": "2026-09-11", "themenStart": "2026-09-11", "lektion": 59}
```

**Kein `bisPruefung`-Feld mehr.** Wo es in alten Lektionen noch steht, bleibt es stehen;
neu geschrieben wird es nicht.

### Die Übungstage — nur noch die Rückfalllösung

**Seit dem 08.09.2026 sind Übungstage nicht mehr Teil des Plans** (jeder Tag hat eine Lektion).
Der ganze Mechanismus bleibt aber erhalten und funktioniert unverändert: Fällt ein 5:30-Lauf aus
oder überspringt sie einen Tag, baut die Vorlage aus dem leeren Tag von selbst einen Übungstag
mit der letzten Lektion. Nichts daran ändern. Was unten steht, gilt für diesen Fall weiter.

Sie hat sich beschwert, als der Übungstag noch ein Kasten **über** der Lektion vom Vortag war:
*„On ne peut pas migrer entre la leçon de hier et les exercices d'aujourd'hui. Et les exercices
doivent être que les exercices et non de leçon."* Beides ist behoben — **ohne dass eine Datei
für den Übungstag entsteht.** Die Vorlage baut ihn selbst.

**Ein Übungstag ist ein eigener Tag.** `baueTage()` im Template geht vom ältesten Lektionsdatum
bis heute und legt für jeden Tag ohne Lektionsdatei einen Eintrag `{typ:'uebung', datum, l}` an,
wobei `l` die **letzte vorangegangene Lektion** ist. Daraus folgt:

- In der Datumsleiste steht der Übungstag als **eigener Knopf** (gestrichelt, mit ✎).
  Zwischen Lektion und Übungstag wird ganz normal hin- und hergeblättert.
- `AKT_DATUM` ist das Datum **des Übungstags**, nicht das der Lektion. Ihre Antworten von heute
  liegen also unter eigenen `localStorage`-Schlüsseln — sie fängt wirklich mit leeren Feldern an.

**Und es sind nur Übungen — mit zwei Ausnahmen.** `renderUebungstagSeite(l, datum)` zeigt:
**`vokabeln`** · `deklination` · `lesen` **mit `{nurUebungen:true}`** · `training` ·
**`leben`** · `telc` · `diktat` · `uebersetzung`. **Nicht** dabei: `verb`, `wortschatz`, `grammatik`, `aussprache` — das
ist Lernstoff und gehört dem Lektionstag.

**Warum `vokabeln` doch dabei ist:** Am 09.09.2026 hat sie gesagt, es gebe keinen Wortschatz in
Deutsch täglich — sie hatte an einem Tag ohne Lektion genau diese Seite vor sich. Vokabeln sind
kein Lernstoff zum Nachlesen, sondern das, was **Wiederholung braucht**. Sie bleiben.

Das Flag `nurUebungen` in `renderLesen` lässt nur die Aufgaben stehen: der Text steht
**zugeklappt** in einem `<details>` („erst aufklappen, wenn du nicht weiterkommst"), und
Vokabelchips, Redemittel, die **Wortschatztabelle**, die Einleitungen, die Grammatik-`regel`,
`imText` und der `tipp` fallen weg. Die *Aufgaben* aus `wortschatz`, `grammatik` und
`konnektoren` bleiben.

**Wenn sie an einem Übungstag etwas schickt**, wird es korrigiert wie immer — Deklinationsfehler
dem **Kettenglied**, alles andere der **Baustelle** zuordnen.

### Die 16 Wochen — ein telc-Thema pro Woche

Start: **Samstag, 05.09.2026.** Reihenfolge = Anhang T des Handbuchs. Eine „Woche" sind hier
sieben Tage ab dem Starttag, nicht Montag bis Sonntag.

| Woche | Zeitraum | Thema |
|---|---|---|
| 1 | 05.09.–11.09. | T1 Angaben zur eigenen Person |
| 2 | 12.09.–18.09. | T2 Der menschliche Körper, Gesundheit und Körperpflege |
| 3 | 19.09.–25.09. | T3 Wohnen |
| 4 | 26.09.–02.10. | T4 Orte |
| 5 | 03.10.–09.10. | T5 Tägliches Leben |
| 6 | 10.10.–16.10. | T6 Essen und Trinken |
| 7 | 17.10.–23.10. | T7 Erziehung, Ausbildung, Lernen |
| 8 | 24.10.–30.10. | T8 Arbeit und Beruf |
| 9 | 31.10.–06.11. | T9 Geschäfte, Handel, Konsum |
| 10 | 07.11.–13.11. | T10 Dienstleistungen |
| 11 | 14.11.–20.11. | T11 Natur und Umwelt |
| 12 | 21.11.–27.11. | T12 Reise und Verkehr |
| 13 | 28.11.–04.12. | T13 Freizeit und Unterhaltung |
| 14 | 05.12.–11.12. | T14 Medien und moderne Informationstechniken |
| 15 | 12.12.–18.12. | T15 Gesellschaft, Staat, Regierung |
| 16 | 19.12.–25.12. | T16 Beziehungen zu anderen Menschen und Kulturen |

**Die Datumsspalte ist nur noch eine Erinnerung an Durchgang 1.** Seit dem 08.09. hängt das Thema
an der **Lektionsnummer**, nicht am Datum: `themaNr = lektion − 1`. Nach Lektion 17 fängt
Durchgang 2 mit T1 wieder an, härter — und Durchgang 3 besteht aus ganzen Prüfungsteilen unter
Zeit, jedes Mal eine vollständige E-Mail in 30 Minuten mit Uhr.

**Wichtig:** Pflegebeispiele sind erlaubt und sogar prüfungskonform, aber sie dürfen die Woche
nicht kapern. In der Woche „Natur und Umwelt" geht es um Natur und Umwelt — nicht um die
Station. Sie braucht Wortschatz aus **allen sechzehn** Bereichen, besonders für die Diskussion
in Teil 2 der Mündlichen Prüfung.

### Grammatik — Thema der Woche, nicht mehr Rückgrat

Die B2-Grammatik läuft weiter, aber als **Grammatik der Woche** — eine pro Woche, in jeder
Lektion der Woche im `grammatik`-Block, und im Schwerpunkt an dem Lektionstag, dessen Fokus
**Sprachbausteine** ist. Reihenfolge:

1. Verbstellung und Satzklammer · 2. Nebensätze (weil, obwohl, damit, dass, wenn/als) ·
3. Relativsätze, auch mit Präposition und was/wo · 4. Konnektoren (kausal, konzessiv,
konsekutiv, final, adversativ) · 5. Zweiteilige Konnektoren · 6. Passiv in allen Zeiten und
mit Modalverben · 7. Passiversatzformen (sein + zu, sich lassen, -bar, man) ·
8. Konjunktiv II · 9. Konjunktiv I und indirekte Rede · 10. Verben mit festen Präpositionen
und da-/wo-Komposita · 11. Nominalisierung und Verbalisierung · 12. Partizipien als Adjektive
und erweiterte Partizipialattribute · 13. Subjektive Modalverben und Vermutungen ·
14. n-Deklination und Adjektivdeklination · 15. Infinitivsätze mit zu, um…zu, ohne…zu,
statt…zu · 16. Temporale Konnektoren und Zeitenfolge (nachdem, bevor, während, seit, sobald).

Außerdem gilt an jedem Tag: Grammatikfehler in ihren freien Texten werden **korrigiert und
benannt**, egal welcher Wochentag ist — auch an Übungstagen. „Formale Richtigkeit" wird beim
Schreiben und beim Sprechen mitbewertet.

### Die Probeprüfung — Samstag 22:00

**Die 5:30-Routine schreibt sie am Samstagmorgen mit.** Seit dem 08.09.2026 ist **jeder** Tag
ein Lektionstag, also ist der Samstag **immer** eine volle Lektion **plus** den Block `probe` —
Struktur wie `telc`, plus die Felder `punkte` für die erreichbare Punktzahl und `dauer` für die
Bearbeitungszeit. Reine Probeprüfungs-Dateien ohne `verb`, `lesen`, `diktat` gibt es nicht mehr.
An allen anderen Tagen: keinen `probe`-Block schreiben.

**Die erste Probeprüfung ist der 19.09.2026** — der erste Samstag, der zugleich Lektionstag ist.
Am Starttag 11.09. gibt es bewusst keine: Es ist noch nichts da, was man prüfen könnte.

Die Seite **verschließt den Block bis Samstag 22:00 Uhr** und zeigt bis dahin nur einen Kasten
mit Countdown. Das ist Absicht: Die Probeprüfung soll unter echten Bedingungen entdeckt werden.
Es gibt einen Knopf zum vorzeitigen Öffnen, aber die Voreinstellung ist zu.

Aufbau einer Probeprüfung — **verkleinert, aber im echten Format und mit echten Punktwerten**:

| Teil | Aufgaben | Punkte |
|---|---|---|
| Leseverstehen | 2 Zuordnungen (5 P) + 2 Multiple-Choice mit 3 Optionen (5 P) | 20 |
| Sprachbausteine | 4 Multiple-Choice Grammatik + 4 Lexik-Zuordnungen (1,5 P) | 12 |
| Hörverstehen | Diktattext + 4 **Richtig-Falsch**-Aufgaben (5 P) | 20 |
| Schriftlicher Ausdruck | eine halbformelle E-Mail, **vier Leitpunkte**, mindestens 150 Wörter, **30 Minuten mit Uhr** | 45 |
| Mündlicher Ausdruck | eine Aufgabe aus Teil 1, 2 oder 3, laut vorsprechen | 25 |
| **gesamt** | | **122** |

Am Ende jeder Probeprüfung: die **60-%-Marke** nennen (73 von 122) und daran erinnern, dass
in der echten Prüfung **beide** Teile getrennt 60 % brauchen. Die Themen der Probeprüfung
kommen aus der Woche, die gerade zu Ende geht, plus Wiederholung aus früheren Wochen.

Alle vier Probeprüfungen einmal (also jede vierte) statt der kleinen
Probeprüfung einen **kompletten Subtest in Originallänge** aus dem Übungstest in
`deutsch-taeglich/telc-quellen/uebungstest/` — mit der echten Audiodatei fürs Hörverstehen.

### Die Blöcke `telc` und `probe`

Beide haben die Struktur des Blocks `training` (Feldnamen `titel`, `ziel`, `fr`, `aufgaben`
mit `typ`/`frage`/`loesung`/`hinweis`, `tipp`), plus:

- `teile` — welche Prüfungsteile trainiert werden, aus: `Leseverstehen`, `Sprachbausteine`,
  `Hörverstehen`, `Schriftlicher Ausdruck`, `Mündlicher Ausdruck`.
- `pruefungsziel` — ein bis zwei Sätze: was heute genau geübt wird und wofür es Punkte gibt.
- optional `text` — der Lese- oder Hörtext, wenn einer gebraucht wird.
- nur in `probe`: `punkte` (erreichbare Punktzahl) und `dauer`.

Der `telc`-Block trägt jetzt den **Schwerpunkt des Tages** — er ist nicht mehr ein Anhängsel
des Trainings, sondern der Hauptteil. Der `training`-Block bleibt für Grammatik- und
Wortschatzübungen, die auf den Tagesfokus vorbereiten.

**Wichtig, weil ich es einmal falsch hatte:**
- Der Schriftliche Ausdruck ist **kein formeller Brief an die Praxisanleiterin**, sondern eine
  **halbformelle E-Mail an eine Firma, Person oder ein Büro als Antwort auf eine Anzeige**,
  mit **vier Leitpunkten** und **mindestens 150 Wörtern**.
- Die Mündliche Prüfung enthält **keine Präsentation**. Die drei Teile sind
  *Über Erfahrungen sprechen*, *Diskussion*, *Gemeinsam etwas planen* — Gespräch zu zweit.
- Die Aufgabentypen im Hörverstehen sind **alle Richtig-Falsch**.
- Multiple-Choice hat in dieser Prüfung immer **genau drei Optionen**.

**Hörverstehen — die Seite spielt jetzt selbst ab.** Steht im `telc`-Block `Hörverstehen` in
`teile`, rendert die Vorlage **über den Aufgaben** einen Hörtext-Player: zweimal vorgelesen,
Tempo wählbar, der Text bleibt verborgen, bis sie ihn aufklappt. Der Player nimmt `telc.text`,
und wenn es den nicht gibt, den **Diktattext**. Deshalb an Hörverstehen-Tagen:
Richtig-Falsch-Aufgaben zum Diktattext stellen und den Text **nicht** zusätzlich in `telc.text`
wiederholen — sonst steht er doppelt da.

Die **echte telc-Originalaufnahme** liegt auf einer eigenen Seite:
`deutsch-taeglich/hoerverstehen.html` →
`https://claude.ai/code/artifact/fb2c751b-a84b-42e6-b19a-1bfc6fc6d4b3` (Favicon 🎧).
Sie enthält das Audio des Übungstests 1, die zwanzig Originalaufgaben, die Auswertung nach den
echten Punktwerten (75) und die Transkription. Gebaut wird sie mit
`python3 deutsch-taeglich/build-hoerverstehen.py` aus `hoerverstehen-src.html` und
`telc-quellen/uebungstest/hoerverstehen-web.mp3`; die erzeugte Datei ist 7 MB groß und steht in
`.gitignore` — **vor jedem Publish dieser Seite erst neu bauen.**

**Und noch etwas, das schiefgegangen ist:** Am 31.08. und am 01.09. lag die Lektion nur auf der
veröffentlichten Seite, nicht im Repo. Ein Build hätte sie gelöscht. Deshalb **vor** dem Build
prüfen, ob die neueste Lektion im Artifact neuer ist als die neueste Datei in `lektionen/` —
und wenn ja, sie erst aus dem Artifact zurückholen. Und: **immer committen und pushen**, nicht
nur veröffentlichen.

### Der Block `vokabeln` — Pflicht in jeder Lektion, 15–18 Wörter

**Am 09.09.2026 hat sie sich beschwert:** *„Il n'y a pas de vocabulaire dans le Deutsch
täglich"* — und danach: *„je veux que ce soit là, afin que je puisse bien étudier la langue au
niveau B1 chaque jour."*

Sie hatte recht, und zwar aus zwei Gründen: Der Block `wortschatz` ist nur **ein** Ausdruck, und
die Wörterliste steckte versteckt im `lesen`-Block. Dazu kam: An dem Morgen war die 5:30-Routine
nicht gelaufen, also sah sie die **Übungstagseite** — und die hatte gar keinen Wortschatz.

Beides ist behoben. **Jede Lektion hat jetzt einen eigenen Block `vokabeln`**, und er wird
**auch an Übungstagen gerendert** (Wortschatz ist genau das, was wiederholt werden muss).

**Aufbau:**

```json
"vokabeln": {
  "titel": "Beim Arzt und mit dem eigenen Körper",
  "thema": "Der menschliche Körper, Gesundheit und Körperpflege",
  "fr": "…  eine Zeile, wie sie damit arbeiten soll",
  "woerter": [
    {"de": "die Erkältung, -en", "fr": "le rhume", "wortart": "Nomen",
     "beispiel": "Der Arzt stellte fest, dass es eine starke **Erkältung** war.",
     "beispielFr": "Le médecin a constaté que c'était un gros rhume."}
  ],
  "aufgabe": {"frage": "…", "hinweis": "…", "muster": "…"},
  "tipp": "…"
}
```

**Regeln, die nicht verhandelbar sind:**

- **15–18 Wörter** pro Lektion. Weniger ist zu wenig für B1 (rund 1100 neue Wörter von A2 aus),
  mehr behält niemand an einem Tag.
  **Die Zahl 1100 ist am 19.09.2026 nachgeprüft worden** und stammt aus den offiziellen
  Wortlisten: Goethe-/ÖSD-Zertifikat **A2 ≈ 1300**, **B1 ≈ 2400 lexikalische Einheiten**
  (Vorwort der B1-Wortliste, Goethe-Institut/ÖSD 2016, kumulativ ab A1). **Internetquelle, nicht
  ihre Unterlagen.** Gerechnet: 72 Lektionen × 15–18 = **1080–1296** Wörter aus `vokabeln`, dazu
  12–14 pro Lektion aus `lesen.wortschatz`; nach den ersten fünf Lektionen sind es **115
  verschiedene** Wörter, hochgerechnet rund **1650**. **Die Menge stimmt also — die Deckung
  nicht geprüft**, denn die Auswahl folgt den 16 telc-Themenbereichen, nicht der Goethe-Liste.
  Das ist ein bekannter offener Punkt und wird nicht als „B1-Wortschatz abgedeckt" ausgegeben.
- **Nomen immer mit Artikel und Plural**: `die Erkältung, -en` · `das Fieber (nur Singular)` ·
  `die Praxis, die Praxen`. **Ohne Genus kein Kasus** — das ist Baustelle 2.
- **Unregelmäßige Verben mit allen Stammformen**: `einnehmen (nimmt ein, nahm ein, hat
  eingenommen)`.
- `wortart` ist **Nomen**, **Verb**, **Adjektiv** oder **Ausdruck** — die Vorlage färbt danach.
- **Jedes Wort braucht einen `beispiel`-Satz**, möglichst aus dem Text der Lektion oder mit der
  Grammatik des Tages, und dazu `beispielFr`. Ein Wort ohne Satz bleibt nicht hängen.
- Der Wortschatz kommt aus dem **Themenbereich der Lektion** (`themaNr`), nicht querbeet.
- Die `aufgabe` lässt sie **fünf eigene Sätze** bilden — über sich selbst, nicht über die Figur
  des Textes.

**Was die Vorlage daraus macht:** eine Liste mit Vorlesen-Knopf pro Wort (🔊), vier Schaltern
(*Alles zeigen · Deutsch verdecken · Französisch verdecken · Mischen*), einem Häkchen
**✓ gewusst** pro Wort (in `localStorage`, überlebt das Schließen der Seite) und einem Zähler
„x von y gewusst". Verdeckte Wörter deckt ein Klick einzeln auf.

### Der Block `leben` — Pflicht in jeder Lektion: was sie damit heute wirklich tut

**Am 09.09.2026 hat sie gesagt:** *„Et aussi apprendre les choses de la VIE, comment utiliser ce
que j'apprends dans la vie quotidienne. Tout."*

Deshalb hat jede Lektion einen Block `leben`. Er nimmt die Grammatik und die Vokabeln des Tages
und stellt sie in **eine echte Situation** ihres Alltags in Deutschland. Kein Lehrbuchdialog,
sondern die Sätze, die sie **wirklich** braucht — und, genauso wichtig, **die Sätze, die sie hören
wird**. Das Verstehen der Antwort ist das eigentliche Problem, nicht das eigene Sprechen.

```json
"leben": {
  "wo": "Beim Arzt anrufen",
  "titel": "Einen Termin machen — am Telefon, auf Deutsch",
  "fr": "…",
  "situation": "…  zwei Sätze: wer bist du, was willst du",
  "warum": "…  warum genau das im Alltag zählt",
  "dusagst":  [{"de": "…", "fr": "…"}],
  "duhoerst": [{"de": "…", "fr": "…"}],
  "rettung":  ["Können Sie das bitte wiederholen?", "…"],
  "fallen":   [{"falsch": "…", "richtig": "…", "warum": "…"}],
  "heute": "…  ein Auftrag, den sie heute wirklich erledigt"
}
```

**Regeln:**

- **`dusagst` 6–8 Sätze, `duhoerst` 5–6 Sätze** — beide mit französischer Zeile. Die Vorlage
  stellt sie in zwei Spalten nebeneinander, jede Zeile mit Vorlese-Knopf.
- **`rettung` 4–5 Sätze**, immer dabei: *Können Sie das bitte wiederholen? · Können Sie bitte
  langsamer sprechen? · Wie schreibt man das?* Diese Sätze sind wichtiger als perfekte Grammatik.
- **`fallen` 2–3 Stück**, jede einer **Baustelle** zugeordnet — bevorzugt falsche Freunde
  (*einen Termin nehmen*), Kasus und feste Präpositionen.
- **`heute` ist ein echter Auftrag**, kein Übungssatz: anrufen, fragen, ein Formular lesen, mit
  einer Kollegin sprechen. Darunter steht ein Schreibfeld für *„was ich gesagt habe / was ich
  nicht verstanden habe"* — **beides** wird korrigiert; was sie nicht verstanden hat, ist die
  wertvollere Information.
- **Die Situation passt zum Themenbereich der Lektion** (`themaNr`): Gesundheit → Arzt, Apotheke ·
  Wohnen → Vermieter, Handwerker, Nachbarn · Arbeit → Dienstplan, Krankmeldung, Praxisanleitung ·
  Dienstleistungen → Amt, Bank, Post · Einkaufen → umtauschen, reklamieren · Verkehr → Ticket,
  Verspätung, Fahrkartenkontrolle.
- **Über die 29 Blöcke kein Thema zweimal.** In Etappe 2 kommt dieselbe Grammatik in einer
  **anderen** Lebenssituation wieder.
- Der Block wird **auch an Übungstagen gerendert** — Alltagssätze brauchen Wiederholung.

### Die Wortschatzseite — `deutsch-taeglich/wortschatz.html`

→ `https://claude.ai/code/artifact/d3bfc347-9ff4-4842-86b4-e5c9e203877c` (Favicon 📒)

**Wird bei jedem `build.py` neu erzeugt** — aus `_wortschatz.html` plus allen Wörtern aus allen
Lektionen (`vokabeln.woerter`, und wo es die noch nicht gibt, `lesen.wortschatz.woerter`).
Nichts wird dort von Hand gepflegt, nichts erfunden — die Seite trägt nur zusammen, was in den
Lektionen steht, und wächst von selbst.

Sie kann suchen (deutsch, französisch, im Beispielsatz), nach Wortart filtern, eine Spalte
verdecken und sich abfragen; **✓ gewusst** ist pro Wort gespeichert, und **Nur die offenen**
zeigt danach nur noch die Lücken. Die Seite ist im Fuß von Deutsch täglich verlinkt.

**Nach jedem Lauf mitveröffentlichen**, wenn eine neue Lektion dazugekommen ist — sonst hinkt sie
der Lektionsseite hinterher.

### Der Block `lesen` — in jeder Lektion ein Text von 200 Wörtern

Sie hat ausdrücklich darum gebeten: **„Je n'arrive pas à m'exprimer clairement."** Deshalb hat
**jede** Lektion einen Block `lesen` — ein Text, den sie liest, und danach drei Dinge, die sie
selbst formuliert: **nacherzählen, zusammenfassen, erklären.**

| Feld | Inhalt |
|---|---|
| `titel` | Überschrift des Textes |
| `quelle` | optional, eine Zeile |
| `fr` | französische Anleitung, wie sie vorgehen soll |
| `text` | **150–200 Wörter** — in Etappe 1 auf **B1**, ab Etappe 2 auf B2; Absätze mit Leerzeile getrennt |
| `hilfe` | Vokabelchips `**Wort** — traduction` (10–12 Stück) |
| `redemittel` | Satzanfänge, mit denen sie beginnen kann |
| `nacherzaehlen` | `{frage, hinweis, platzhalter, muster}` — „Was ist passiert?" |
| `hauptaussage` | `{frage, hinweis, platzhalter, muster}` — „Wovon handelt der Text?" |
| `fragen` | 5–6 × `{operator, frage, loesung, hinweis}` — siehe Operatoren unten |
| `wortschatz` | `{einleitung, woerter:[{wort, niveau, fr, imText}], aufgabe:{frage, hinweis, muster}}` |
| `grammatik` | `{einleitung, punkte:[{name, regel, imText, aufgabe, loesung, hinweis}]}` — 4 Punkte |
| `konnektoren` | `{einleitung, aufgaben:[{typ, satz, frage, loesung, hinweis}]}` — 5–6 Aufgaben |
| `erklaeren` | `{frage, hinweis, muster}` — den Text laut in 30 Sekunden erklären |
| `tipp` | Bezug zum Prüfungsteil des Tages |

**Die Fragen benutzen die Operatoren, die auch in ihren Pflege-Klausuren stehen.** Feld
`operator`, erlaubte Werte — **am 18.09.2026 vervollständigt**, nachgezählt in
`Lernmaterial/*/klausur.md`:

| Operator | AFB | Was die Musterlösung vormachen muss |
|---|---|---|
| **Nennen** | I | wirklich nur aufzählen, keine Begründung — und die **geforderte Anzahl** liefern |
| **Beschreiben** | I | sachlich darstellen; werden zwei Teile verlangt (Aufbau **und** Funktion), müssen beide sichtbar getrennt dastehen |
| **Erklären** | — | verständliche Erklärung **plus eigenes Beispiel** |
| **Erarbeiten** | II | alles aus dem **Text/Fall** belegbar — kein Wissen von außen |
| **Erläutern** | II | **belegt am Text**: *„Das sieht man daran, dass …“* oder ein wörtliches Zitat |
| **Ableiten** | II | Maßnahme **plus** das *weil*, das sie an den Fall bindet |
| **Begründen** | III | im Text steht sichtbar **weil / da / denn / dadurch / deshalb** — und die ganze Kette bis zur Folge |
| **Beurteilen** | III | erst die **Einschätzung** („Verdacht auf …, das ist ein Notfall“), **dann** die Maßnahmen |

`Erklären` trägt bewusst **kein** AFB: In ihren Themenklausuren ist bei diesem Operator keiner
vermerkt. **Nicht dazuerfinden.**

**Die Gewichtung ist seit dem 18.09.2026 vorgeschrieben.** Gezählt über ihr ganzes
Übungsmaterial, gezählt nur in den **Aufgabenüberschriften** (179 Aufgaben):
**AFB I 74 · AFB II 67 · AFB III 38** — also liegen **59 % der Aufgaben auf II und III**, und
genau dort brechen ihre Noten weg. Deshalb gilt für jeden `lesen`-Block:

- **Mindestens eine Frage auf AFB III** (*Begründen* oder *Beurteilen*) — **in jeder Lektion**,
  ohne Ausnahme.
- **Mindestens eine auf AFB II** (*Erarbeiten*, *Erläutern* oder *Ableiten*).
- Höchstens zwei auf AFB I. *Nennen* darf nie die letzte Frage sein.
- Reihenfolge weiter aufsteigend: erst AFB I, dann II, dann III.

**Und die Musterlösung bei AFB III muss die Kette sichtbar machen**, nicht nur die Antwort:
*Ursache → Wirkung → Gefahr → deshalb tue ich X.* Eine Musterantwort ohne diese vier Glieder ist
bei *Begründen* und *Beurteilen* **falsch gebaut**, auch wenn der Inhalt stimmt.

**Der Block `wortschatz` — sie hat gesagt, sie will hier Grammatik und Wortschatz B1/B2 lernen,
nicht nur verstehen.** Also 12–14 Wörter aus dem Text als Tabelle: `wort` mit Artikel und
Stammformen bei unregelmäßigen Verben, `niveau` mit **B1** oder **B2** (die Vorlage färbt es),
`fr` die französische Bedeutung, `imText` **der Satz aus dem Text**, in dem das Wort steht — ein
Wort allein bleibt nicht hängen. Dazu eine `aufgabe`: fünf **eigene** Sätze bilden, über sie
selbst und nicht über die Figur des Textes, bevorzugt mit den B2-Wörtern.

**Der Block `grammatik`** nennt **vier Strukturen, die wirklich in diesem Text stehen** —
nicht irgendeine Grammatik. Je Punkt: `name`, `regel` (kurz, in eigenen Worten), `imText` (die
Stelle), `aufgabe` (umformen oder ergänzen) und `loesung`. Gut geeignet sind die Klassiker, an
denen Französischsprachige scheitern: Nebensatz auf Position 1, Plusquamperfekt,
Infinitiv mit *zu* bei trennbaren Verben, Adjektivendungen, Kasus nach Präposition,
Passiv, Konjunktiv II.

**Der Block `konnektoren`** nimmt die Konnektoren, die **wirklich im Text vorkommen**, und lässt
sie umformen: *aber → obwohl*, *statt … zu → nicht … sondern*, dazu immer einmal die Dreierregel
**weil / denn / deshalb** am selben Inhalt, damit der Unterschied in der **Verbstellung** sichtbar
wird. Das ist gleichzeitig das Training für **Sprachbausteine Teil 1**. In der Lösung immer den
**ganzen Satz** schreiben, nie nur das Konnektor-Wort.

**Die Textsorte richtet sich nach dem Fokus der Lektion**, nicht mehr nach dem Wochentag:
Leseverstehen → **Erzählung oder Reportage** · Hörverstehen → **Bericht** · Sprachbausteine →
Text mit viel **Grammatik der Woche** · Schriftlicher Ausdruck → **Brief oder Anzeige** ·
Mündlicher Ausdruck → Text mit einer **Meinung oder einem Konflikt** (Diskussion, Mündlich
Teil 2).

**Wichtig:** Der Text braucht eine **Handlung** — etwas, das passiert und das man nacherzählen
kann. Eine reine Sachbeschreibung taugt für „Was ist passiert?" nicht. Das Thema kommt aus dem
Wochenthema, das Vokabular aus der laufenden Woche.

Die Seite zählt die Wörter selbst und zeigt sie im Etikett an. Der Text kann vorgelesen werden
(Tempo wählbar). Ihre Antworten werden im Browser gespeichert; die Musterantworten sind
eingeklappt.

**Und in der Antwort an sie immer erwähnen:** Sie soll ihre Antworten schicken — sie werden
korrigiert (Inhalt, Satzbau, Wortwahl), nicht nur gelobt.

### Klausurkopplung — was der Notenspiegel vom 18.09.2026 an Deutsch täglich ändert

Am 18.09.2026 hat sie ihren Notenspiegel geschickt (zehn Leistungen, Portal der Schule) und
danach gesagt:

> *„donc améliorer mon Deutsch Täglich via ce que je dois travailler"*

**Deshalb ist Deutsch täglich seit diesem Tag kein allgemeiner Sprachkurs mehr, der zufällig
Pflegebeispiele benutzt, sondern auf ihre schriftliche Schwäche ausgerichtet.** Die vollständige
Auswertung steht in `klausuren/notenspiegel.md`. Die vier Zahlen, auf die es ankommt:

| | Noten | Schnitt |
|---|---|---|
| Pflegen und dabei beobachtet werden | 4 | **1,89** |
| Deutsch unter Prüfung **produzieren** (schriftlich + mündlich) | 6 | **3,64** |
| derselbe Prüfer (Fuchsberger), praktisch | 4 | **1,89** |
| derselbe Prüfer, schriftlich | 3 | **3,46** |

**Ein und dieselbe Person bewertet sie 1,57 Notenpunkte auseinander**, je nachdem, ob sie
handelt oder formuliert. Damit ist es kein Wissensproblem und kein strenger Korrektor.

**Vier Regeln folgen daraus. Sie gelten ab Lektion 5 (19.09.2026) für jede Lektion:**

**1. AFB II und III sind Pflicht** — siehe die Operatorentabelle oben. Jede Lektion hat
mindestens eine *Begründen*- oder *Beurteilen*-Frage, und die Musterlösung zeigt die Kette
*Ursache → Wirkung → Gefahr → deshalb tue ich X*.

**2. Der Wortschatz bekommt eine Mechanismus-Quote.** Ihre schwächsten Klausuren waren die mit
**Anatomie, Physiologie und Krankheitsmechanismus** (Blut/Herz 3,99 · Pneumonie mit septischem
Schock 5,37); die stärkere am selben Tag war die über **Pflegehandlungen** (2,95). Deshalb:
In jeder Lektion sind **mindestens vier der 15–18 Vokabeln Fachbegriffe für Vorgänge im Körper**
— nicht für Handgriffe. Beispiele aus ihrem eigenen Material: *der Thrombus · der Embolus · die
Lungenembolie · die Exsikkose · die Hyperkoagulabilität · die Dyspnoe · die Tachykardie · das
Ödem.* Diese Wörter bekommen in der `aufgabe` den Auftrag **schreiben, nicht wiedererkennen**.

**3. Mündlich zählt genauso.** Ihre mündliche Prüfung liegt bei **3,42** — auf dem schriftlichen
Schnitt, nicht auf dem praktischen. Der Block `erklaeren` (30 Sekunden laut) bekommt deshalb
**einmal pro Themenblock** ausdrücklich eine **Begründung** als Auftrag: nicht „erzähl den Text
nach“, sondern *„sag laut, **warum** … — mit weil und der ganzen Kette“*.

**4. Das Ziel wird beim Namen genannt.** Im `tipp` des `lesen`-Blocks steht künftig, welcher
Klausur-Operator heute geübt wurde. Sie soll sehen, dass die Deutschstunde und die Pflegeklausur
dieselbe Sache sind.

**Was sich ausdrücklich NICHT ändert:** Niveau **B1**, der Takt jeden zweiten Tag, die 21
Grammatikthemen, die 16 telc-Themenbereiche und alle Blöcke. Deutsch täglich wird nicht zum
Fachkundeunterricht — die Pflegeinhalte bleiben **Material**, an dem deutsche Sätze gebaut
werden. Die Fachinhalte selbst kommen weiter aus den Schulungen und dem Lern-Hub.

**Der Gegenbeweis, der die Richtung bestätigt:** Am 27.08.2026 hat sie die Haftungsklausur mit
**83,5 von 86 Punkten (Note 1,15)** geschrieben — auf Deutsch, unter Zeit, als Fallbearbeitung,
also AFB III. Im Protokoll steht: *„Der Fall war fehlerfrei — genau das Schema, das wir geübt
haben.“* **Die Sprache ist also keine Decke.** Was fehlt, ist das geübte Schema — und genau das
liefern die vier Regeln oben.

### Ihre sieben Baustellen — die Fehler, die wirklich vorkommen

Eigene Seite: `deutsch-taeglich/fehler.html` →
`https://claude.ai/code/artifact/3e941e25-cfd8-4cdc-99f6-3671b2f03365` (Favicon 🧭), verlinkt
im Fuß von Deutsch täglich. Aus der Auswertung aller bisherigen Korrekturen, nach Priorität:

| Nr. | Baustelle | Typische Fehler |
|---|---|---|
| **1** | **Kasus** (rot) | *in Ambulante Pflege* · *bei deine Freundin* · *mit meine Chefin* |
| **2** | **Genus** (rot) | *meinen Geld* · *die Verlust* · *den nächsten Wochenende* |
| 3 | Verbstellung (orange) | *weil morgen, ich Dienst habe* · fehlendes Komma vor dem Nebensatz |
| 4 | Falsche Freunde (orange) | *planieren* · *einen Termin nehmen* · *evident* · *adaptieren* |
| 5 | Komposita (gelb) | *Pflege dienst* · *Praxis Besuch* · *Dienst Plan* |
| 6 | Siezen (gelb) | *ich schicke ihr* statt *Ihnen* · *mit ihnen* statt *mit Ihnen* |
| 7 | Feste Präpositionen (gelb) | *warten auf* + Akk., *fragen nach* + Dativ … |

**Daraus folgt für jede Tageslektion:** Der Block `grammatik` im `lesen`-Teil und die
Korrekturaufgaben im `training` sollen **bevorzugt Baustelle 1 und 2 treffen** — Kasus und
Genus sind zusammen über die Hälfte ihrer Fehler, und ohne richtiges Genus ist kein richtiger
Kasus möglich. Die anderen fünf laufen im Wechsel mit.

**Und wenn sie freie Texte schickt:** Fehler nicht nur korrigieren, sondern **der Baustelle
zuordnen** — „Das ist Baustelle 1: *bei* verlangt immer Dativ." So sieht sie, dass es dieselbe
Regel ist und nicht jedes Mal ein neuer Zufall.

**Drei Beispiele der ursprünglichen Fehlerliste waren falsch** und stehen korrigiert auf der
Seite: *Pflegeung* (es heißt *die Pflege*), *Altum* (gemeint war *das Altertum*) und *System*
als Beleg für die Endung *-tum* (es endet auf *-em*). Solche Beispiele nie ungeprüft übernehmen.

### Der Block `deklination` — die Kette, in jeder Lektion an drei Sätzen

Sie hat gesagt: **„pas d'ajouter comme cela, mais m'apprendre à étudier cela … afin que je ne
fasse plus les mêmes erreurs."** Eine Nachschlageseite reicht nicht — es braucht **regelmäßige
Wiederholung eines festen Verfahrens**. Deshalb hat jede Lektion einen Block `deklination`, und
an den Übungstagen dazwischen werden dieselben drei Sätze noch einmal laut durchgegangen.

Das Verfahren heißt **die Kette**, fünf Fragen in fester Reihenfolge. Eigene Seite:
`deutsch-taeglich/deklination.html` →
`https://claude.ai/code/artifact/aa4ffaa4-f1c0-4b44-85df-86b5bcd70ed1` (Favicon ⛓️).

1. **Wer bestimmt?** Präposition oder Verb — Präposition gewinnt immer.
2. **Welcher Fall?** Liste, bzw. bei Wechselpräpositionen die Frage Wo? / Wohin?
3. **Welches Genus?** der/die/das — bei Komposita entscheidet das letzte Wort.
4. **Welcher Artikel?** Erst jetzt in die Tabelle, Zeile und Spalte stehen schon fest.
5. **Welche Endung?** Zeigt der Artikel den Fall? Ja → **-e/-en**. Nein → Adjektiv springt ein.

**Aufbau des Blocks:** `{titel, stufe, fr, saetze:[{luecke, bestimmer, fall, genus, artikel,
adjektiv, loesung, hinweis}], tipp}` — **genau drei Sätze**, nicht mehr. Die Vorlage zeigt die
Lückenaufgabe, ein Schreibfeld und darunter eingeklappt **die ganze Kette Glied für Glied**,
nicht nur die Lösung. Der Sinn ist, dass sie sieht, **an welchem Glied** es gehakt hat.

**Auswahl der Sätze:** mindestens einer mit **Wechselpräposition** (Wo?/Wohin?), einer mit
einer festen Dativpräposition (*mit, bei, nach, von, zu*), und regelmäßig einer mit **zwei
Objekten** (*Ich gebe der Schwester den Plan* — Dativ vor Akkusativ). Inhalt aus dem
Wochenthema, Wortschatz aus dem Pflegealltag.

**Die sieben Übungsstufen** auf der Seite trainieren je **eine** Entscheidung: 1 Bestimmer
finden · 2 Fall nennen · 3 Genus nennen · 4 Artikel setzen · 5 Adjektivendung · 6 ganzen Satz
bauen · 7 eigene Sätze. Das Feld `stufe` im Block sagt, wo sie gerade steht — die Sätze des
Tages sollen zu dieser Stufe passen und nicht darüber hinausgehen.

**Und wenn sie freie Texte schickt:** jeden Deklinationsfehler dem **Kettenglied** zuordnen —
„Das war Glied 3: es heißt *das* Wochenende." So sieht sie das Muster statt einer Fehlerliste.

### Pflichtinhalt jeder Lektion (an jedem Lektionstag)

**`kurzregel`** (seit Lektion 13, siehe „Der Tagesplan“) · Verb des Tages (mit Konjugation und Bedeutung) · Wortschatz-Block (ein Ausdruck **zum Thema der
Lektion**) · **`vokabeln`-Block mit 15–18 Wörtern** · **`leben`-Block mit einer echten Alltagssituation** ·
Grammatik-Block ·
**`deklination`-Block mit drei Kettensätzen** ·
**`lesen`-Block mit 200-Wörter-Text** · **telc-Block mit dem Fokus der Lektion** ·
Aussprache-Block · Diktat · 5 Übersetzungssätze FR→DE · 3 Alltag-Missionen.

**An jedem Samstag zusätzlich:** der Block `probe`. Sonst ist jeder Tag gleich aufgebaut.

**In der Etappe 1: Verben und Wortschatz auf A2/B1-Niveau wählen**, passend zum Thema der
Lektion. Gut sind häufige trennbare Verben (*anrufen, aufstehen, einkaufen, mitbringen,
vorbereiten, abholen*), reflexive Verben des Alltags (*sich freuen über, sich ärgern über, sich
kümmern um, sich bewerben um*) und die häufigsten Verben mit fester Präposition (*warten auf,
denken an, sich interessieren für, bitten um, sprechen über*). **Kein B2-Wortschatz als
Lernziel.**

**Ab Etappe 2: Verben und Wortschatz auf B2-Niveau.** Dann sind gut: *sich auszeichnen durch*,
*verzichten auf*, *hinweisen auf*, *bestehen auf*, *sich beziehen auf*, Verben des Berichtens und
Argumentierens (*schildern, einschätzen, veranlassen, nachvollziehen, abwägen, einräumen*) und
Nominalisierungen.

Typische Fehler französischsprachiger Lernender ausdrücklich zeigen und korrigieren.

### `deutsch-taeglich/quellen/` — das Material, das sie selbst mitgebracht hat

**Am 16.09.2026 hat sie fünf YouTube-Transkripte geschickt**, mit einem Satz dazu:

> *„Benutz diese Texte für die Förderung von mein Deutschkenntisse"*

Daraus sind sieben Blätter in `deutsch-taeglich/quellen/` entstanden. Sie sind **Rohstoff
für die Lektionen**, keine Lektionen — sie werden **nicht veröffentlicht** und liegen nur
im Repo. `quellen/README.md` ist das Inhaltsverzeichnis.

| Blatt | Wofür |
|---|---|
| `satzmuster-alltag.md` | Block **`leben`** — `dusagst`, `duhoerst`, `rettung` |
| `reagieren-und-sprechen.md` | Block **`leben`** und Mündlicher Ausdruck · **Abschnitt 8 = Beschwerden beschreiben, direkt ihr Beruf** |
| `wortschatz-alltagsthemen.md` | Block **`vokabeln`** — die 15–18 Wörter, nach Themenbereich sortiert |
| `verben-b1-c1.md` | **Verb des Tages** — 12 Blöcke, Zuordnungstabelle `themaNr` → Block am Ende |
| `unregelmaessige-verben.md` | **Block 3** (Perfekt/Präteritum), Lektionen 5 und 6 |
| `konnektoren.md` | **Block 2** (Nebensätze), Lektionen 3 und 4 · später **Block 19** |
| `b2-intensivkurs.md` | Blöcke **1, 2, 12** · Tag 3 und Tag 6 gelten laufend · Übungsformen für die Übungstage |

**Vier Regeln, die dabei gelten:**

1. **Es sind YouTube-Transkripte, keine Norm und keine telc-Quelle.** Für alles, was die
   Prüfung betrifft — Format, Punkte, Aufgabentypen, Bestehensgrenze — zählt weiterhin
   **ausschließlich** `deutsch-taeglich/telc-quellen/`.
2. **Die Niveauregel:** **B1 ist Lernziel.** B2 darf als Beispiel danebenstehen („eine Stufe
   höher klingt das so"), **nie** als Pflichtstoff und nie in der Vokabelliste. **C1 in
   Etappe 1 gar nicht.** Die Videos heißen „B1–C1" bzw. „B2" — das meiste liegt also
   **über** ihrem Ziel und muss gefiltert werden.
3. **Die Stufenangaben in den Blättern sind meine Einschätzung, nicht die der Quelle.** Die
   Transkripte ordnen kein einzelnes Wort einer Stufe zu. Im Zweifel eine Stufe tiefer.
4. **Nichts zweimal.** Über die 72 Lektionen darf sich kein Wort und keine Übung
   wiederholen — vor der Auswahl in `lektionen/` prüfen, was schon dran war.

**Und ein Satz, der ihr ausdrücklich gesagt wurde und der stehen bleiben muss** (er kommt
aus dem Transkript *B2 in 30 Tagen*, Tag 3): *„B2 bedeutet nicht, dass du jedes einfache
Wort ersetzen musst."* **Einfaches Deutsch ist kein schlechtes Deutsch.** Nie den Eindruck
erwecken, sie müsse kompliziert formulieren, um besser zu werden.

**Lücke:** Vom Transkript *„3.000 Redemittel & Konnektoren"* liegt nur der Einstieg
gesichert vor; `konnektoren.md` trägt deshalb überwiegend die Konnektor-Lektion aus
*B2 in 30 Tagen*. Das steht so im Blatt. **Wenn sie das Video noch einmal schickt, wird
das Blatt vervollständigt** — nichts dazuerfinden.

### Die Android-App — `app/`

**Am 16.09.2026 gebaut**, auf ihren Wunsch: *„Creer l'application Flutter de Täglisch
Deutsch"* und *„installe flutter et creer l'app"*.

Vorschau zum Anfassen: `app/vorschau/index.html` →
`https://claude.ai/artifact/TrpFWX3dRCBx1UPdjoYP2c` (Favicon 📱). Sie zeigt die App in
einem Telefonrahmen und **funktioniert wirklich** — dieselben Daten, dieselbe Rechnung.
Gebaut mit `python3 app/vorschau/bauen.py`.

**Die Datenquelle ist `deutsch-taeglich/app-daten.json`.** `build.py` schreibt sie bei
jedem Lauf neu; die App holt sie beim Start von GitHub raw. **Daraus folgt: Eine neue
Lektion braucht keine neue App-Version** — die 5:30-Routine committet sie, und die App
hat sie beim nächsten Öffnen. Neu gebaut wird die App nur, wenn sich `app/` ändert.

| | |
|---|---|
| Gerüst | Flutter 3.47.5, Dart 3.13.4, nur Android |
| Prüfen | `cd app && flutter analyze && flutter test` — **38 Tests**, davon 24 auf `logik/zyklus.dart` |
| Bauen | `flutter build apk --release --split-per-abi` (arm64 ≈ 18 MB) |
| Ohne Flutter | `.github/workflows/app-bauen.yml` → Actions → App bauen → Artifacts |

#### Flutter im Sitzungscontainer installieren — geht, dauert ~10 Minuten

**Am 19.09.2026 auf ihren Wunsch gemacht:** *„installe flotter dans ce centenaire."* Vorher hieß
es in mehreren Commits „Flutter ist in diesem Container nicht installiert" und jede App-Änderung
musste blind gepusht und in der CI geprüft werden. Das ist nicht nötig.

**Der Container ist flüchtig.** Nach dem Sitzungsende ist die Installation weg — sie gehört
**nicht** ins Repo und **nicht** in `.gitignore`. Deshalb steht hier das Rezept, nicht das
Ergebnis. In einer neuen Sitzung wieder von vorn:

```bash
# 1. Version holen (nicht raten — die stabile wandert)
curl -sS https://storage.googleapis.com/flutter_infra_release/releases/releases_linux.json \
  -o /tmp/fl.json
python3 -c "import json;d=json.load(open('/tmp/fl.json'));h=d['current_release']['stable'];\
print([d['base_url']+'/'+r['archive'] for r in d['releases'] \
if r['hash']==h and r['channel']=='stable'][0])"

# 2. Entpacken (1,5 GB Download, ~4 GB entpackt — Platz vorher mit df prüfen)
mkdir -p /opt/flutter-dl && curl -sSL <URL> -o /opt/flutter-dl/flutter.tar.xz
cd /opt && tar xf /opt/flutter-dl/flutter.tar.xz && rm /opt/flutter-dl/flutter.tar.xz

# 3. Git-Warnung abstellen, sonst bricht jeder flutter-Befehl ab
git config --global --add safe.directory /opt/flutter

# 4. Umgebung — das Android SDK liegt schon da, es muss nur verdrahtet werden
export PATH="/opt/flutter/bin:$PATH" ANDROID_HOME=/opt/android ANDROID_SDK_ROOT=/opt/android
flutter config --android-sdk /opt/android
```

**Was der Container schon mitbringt:** `/opt/android` mit Build-Tools 35 und 36, Platforms
android-35 und android-36, NDK und Platform-Tools · **JDK 21**. Ein Android-SDK muss also
**nicht** heruntergeladen werden — `flutter doctor` findet es nur nicht von allein, weil
`ANDROID_HOME` nicht gesetzt ist.

**Zwei Meldungen, die kein Fehler sind** und nicht „behoben" werden dürfen:

- *„Woah! You appear to be trying to run flutter as root."* — im Container läuft alles als root.
  Nur eine Warnung, kein Abbruch.
- *„Caught exception: Already watching path: …/app/android"* beim Gradle-Lauf. Der Build geht
  danach normal zu Ende und schreibt die APK.

**Was hier nicht geht:** `flutter build ios` (braucht macOS — dafür ist der `iphone`-Job in der
CI da) · Chrome fürs Web · GTK für Linux-Desktop. Alles drei ist für dieses Projekt egal, die
App ist reines Android.

**Und die CI bleibt trotzdem der Maßstab.** Sie baut auf `ubuntu-latest` mit **JDK 17** und
`channel: stable` über `subosito/flutter-action`, der Container hier mit JDK 21 und einer von
Hand geholten Version. Läuft etwas lokal grün und in der CI rot, gewinnt die CI.

**Was die App kann und die Webseite nicht:** offline weiterlaufen · die **deutsche Stimme
des Telefons** für Diktat, Vorlesen und Aussprache (kein Guthaben, kein Konto, kein Netz) ·
Vokabelhaken, Antwortfelder und Diktattempo auf dem Gerät merken.

**Animationen mit Flutters Canvas (`CustomPainter`), nicht mit Remotion** — das ist eine
React-Videobibliothek und läuft in Flutter nicht. Das steht hier, weil sie ausdrücklich
danach gefragt hat. Bewegung nur da, wo sie Fortschritt zeigt: Ring, Themenband,
hochzählende Zahlen — und **Konfetti erst, wenn alle Vokabeln einer Lektion sitzen**,
nicht bei jedem Haken.

**Was fehlt:** kein iOS (braucht Mac und Apple-Konto) · die Probeprüfung hat noch keine
Zeitsperre bis Samstag 22:00 · die telc-Originalaudios sind nicht dabei.

#### Sie hat ein iPhone — und die App läuft dort bereits

**Am 19.09.2026 klargestellt:** *„J'ai déjà tout … et j'ai déjà aussi l'app sur mon iPhone."*
Sie hat einen **Mac** und die App **selbst installiert**. Der Abschnitt darunter war zuvor auf
die Annahme gebaut, sie habe keinen Mac und könne die App nicht benutzen — **das stimmte
nicht.** Ihr wurde an dem Tag eine Android-APK geschickt, bevor überhaupt gefragt worden war,
welches Telefon sie hat. **Erst fragen, dann bauen.**

**Was wirklich ihr Problem war:** *„Juste que il ne se met pas à jour automatique."* Die neue
Lektion kam nicht an. Ursache in `ui/start_seite.dart`: Nachgeladen wurde nur in `initState`,
also beim **Kaltstart**. Auf dem iPhone gibt es den kaum — man wechselt weg, iOS friert die App
ein, beim Zurückwechseln läuft derselbe State weiter. Behoben mit `WidgetsBindingObserver`:
Bei `AppLifecycleState.resumed` wird geholt, höchstens alle zwei Minuten. Das Ziehen nach unten
(`RefreshIndicator`) gab es schon, aber sie musste es wissen.

**Offline ist geprüft und stimmt** (`daten/quelle.dart`): Zwischenspeicher zuerst, dann Netz,
dann das mitgelieferte Asset. Die Stimme kommt über `flutter_tts` vom Gerät. Im Funkloch
funktioniert also alles außer dem Nachladen neuer Lektionen.

**Am 19.09.2026 um 09:30 hat sie die App selbst auf ihrem iPhone installiert** — Release-Build,
über `flutter run --release`. Bundle-ID **`de.zika.deutschTaeglich` blieb unverändert**, der
vorsorgliche Rat, sie zu ändern, war unnötig. Ihre Eckdaten stehen oben in `app/IPHONE.md`:
Geräte-ID `00008130-000C45D91E09001C`, iOS 26.6.2, Personal Team, Zertifikat auf
zikabiabraham@protonmail.com. **Dort steht auch die eine Befehlszeile für die wöchentliche
Neusignierung** — bei Fragen dorthin verweisen, nicht neu erfinden.

**`flutter upgrade` auf ihrem Mac nicht empfehlen.** Flutter meldet dort eine neuere Version;
ein Upgrade kann den iOS-Build brechen, und sie hat keine Möglichkeit, das selbst zu reparieren.

**Die 7-Tage-Grenze gilt für sie trotzdem** — mit kostenlosem Apple-Konto signiert, muss die App
wöchentlich neu aufgespielt werden. `app/IPHONE.md` ist ihre Anleitung dafür, auf Französisch.
**Nicht ungefragt eine APK schicken** — die läuft auf ihrem Telefon nicht.

#### Der alte Stand, zur Einordnung — galt nur einen Nachmittag lang

**Am 19.09.2026 gesagt:** *„moi j'ai le test sut iPhone."* Das kam, nachdem ihr eine frisch
gebaute **arm64-APK** geschickt worden war. **Eine APK lässt sich auf einem iPhone nicht
installieren** — anderes Betriebssystem, anderes Paketformat.

**Damit ist die Lage ehrlich diese:**

- Die **Flutter-App ist für sie derzeit nicht benutzbar.** Der Code baut für iOS (der
  `iphone`-Job in der CI ist grün), aber eine **installierbare** iOS-App braucht **einen Mac mit
  Xcode**. Mit kostenloser Apple-ID läuft sie **7 Tage**, dann muss sie neu aufgespielt werden;
  ohne Ablauf braucht es das **Apple Developer Program (99 €/Jahr)**. Beides hat sie nicht.
  **Das nicht beschönigen und ihr keine iOS-App in Aussicht stellen.**
- **Ihr Weg ist die Webseite in Safari plus „Zum Home-Bildschirm".** Das gibt ein Symbol auf dem
  Bildschirm und eine Seite ohne Adressleiste. Der Fuß von Deutsch täglich erklärt es ihr.
- **Was auf dem iPhone trotzdem funktioniert:** `speechSynthesis` läuft in Safari mit den
  **deutschen Stimmen des Geräts** — Vorlesen, Diktat und Aussprache brauchen die App also
  nicht. `localStorage` hält Antworten, Vokabelhaken und Diktattempo.
- **Was verloren geht:** **offline**. Die Seite selbst braucht Netz zum Laden. Das ist der
  einzige echte Vorteil, den die App vor der Webseite hat.

**Der eine Weg, der ohne 99 € funktioniert, steht in `app/IPHONE.md`** — auf Französisch, weil
sie ihn selbst abarbeiten muss: Xcode, Flutter auf dem Mac, `ios/Runner.xcworkspace` (nicht
`.xcodeproj`), Personal Team, eigene Bundle-ID statt `de.zika.deutschTaeglich`, Entwicklermodus
am iPhone, dann „Entwickler vertrauen". **Die 7-Tage-Grenze steht ganz oben im Blatt**, nicht
im Kleingedruckten — sie soll vorher wissen, worauf sie sich einlässt, und das Blatt sagt ihr
ausdrücklich, dass sich der Aufwand **nur für das Offline-Arbeiten** lohnt.

**Offen und nicht versprochen:** Die Seite ließe sich mit Service Worker und Manifest zu einer
**PWA** machen, die auch offline lädt. Ob ein Service Worker unter einer
`claude.ai/artifact/…`-Adresse registriert werden darf, **ist nicht geprüft** — nicht behaupten,
dass es geht, bevor es auf ihrem Gerät nachweislich läuft.

**Vorher war unklar, womit sie die App gesehen hat.** Am 19.09. schickte sie Screenshots „der
App". Das war mit hoher Wahrscheinlichkeit die **Vorschauseite** `app/vorschau/index.html`
(`https://claude.ai/artifact/TrpFWX3dRCBx1UPdjoYP2c`), die die App im Telefonrahmen zeigt und
wirklich funktioniert — nicht die APK. **Wenn etwas an „der App" gemeldet wird, zuerst
nachfragen, welche der beiden Seiten gemeint ist.**

### Archiv — dreimal hat sie zurückgesetzt

Alles davon liegt in der **Git-Historie** und **nirgends sonst**. Nur zurückholen, wenn sie
ausdrücklich darum bittet.

| Wann | Was gelöscht wurde | Ihr Wortlaut |
|---|---|---|
| 05.09.2026 | die fünf Lektionen 30.08.–04.09. | *„les autres précédents à effacer"* |
| **10.09.2026** | **die fünf Lektionen 05.09.–10.09.** | *„On reprend tout à partir de demain. Tout ce qui a été fait auparavant doit être effacé."* |

Die 13 Lektionen vom 17.08.–29.08.2026 (altes Schema) liegen weiterhin in
`deutsch-taeglich/archiv-alt/` mit einer README-Tabelle. Sie gehören **nicht** zurück in
`lektionen/`.

**Regel für das nächste Mal:** Wenn sie „alles löschen" sagt, ist damit **Deutsch täglich**
gemeint, nicht das Pflege-Material. Bevor irgendetwas außerhalb von `deutsch-taeglich/`
gelöscht wird: **nachfragen.**

---

## Pflegeplanung — eigene Seite, fünf Lerntage

`schulung-pflegeplanung/planung.html` → `https://claude.ai/code/artifact/d1d757ad-782d-4350-bcce-1337702a922f`
Favicon 📋. Auf ihren Wunsch vom 07.09.: *„Je veux que on creer un autre lien uniquement pour les
Pflegeplannung … et que on sexerce a ecrire les Pflegeplannung."*

Aufbau: **eine Spalte pro Tag**, jeweils mit den **Fragen, die man sich stellt**, einem
ausgearbeiteten Beispiel und Übungen mit Schreibfeld und eingeklappter Lösung.
Tag 1 Problem finden (ABEDL, aktuell/potentiell) · Tag 2 P E (S) R · Tag 3 Ziel (SMART,
Nah-/Fernziel) · Tag 4 Maßnahmen (W-Fragen, fünf Hilfeformen) · Tag 5 Begründung.
Krankheitsthemen aus ihren eigenen Unterlagen: Thrombose · Sturz · Haut · Thromboseprophylaxe ·
Linksherzinsuffizienz. Danach Tag 6–10 je eine ganze Planung, **ab Tag 11 Prüfungsaufgaben**.

**Quellen — nur diese:** `schulung-zwischenpruefung/quellen/pflegeplanung-pesr.pdf` (das Blatt der
Dozentin mit ABEDL, PE(S)R, SMART, W-Fragen, Hilfeformen), `PDFs/102-pflegeplanung.pdf`
(Foliensatz CE02 UE2, 6-Schritt-Modell nach Fiechter und Meier, Beispiel Thrombose), die beiden
leeren Vorlagen, `Wissen/109-thrombose.md`, `Wissen/015-sturzprophylaxe.md`,
`Wissen/064-expertenstandard-sturzprophylaxe.md`.

**Wichtig — die Spalte 4 ist auf ihrem Blatt leer.** Das Blatt nennt die Überschrift „Begründung
der Pflegemaßnahmen", gibt aber keine Anleitung dazu. Die vier Begründungsquellen auf der Seite
(Expertenstandard · Prophylaxe · Diagnose · medikamentöse Therapie) sind **abgeleitet** aus dem
gelb markierten Kasten „Bitte zusätzlich berücksichtigen!". Das steht auf der Seite ausdrücklich
so drin, mit der Bitte, es bei der Dozentin zu prüfen. **Nicht als gesichert darstellen.**

**Am 19.09.2026 präzisiert — der Kasten liegt jetzt im Original vor.** Der Foliensatz
`03_ Pflegeplanung.pdf` (CE 02 UE 2, aus ihrem Drive-Ordner) enthält ihn wörtlich, und er nennt
**drei** Zeilen, nicht vier:

> Bitte zusätzlich berücksichtigen!
> – Prophylaxen-Expertenstandards
> – Diagnosen
> – Medikamentöse Therapie

Die Aufschlüsselung in **vier** Quellen ist damit endgültig **meine** und steht auf der Seite
auch so gekennzeichnet. **Offen bleibt genau eine Frage:** Ist
*Prophylaxen-Expertenstandards* **eine** Quelle oder **zwei**? Das steht nirgends — die
Rückfrage an die Dozentin bleibt, sie ist nur präziser geworden. **Spalte 4 selbst ist
weiterhin inhaltlich leer**; daran hat der Fund nichts geändert.

Für die Prüfungsaufgaben ab Tag 11 fehlt noch das **Beurteilungsprotokoll Teil 1 —
Planungsbeurteilung**. (Die Vorlage der Fallvorstellung für die Langzeitpflege liegt seit dem
26.10.2026 in `schulung-zwischenpruefung/quellen/struktur-fallvorstellung-langzeitpflege.pdf`.) Ohne sie keine Bewertungspunkte erfinden.

---

## Examenswerkstatt — das Examen üben

`examen-werkstatt/index.html` → `https://claude.ai/artifact/DSb28UMxBWdwCNTNyMeHT5` (Icon „exam").
Auf ihren Wunsch vom 27.09.2026: ein Link, der die **Zusammenfassungen** benutzt, um sie auf das
**schriftliche, mündliche und praktische** Examen vorzubereiten. Stand: **Übungsbeispiel** — je
ein vollständiges Beispiel pro Teil, damit sie sieht, wie es aussieht.

| Reiter | Beispiel | Aufbau |
|---|---|---|
| Schriftlich | **alle drei Aufsichtsarbeiten** (seit 27.09.2026 abends): **1** Ehepaar S. zu Hause (PB 1 · Demenz, Mangelernährung, Beratungsbesuch § 37 Abs. 3 SGB XI) · **2** Frau Lehmann, Klinik (PB 2 · Diabetes) · **3** Paul, 6 J., Kinderstation (PB 3 · leichtes SHT, Bewusstsein/GCS, Delegation, Heffels) | Auswahlknöpfe „Arbeit 1/2/3“, immer nur eine sichtbar · je 120-Min-Uhr · je 7 Aufgaben mit Operator + AFB (2× I, 3× II, 2× III) · Erwartungshorizont als roter Korrekturrand · „Antworten kopieren“ getrennt pro Arbeit (`data-teil` = `schriftlich1` / `schriftlich` / `schriftlich3`) |
| Mündlich | Fall Stephan (Asthma, 7 J.) + Heffels | Fragen nach **KB III, IV, V** · Antwortgerüst Einschätzung → weil → Kette → deshalb |
| Praktisch | zwei Menschen (Fallbeispiel 5 + Frau Lehmann) | Ablauf § 16 · PE(S)R vorgemacht · 20-Min-Uhren für Fallvorstellung und Reflexion |
| Deine Quellen | alle 38 Zusammenfassungen | nach Prüfungsbereich sortiert — **meine Zuordnung, als Vorschlag gekennzeichnet** |

**Regeln für jede neue Aufgabe:** Fall und Erwartungshorizont **nur aus ihren Zusammenfassungen**,
mit Quellenlink. Was von mir stammt (Übungsergänzungen, Herleitungen, Zuordnung), steht **gelb
markiert** da. Die drei Aufsichtsarbeiten müssen in **Altersstufe, Umfeld und Versorgungsbereich
variieren** (§ 14 Abs. 2 PflAPrV); der mündliche Fall kommt aus einem **anderen** Bereich und
einer **anderen** Altersstufe als der praktische (§ 15 Abs. 2). **Keine Punktzahlen erfinden** —
die Bewertung der echten Prüfung steht nicht in ihren Unterlagen. „Antworten kopieren" gibt ihr
einen Text zum Schicken; korrigiert wird Inhalt **und** Sprache (sieben Baustellen).

**Zwei Dinge, die in den Arbeiten 1 und 3 offen dastehen und nicht „repariert“ werden dürfen:**
Die Original-Fallbeschreibung des Ehepaars S. liegt nicht in ihrem Ordner (der Fall ist aus dem
Beratungsgespräch und Gruppenarbeiten zusammengetragen), und **warum** Paul Nahrungskarenz hat,
steht nirgends in ihren Unterlagen — beides sagt die Seite selbst. Die Übungsergänzungen (Frau S.
1,62 m / 49 kg, Christines Anreich-Vorschlag, das Delir-Telefonat, der Geburtstagskuchen) sind
gelb markiert.

**Offen:** Die Arbeiten 1 und 2 betreffen beide ältere Menschen; das Alter variiert nur über
Arbeit 3. Eine zweite Runde mit anderen Fällen (z. B. Psychiatrie, Wochenbett, Langzeitpflege
stationär) erst, wenn sie die erste Runde geschrieben hat.

---

## Prüfungsdeutsch Pflege — eigener Link, NICHT Teil von Deutsch täglich

`pruefungsdeutsch/index.html` → `https://claude.ai/artifact/NhsKuYvKqg2tD3Cm4ERC5n` (Icon „speech“). Am 12.10.2026 wollte sie Deutsch für ihr Examen im
3. Jahr. Ein Block in Deutsch täglich wurde gebaut und **am selben Tag auf ihren Wunsch wieder
entfernt** (Revert `b1ed808`): *„Créer un autre lien. Et le [Deutsch täglich] ne doit pas changer. Ça
doit toujours rester avec l'objectif d'avoir le niveau B1.“* **Deutsch täglich bleibt B1 und
unverändert — Prüfungsdeutsch nie wieder dort einbauen.**
Die Seite: Antwortgerüst (Einschätzung → weil → Kette → deshalb), Rettungssätze, Filter nach
Prüfungsteil, je Situation Frage der Prüferin (🔊), Redemittel, Fehler mit Baustelle, Schreibfeld,
Musterantwort, Quelle. Stand: 8 Situationen. **Fachinhalt nur aus ihren Zusammenfassungen**, mit Link.
Neue Situationen kommen ins Array `S` im Skript.

## Zwischenprüfung üben — ihr Praxisfall, dann weitere Fälle

`schulung-zwischenpruefung/ueben.html` → `https://claude.ai/artifact/NYEURgPmZ47bMpZYz3K3FV` (Icon „exam“). Auf ihren Wunsch vom 12.10.2026: Sie nennt die
Zwischenprüfung vom **01.04.2027** „examen blanc“. Sie hat im Praxiseinsatz Unterlagen eines Patienten
bekommen und will damit **die fünf Dokumente schreiben** und **das Prüfungsgespräch üben** (auch
Medikamente), danach **weitere Fälle** — und lernen, *„comment parler, comment discuter“*.
Plan auf der Seite: Unterlagen anonymisiert schicken (§ 203 StGB) → ich bereite auf, **ohne die Planung
vorwegzunehmen** → sie schreibt in 3 Stunden → Korrektur Inhalt + Sprache → Fallvorstellung 10 Min →
Erläuterung 20 Min → Prüfungsgespräch. **Ihr Setting steht fest — am 26.10.2026:** *„j'aurai mon
Zwischenprüfung le 01/04/2027 a l'hopital“* → **Krankenhaus**: Fallvorstellung nach der **Krankenhaus-Vorlage**
(Krankheitsdaten/Verlauf · Diagnosen/Medikation · Pflegerische Daten · Biografie), normaler Ablauf (1. Tag FD
8–11, 2. Tag i. d. R. ab 7:00 bzw. 9:30); die Ambulant-Regeln (3 Tage Tour, eigenes Endgerät) gelten für sie
**nicht**. Ablauf-, Übungs- und Herr-J.-Seite sowie Musterlösung sagen das. Herr J. (ambulant, LZ-Vorlage) bleibt
Methodenübungsfall; neue Übungsfälle bevorzugt **akutstationär**. **Offen:** der Name, den sie der Seite geben
wollte (Diktat unverständlich). Alles Prüfungsformale nur aus `schulung-zwischenpruefung/quellen/`.

## Prüfungsfall Herr J. — ihr Praxisfall, eigene Seite

`schulung-zwischenpruefung/fall-herr-j.html` → `https://claude.ai/artifact/3YxmYUzhoeCBWFvhCcgpSS` (Icon „patient“). Am 12.10.2026
aus ihren Drive-Fotos gebaut (SIS ambulant 27.05.2026, Diagnoseblatt 07.10.2026, Medikationsplan
12.05.2026, AEDL-Planung des Dienstes 2021, Praxisaufgabe 1,5 h / 3 Probleme). **Derselbe Patient wie
die Diagnoseliste** — dort sind seitdem die echten Kodes C71.9 (Hirntumor) und N36.8 (Harnröhre) eingetragen;
die erste Zeile (Blasenlähmung, Spinalkanalstenose, Rückenmarkschädigung, Krallenhände) hat keinen Kode.
**Datenschutz:** nur „Herr J., 54 Jahre“ — nie Name, Geburtsdatum, Arztnamen; die Fotos liegen **nie** im
Repo. Setting **ambulant**; Fallvorstellung seit 26.10.2026 nach der **Langzeitpflege-Vorlage** (Biografie → Pflege → Krankheit → Zusatzinformationen), auf Seite und im PDF. **Offen, von ihr zu klären:**
Kreuze der Risikomatrix (auf dem Foto nicht sicher lesbar), Pflegegrad, Diabetes fehlt auf dem Diagnoseblatt
trotz Metformin/Insulin, Indikation für Escitalopram und ASS, Katheterart, Bettseitenteil bei gesetzlicher
Vertretung (ihre Unterlagen decken den Fall nicht ab). Arzneifakten zu Perazin, Escitalopram, HCT, ASS,
Metformin sind **Internetquellen** (Beipackzettel, Rote-Hand-Brief 2011) und so markiert.
**Seit dem 12.10.2026 abends** (ihre Frage: *„je ne sais pas par quoi commencer, comment détecter les
Pflegeprobleme … en lisant son diagnose. Ajoute dans le lien, étape par étape …“*): oben **„Dein Weg“** mit
**9 Etappen** (je Ziel, Zeit, „So gehst du vor“ auf Französisch, „Geschafft, wenn …“, Haken mit Balken im
`localStorage`) und **Etappe 2 „Von der Diagnose zum Pflegeproblem“** — sechs Fragen, Zitat ihres Blatts
(Definition Pflegeproblem, die vier ★-ABEDL), Beispiel Blasenlähmung, sechs Übungszeilen mit Lösung. Die
Abschnittsüberschriften tragen die Etappennummern; bei Änderungen beides zusammen pflegen.
**Musterlösung als PDF (14.10.2026)**, auf ihren Wunsch *„fais … depuis le début … jusqu'au Pflegeplanung … fais son
PDF pour moi“*: `schulung-zwischenpruefung/musterloesung-herr-j.html` → `musterloesung-herr-j.pdf` (21 Seiten,
gerendert mit Chromium `page.pdf`, A4). Inhalt: Ablauf · Gespräch · Diagnose→Problem · die fünf Dokumente (Fallvorstellung
nach den 4 Blöcken der KH-Vorlage, Medikamentenplan, Diagnosen, Problemanalyse A1–A6/P1–P7, vier Planungen in den
Spalten der Schulvorlagen: Körperpflege, Stuhl/Haut, HWI, Hypoglykämie) · Medikamente geben · Fallvorstellung und
Erläuterung als Sprechtext · 17 Fragen KB I–V · offene Punkte · Methode in 12 Schritten. Herkunftsmarken wie auf der Seite.
**Hilfeformen nur die fünf ihres Blatts** (Beaufsichtigung, Anleitung, Unterstützung, teilweise/vollständige Übernahme) —
„Beratung“ ist keine; am 14.10. auf der Seite korrigiert. Bei Änderungen HTML ändern und PDF neu rendern.

## Diagnoseliste — „Zehn Diagnosen, ein Mensch“

`diagnosen/index.html` → `https://claude.ai/artifact/6gNtzKpV7BpNZcuUuFHLLY` (Icon „medical“). Auf ihren Wunsch vom 06.10.2026: *„Je vais te donner
une liste de maladie fais des recherches la dessus et parle moi de toute ses maladies."* Zehn
Zeilen (Syringomyelie/-bulbie, Rückenmarkschädigung, Spinalkanalstenose, Krallenhände,
Blasenlähmung, Sonstige Miktionsstörungen, essentielle Hypertonie, paranoide Schizophrenie,
„Gehirn, nicht näher bezeichnet“, „Sonstige näher bezeichnete …“). Jede Aussage trägt eine
Herkunftsmarke: **grün = ihre Unterlagen**, **blau = Internetquelle**, **gelb = meine Folgerung**.
Kodes aus ICD-10-GM 2026 (BfArM). **Zu Syringomyelie, Spinalkanalstenose und Krallenhand gibt es in
ihren Unterlagen nichts.** Zwei Zeilen sind abgeschnitten — sie wurde gebeten, den vollen Wortlaut
aus der Akte zu schicken; **nicht raten**. Kein Kurs, deshalb **nicht** in `schulungen.json`.

## Krankheiten verstehen — Fachartikel, eigener Link

`krankheiten/index.html` → `https://claude.ai/artifact/AYsBy6JvZNtRaCj5mVrdWv` (Icon „book“). Auf ihren Wunsch vom 18.10.2026:
*„Je veux un autre lien … des articles … sur des maladies … les maladies dont on a eu à étudier jusqu'à présent …
toute l'histoire de la maladie … la thérapie médicamenteuse, non médicamenteuse … avec des petites images
d'illustration … maximum de 50 pages … aller faire des recherches sur Internet … de très bons articles."*
Oben eine **Bibliothek** mit 19 Krankheiten aus ihren Zusammenfassungen (je „wo gelernt“), darunter je ein Artikel
als `<article id="…">`. **Artikel 1 = Schlaganfall** (ihr Beispiel „Schlaganfall“), 15 Kapitel, ≈ 8 600 Wörter,
8 Inline-SVG-Abbildungen, je Kapitel „🇫🇷 En bref“, Selbsttest mit Operatoren, Glossar DE–FR, Quellenliste.
**Herkunftsmarken wie auf der Diagnoseseite:** grün = ihre Unterlagen (mit Link), blau = Internetquelle (mit Link,
abgerufen 18.10.2026), gelb = meine Folgerung. Die Fallgeschichte „Herr Weber“ ist ausdrücklich als erfunden markiert.
**Bewusst nicht genannt, weil nicht belegt:** Blutdruckgrenzen um die Lyse, Überwachungsintervalle, Fahreignung,
Bobath-Technik. **Nächster Artikel erst, wenn sie die Krankheit wählt**; dann in der Bibliothek von „geplant“ auf
„fertig“ setzen und Kapitelnamen der Leseliste (`localStorage` `krankheiten-gelesen-v1`, Schlüssel `<id>-<kap>`) mitdenken.
**23.10.2026:** Sie schickte *„Für das krankenbilders links“* vier Fotos: ihre Liste **„Wichtige Krankheitsbilder“**
(10 Teile, 42 Krankheiten) und ein Blatt **„Hypertonie (Bluthochdruck)“** (9 Abschnitte, Prüfungsmerksatz; Verfasser
unbekannt, Marke „Dein Blatt“). Daraus: **Bibliothek nach ihren 10 Teilen** (+ „Außerdem aus deinen Kursen“, 52
Einträge; „in deinen Zusammenfassungen nicht gefunden“, wo nichts vorliegt). Ein Artikel Hypertonie wurde am selben
Abend geschrieben und **auf ihren Wunsch wieder gelöscht** (Commit `16bf08e` in der Historie): *„on reste que sur
[Schlaganfall] pour le moment … pour les autres maladies, on ne fait rien. Chaque semaine, je vais autoriser.“* Die
Liste ist **nur Übersicht**. **Kein neuer Artikel ohne ihre ausdrückliche Freigabe** — sie gibt wöchentlich frei.
Das Skript arbeitet pro `<article>` (eigene Leiste, eigener `.lesestand`), bereit für spätere Artikel.
**Bilder — ihr Wunsch vom 23.10.2026:** *„utilisez aussi Canva … pas seulement les trucs dessinés comme robotique …
les vraies images“*. Seitdem: **echte Bilder** mit freier Lizenz von **Wikimedia Commons** (nicht Google-Bilder —
urheberrechtlich nicht nutzbar), als `data:`-JPEG eingebettet (CSP erlaubt keine fremden Bilder), je mit Urheber,
Lizenz und Link unter dem Bild und in der Quellenliste. Im Schlaganfall-Artikel: Wepfer-Porträt (CC0, Kupferstich
1748 — kein Foto möglich), CT Mediainfarkt (CC BY-SA 4.0, Lucien Monfils), CT Hirnblutung (gemeinfrei),
Gehirn-Präparat (CC BY 2.5, J. A. Beal), Herz aus Autopsie (CC0), Karotis-Plaque (CC BY 2.0, E. Uthman), EKG
Vorhofflimmern (CC BY-SA 4.0). **Noch am selben Abend korrigiert sie:** *„je ne veux pas ce genre d'image, je veux des
vraies images … des photos réelles“* — Canva-Illustration und Gray-Zeichnung wurden entfernt. **Also: nur echte Fotos
und echte Befunde (CT, EKG, Präparate), keine KI-/Canva-Bilder, keine Zeichnungen als Ersatz.** Die eigenen SVG-Schemata
bleiben als Ergänzung.
**Seit 03.11.2026 ein Buch** (ihr Wunsch: *„faire les krankheiten verstehen comme cela“* + Link auf eine 21st.dev-Vorlage
„Biryani Legends“ = aufgeschlagenes Buch): Pergamentseiten, Einband Ochsenblut, Safran-Akzent, Cormorant Garamond / EB Garamond /
Pinyon Script, Doppelseite ab 960 px, sonst eine Seite; Pfeile, ← →, Wischen; Reiter Inhalt · Bibliothek · Schlaganfall · Prüfung ·
Wörter. **Der Inhalt bleibt unverändert in `#quelle`**; das Skript setzt ihn beim Laden in Seiten (Titelblatt, Inhaltsverzeichnis
mit Seitenzahlen, Bibliothek, Artikelöffnung mit dem Gehirn-Foto, je Kapitel neue Seite; Listen, Tabellen, Glossar, Regal werden
über Seiten geteilt). Neue Artikel: als weiteres `<article>` in `#quelle` — dann in `sammle()` aufnehmen. Ohne Skript bleibt die
lange Seite. Bilder brauchen `width`/`height`, sonst bricht der Umbruch falsch.
**Umblättern mit Bewegung (03.11.2026)**, ihr Wunsch *„à chaque fois que on change de page cela doit être comme une feuille qu'on feuillette. avec un motion design“*: ein Blatt dreht sich in 3D um den Rücken (Web Animations, Schatten wandern mit), beim Laden öffnet sich der Einband, Eselsohren an den Ecken blättern auch; `prefers-reduced-motion` schaltet es ab. Dazu *„rendre foncer les écritures“*: Schrift dunkler (`--ink` #170f07, `--ink-soft` #3f3020) und Gewicht 500. **Dieselbe Mechanik steckt in `zusammenfassungen/_template.html`** — Änderungen am Blättern in beiden Dateien nachziehen.

**Seit 04.11.2026 ausführlicher** (ihr Wunsch: Symptome sehr gut erklärt mit Beispielen — was im Menschen passiert, welches
System, welche Nerven; Medikamente und was man kontrolliert; nach einer Krankheit „fertig“ markieren, einen Fall mit Fragen lösen und
die Pflegeplanung schreiben, und gezeigt bekommen, wie man sie gut schreibt): **Kap. 7** neun Symptomkarten (So sieht es aus · Was im
Körper passiert · System/Bahn/Nerv · Was du tust) + Tabelle „Ein Schlaganfall — viele Systeme“; **Kap. 10** 5-R-Regel und
Medikamentenkarten (vor der Gabe · beobachten · sofort melden · beraten); **neues Kap. 16 „Abschluss“**: Übungsfall Frau M. (erfunden,
gelb, Krankenhaus, keine Dosierungen), 7 Fallfragen mit Operatoren, „So schreibst du eine Pflegeplanung“ nach ihrem Blatt, Schreibfelder
für 3 Probleme (`krankheiten-antworten-v1`, Knopf „Antworten kopieren“), Musterlösung, Knopf „abgeschlossen“ (`krankheiten-fertig-v1`).
Neue Internetquellen: DocCheck Flexikon (Mediainfarkt, Fazialisparese, Schluckakt), abgerufen 04.11.2026. **Für jeden künftigen Artikel
dieselbe Gliederung** (Symptomkarten, Medikamentenkarten, Abschlusskapitel mit Fall und Pflegeplanung).
**Ebenfalls 04.11.2026** (ihr Wunsch: welche Medikamente es in Deutschland gibt, Wirkung, Nebenwirkungen, was man erwartet, und was man
**sofort** tut, wenn man den Patienten so vorfindet): Kap. 10 hat „Die Medikamente einzeln" — Kasten „Bei jedem Notfall zuerst" (Notfälle:
Ruhe/Situation/Hilfe + ABCD; Sturzprotokoll) und sieben Karten **ASS · Clopidogrel · Apixaban · Phenprocoumon · Ramipril · Atorvastatin ·
Insulin**, je So wirkt es · Nebenwirkungen · Das erwartest du · Gefährlich — du findest ihn so · Sofort tun. Wirkstofffakten blau (Apotheken
Umschau, Shop Apotheke, abgerufen 04.11.2026), Notfallschritte grün aus Notfälle/Diabetes/Bewegung, Szenarien gelb. **Keine Dosierungen, keine
Handelsnamen.** Für künftige Artikel dieselben fünf Zeilen.
**Seit 05./07.11.2026 mehrere Artikel** (ihre Freigabe: *„écrire deux autres maladies … que on a déjà étudié“*, auf Nachfrage gewählt:
**Diabetes, Asthma, MS, Hypertonie**). Jeder Artikel liegt als Fragment in `krankheiten/artikel/<id>.html` (ids `<id>-k1…16`, Felder
`<id>-p1-pesr` …, `data-fertig`/`data-art="<id>"`) und wird mit `python3 krankheiten/artikel_einsetzen.py` hinter den Schlaganfall gesetzt
(nummeriert, Bibliothekseintrag → „jetzt lesen“); danach `python3 bibliothek/build.py`. Geschrieben von Subagenten nach
`scratchpad/auftrag-artikel.md`, geprüft nach `auftrag-artikel-pruefung.md` (16–21 Korrekturen je Artikel). Das Buch-Skript kann jetzt
beliebig viele Artikel (Inhalt mit röm. Teilen, Lesestand `<id>-<kap>`, Abschluss je Artikel). **Weitere Artikel nur nach Freigabe.**
**Seit 07.11.2026 alle übrigen Krankheiten freigegeben** (*„ecrits les autres maladies restantes . Ecris tout“*) — sie entstehen in Viererpaketen
(Schreib-Subagent, dann Prüf-Subagent), zuerst die aus ihren Kursen. **Nachladen statt einbetten:** `artikel_einsetzen.py` setzt in
`krankheiten/index.html` nur noch **Platzhalter** `<article id data-laden="<id>.html">` (Kopf, Kapitelüberschriften, Prüfungsfragen); das Buch
lädt den ganzen Artikel erst beim Öffnen per `fetch('artikel/<id>.html')` (immer nur einer neben dem Schlaganfall, zuletzt offener in
`krankheiten-offen-v1`). **Beim Veröffentlichen beider Seiten (Bibliothek und Einzel-Link) jede Datei mitschicken:**
`files {"artikel/<id>.html": "krankheiten/artikel/<id>.html"}`. Neue Artikel in `REIHE` von `artikel_einsetzen.py` eintragen. Lokal testen:
`bibliothek/artikel` ist ein Symlink (in `.gitignore`), `python3 -m http.server` im Repo.
**Seit 08.11.2026 wieder gebremst** (*„si tu finis de publier cette leçon, fais la liste des autres restants et on fera une leçon par jour
lorsque je te dirai“*): nach Osteoporose, Angststörungen und Zwangsstörungen **keinen neuen Artikel von selbst anfangen**. Ab dann **ein
Artikel pro Tag, nur wenn sie es sagt**. Fallnamen: jeder Abschlussfall bekommt eine Initiale, die in keinem anderen Artikel vorkommt
(nie „J.“ — das ist ihr echter Patient Herr J.).
**12.11.2026 — 18 weitere Artikel auf ihren Auftrag** (*„fait 16, 17, 18, 22, 15, 14, 13, 12, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1“*): Arteriosklerose, Hyperthyreose, Lungenkrebs, Tuberkulose, Durchfall beim Kind, Harninkontinenz, Neurodermitis und Krätze, Morbus Bechterew, Hypotonie, Zystitis, Bipolare Störung, Rheumatoide Arthritis, Leberzirrhose, MRSA, Hepatitis B und C, HIV/AIDS, Adipositas, Hypothyreose — alle geschrieben, unabhängig geprüft (5–25 Korrekturen je Artikel) und veröffentlicht (42 Artikel). Aufträge liegen jetzt im Repo: `krankheiten/auftrag/schreiben.md`, `pruefen.md`, `plan-12-11.md`; Fallnamen dort (Vornamen statt Initialen). **Neue Artikel kommen nur ins Buch, wenn ihre id in `krankheiten/auftrag/freigegeben.txt` steht** (nach der Prüfung eintragen). Arzneimittel: auch Anwendungshäufigkeit/-dauer gilt als Dosierung. Noch offen auf ihrer Liste: Brustkrebs, Darmkrebs, Prostatakrebs, Norovirus, Influenza, Gastritis, Ulkus, Reizdarmsyndrom, Nierensteine, Leichtes SHT.
**Prüfungsmodus Pflegeplanung (ihr Wunsch 05.11.2026):** in Kap. 16 jedes Artikels Uhr **1 h 30** (`krankheiten-uhr-v1`), danach Felder
gesperrt, Knopf „Abgeben und korrigieren lassen“: Abgabe in der Datenbank der Bibliothek (`abgaben/<nutzer>` Kopf mit Name +
`abgaben/<nutzer>/plaene/<id>`), Korrektur sofort über die Fähigkeit `sample` (ihr eigenes Claude-Konto, Zustimmung beim ersten Mal) als
JSON mit **Übungsnote nach eigenem Raster** (100 Punkte → 1–6, so auf der Seite gekennzeichnet, keine Schulnote). **Ich kann Abgaben im Chat
lesen** (`ArtifactData list abgaben`, dann `abgaben/<id>/plaene`) und eine eigene Korrektur ins Feld `claudeKorrektur` schreiben — die Seite
zeigt sie als „Korrektur von Claude im Chat“. **Name + Stand auf allen Geräten:** `bibliothek/_regal.html` fragt „Wer liest?“
(`bib-name`) und spiegelt alle Schlüssel `krankheiten-…`, `zf-…`, `bib-…` in `data/users/<id>/bibliothek` (nur mit claude.ai-Anmeldung;
sonst nur dieses Gerät). Fähigkeiten der Bibliothek: `db` (Regeln abgaben), `user`, `sample`.
**Sync repariert (11.11.2026)**, ihre Meldung *„sur mon iPad … je suis obligé de reprendre“*: vorher holte die Seite den Stand nur beim ersten Laden, und ein Gerät mit altem Stand überschrieb beim Speichern den neueren im Konto. Jetzt: vor jedem Speichern holen und je Schlüssel mischen (neuerer gewinnt); beim Zurückkehren auf den Tab (`visibilitychange`, `pageshow`) holen und, wenn etwas Neues kam, die Seite neu laden (bei offenem Buch erst nach dem Zuklappen); beim Verlassen sofort speichern. **Gilt nur mit claude.ai-Anmeldung, gleiches Konto auf allen Geräten** — der eingetippte Name ist nur Anzeige, kein Schlüssel. Ohne Anmeldung zeigt das Regal eine Warnung.
**Sync-Fehler 22.11.2026** (*„je ne vois pas où je me suis arrêté … les chapitres cochés“*): im Konto standen `null`-Einträge (gelesen, Name), die alle Geräte löschten. Jetzt: Löschung nur bei ausdrücklichem `removeItem` (Liste `sync-weg-v1`); JSON-Objekte (gelesen, fragen, fertig …) werden **feldweise zusammengelegt**, ein Haken geht nie mehr verloren; die Bücher löschen keine Felder mehr, sondern setzen 0/''/null. Nur der Bibliothek-Link synchronisiert, nicht der Einzel-Link.
**22.11.2026 — erster Grundlagen-Artikel** (*„je viens d'ajouter des dossiers dans Google Drive … aide-moi à répondre les feuilles de questions“*): Drive-Ordner `13gADJgaO76ggn4v0ofl9PC1QaBm4oRL8` = Anatomie CE 09 UE 3 (Nervensystem, Gehirn) mit 3 Fragenblättern. Texte wörtlich in `schulung-nervensystem/quellen/`; Artikel `nervensystem` (16 Kap., ohne Medikamententeil), Kap. 14 = ihre drei Fragenblätter wörtlich mit Musterantworten; geprüft (17 Korrekturen), in `freigegeben.txt` und am Ende von `REIHE`.
**23.11.2026 — Demenz-Kurs ergänzt** (*„je viens d'ajouter d'autre document de Demenz“*): Drive-Dateien `Demenzformen.pdf` (Kurs CE 09 UE 3, K. Schnapp-Benend) und `Fallbeispiele Demenzformen.pdf` (5 Fälle) wörtlich in `schulung-demenz/quellen/demenzformen.md` und `fallbeispiele-demenzformen.md`. In `krankheiten/artikel/demenz.html`: Kap. 6 neuer Abschnitt „Die vier Formen + Mischform“ (Definition, primär/sekundär, MCI, Delir-Abgrenzung, Vergleichstabelle; grün aus dem Kurs), Kap. 14 fünf neue Fallbeispiel-Fragen (Operator Beurteilen; 1 Alzheimer, 2 Vaskulär, 3 Lewy, 4 Frontotemporal, 5 Mischform). Geprüft (1 Korrektur), 16 Kapitel unverändert, veröffentlicht.
**23./24.11.2026 — Kitwood ergänzt** (*„je viens d'ajouter des documents encore sur demenz"*, gewählt: Fall Frau Braun + Artikel anreichern): Drive-Dateien zu Tom Kitwood wörtlich in `schulung-demenz/quellen/kitwood-personenzentriert.md`, `kitwood-dcm.md`, `fallbeispiel-der-typische-alltag.md`. In `krankheiten/artikel/demenz.html`: Kap. 12 neuer Abschnitt „Personenzentrierte Pflege nach Tom Kitwood" (5 Ursachenkomplexe, NDB/herausforderndes Verhalten, 17 bösartige Verhaltensweisen, 12 positive Interaktionen, 4 Gefühle des Wohlbefindens, DCM), Kap. 14 vier neue Fragen (Frau Braun Beurteilen AFB III; Nennen; Erklären; Beschreiben DCM). Unabhängig geprüft (2 Korrekturen: Zitat „Urvertrauen und Hoffnung", En-bref), Struktur unverändert (16 Kapitel, 12 Felder, Kap. 14 jetzt 19 Fragen), veröffentlicht (krankheiten v50, bibliothek v57).
**24.11.2026 — Schmerz- und Ernährungsquellen gesichert** (*„j'ai ajouté encore d'autres dossiers"*): CE 09 UE 03 „Schmerzen bei Demenz" (M. Kaul) wörtlich in `schulung-demenz/quellen/schmerz-wahrnehmung-weiterleitung.md` (Nozizeptoren, A-delta/C/A-beta-Fasern, Opioid-Regel) und `schmerzmanagement-bei-demenz.md` (DNQP, IASP/McCaffery, Teufelskreis, Screening/Assessment/Monitoring, Selbst- vor Fremdeinschätzung, Instrumente BESD/Doloplus/ECPA/BISAD/ZOPA/PAIC15, WHO-Stufenschema, nicht-medikamentöse Maßnahmen). Dazu `Skript Ernaehrung bei Demenz PF.pdf` (Schluckstörung, gestörte Wahrnehmung, Bewegungsdrang, Apraxie, PEG-Entscheidung, Dysphagie je Demenzform) und die zwei Übungsblätter. **Eingearbeitet** in `demenz.html` (Schreib- + Prüf-Subagent): Kap. 7 „Schmerz — wenn der Mensch ihn nicht sagen kann" (vier Indikatorgruppen, A-delta/C/A-beta-Fasern + Gate-Control, Opioid-Regel), Kap. 8 Schmerzeinschätzung (Screening→Assessment→Monitoring, Instrumente), Kap. 10 Schmerzmittel (WHO-Prinzip, Nebenwirkungen), Kap. 11 nicht-medikamentöse Maßnahmen, Kap. 12 „Essen und Trinken bei Demenz" (Will/Kann, Schluckstörung, Dysphagie je Form, PEG, Mangelernährung), Kap. 14 vier neue Fragen. Prüfung: 4 Korrekturen (Wärme gehört NICHT zum A-beta-Gate-Control — nur Berührung/Massage). Keine Dosierungen/Markennamen, Struktur unverändert (16 Kapitel, 12 Felder), veröffentlicht (krankheiten v51, bibliothek v58).

## Meine Bibliothek — EIN Link mit beiden Büchern (seit 03.11.2026)

`bibliothek/index.html` → `https://claude.ai/artifact/V1vQL7BQP2fFnYa1FUc2bx` (Icon „library“). Ihr Wunsch: *„Un seul lien qui va contenir le livre
[Meine Kurse zusammengefasst] et [Krankheiten verstehen] … les livres sont fermés … j'ouvre le livre, il peut refermer le livre … quand je
reviens, ça me met où j'ai été … quand on finit tout d'étudier, il y a les questions … für alle Krankheiten.“*
Zwei geschlossene Bücher auf dem Tisch; Klick → der Einband fliegt langsam ins Bild und schlägt sich auf; „Schließen ✕“ oder Esc klappt
zu und legt das Buch zurück. Die Stelle merken die Bücher selbst (`krankheiten-stelle-v1`, `zf-stelle-v1`).
**Gebaut, nicht gepflegt:** `python3 bibliothek/build.py` setzt die Seite aus `krankheiten/index.html` und `zusammenfassungen/index.html`
zusammen (Rahmen `#kh`/`#zf`, Styles darauf eingegrenzt, Regal aus `bibliothek/_regal.html`). `zusammenfassungen/build.py` ruft es mit auf;
**nach jeder Änderung an `krankheiten/index.html` von Hand bauen** und die Bibliothek mitveröffentlichen. Die beiden Einzel-Links bleiben.
Die Bücher erkennen `window.BIBLIOTHEK` und starten dann nicht selbst (`BIB.melde(...)`).
**Springen (08.11.2026)**, ihr Wunsch *„aller sur n'importe quelle page … ou sur n'importe quel thème … sans tout feuilleter“*: in beiden
Büchern ein Knopf **☰ Springen** in der Leiste (auch am Handy) → Liste aller Teile/Artikel/Kapitel bzw. Kurse (bei aufgeschlagener
Zusammenfassung auch ihre Überschriften) mit Seitenzahl und Suche, „Seite … Los“, Schieberegler, „↩ Zurück zur Stelle vorher“. Code
`springenEinbauen()` steht in `krankheiten/index.html` **und** `zusammenfassungen/_template.html` — Änderungen in beiden nachziehen.
**Fragen:** Im Krankheiten-Buch hat jede Prüfungsfrage „✓ gewusst / ✗ noch nicht“ (`krankheiten-fragen-v1`), jedes Fragenkapitel einen Stand,
und am Ende steht **Teil III „Fragen zu allen Krankheiten“** — alle Fragen aller Artikel gemischt, wächst mit jedem neuen Artikel von selbst.
Im Moment nur Schlaganfall. Für „Meine Kurse“ gibt es keine Fragen (die Inhalte liegen in den einzelnen Kurs-Seiten, nicht im Buch).
**08.11.2026 — eigene Website geplant** (ihr Wunsch: *„un lien dont on n'a pas besoin de Claude … n'importe qui peut ouvrir … il rentre son
nom, son historique reste … tous les exercices qu'il a envoyés pour avoir la correction … il peut revenir … continuer où il s'était arrêté“*).
Gewählt: **„Site + correction auto“**. Plan: statische Seite auf **GitHub Pages** (Repo ist öffentlich), **Supabase** (Region Frankfurt) für
Anmeldung mit **Name + geheimem Code** (Supabase Auth, E-Mail-Bestätigung aus), Fortschritt (dieselben Schlüssel `krankheiten-`/`zf-`/`bib-`)
und Abgaben; Korrektur über eine **Edge Function** mit ihrem **Anthropic-API-Schlüssel** als Supabase-Secret `ANTHROPIC_API_KEY` — **den
Schlüssel nie im Chat und nie im Repo**; das Supabase-Token nur über das sichere Formular. Die Claude-Bibliothek bleibt bis zur Umstellung.
**Noch am selben Tag zurückgenommen:** *„Si n'importe qui peut ouvrir le lien déjà avec Claude sans se connecter … on reste comme ça.“* — **kein eigener Site**, die Claude-Bibliothek bleibt. Ihr wurde gesagt: ohne Claude-Anmeldung bleibt der Stand nur auf dem jeweiligen Gerät, und die automatische Korrektur braucht eine Anmeldung.

## Schulungen und Klausuren

**Nächste Klausur: 15.01.2027** — Verdauungstrakt (vom Kurs gewählt, Info 11.12.2026) + Gesundheitsförderung, Prävention, Beratung zu diesem Organsystem. Plakate und Übungsklausur: `schulung-verdauung/plakate/`, `schulung-praevention/plakate/` (geprüft 22.12.2026). Vorher (Nachricht vom 23.11.2026): Auf Nachfrage gewählt: **„Je dépose les cours dans Drive“** — sie legt die Kurs-PDFs (mit dem Organsystem) in Google Drive; dann lesen, Zusammenfassung + Probeklausur + Lernplan bis 15.01. bauen. Bis dahin nichts erfinden.

- **`zusammenfassungen/`** — **der einzige Schulungs-Link. Nur die zusammengefassten Kurse und
  ihre Erklärungen.** → `https://claude.ai/artifact/7nrNDXtzTUdMquigJJzvZj` (Favicon 📖).
  Auf ihren Wunsch vom 16.09.2026: *„creer un lien uniquement pour les cours résumés et leurs
  explications."* Gebaut mit `python3 zusammenfassungen/build.py` aus
  `schulungen/schulungen.json`. Aufgenommen wird nur, was einen Lesestoff-Link hat
  (`links.zusammenfassung` oder `links.schulung`); Quellen-PDFs, Kurs-PDFs und Dateilisten
  bleiben draußen. Die Seite hat einen **Fortschrittsring**, je Kurs einen Haken **„gelesen"**
  (im `localStorage`), eine Karte **„Als Nächstes"** mit dem ältesten ungelesenen Kurs und einen
  Filter **„nur die offenen"**. **Nach jeder neuen Schulung mitbauen und mitveröffentlichen.** **Seit 03.11.2026 ein Buch** wie „Krankheiten verstehen“ (Einband tannengrün): Titelblatt mit Ring, Inhalt mit Suche und „Als Nächstes“, je Kurs eigene Seiten (Kopf, Knopf zur Zusammenfassung, Haken, „Was drinsteht“ aus `hinweis`, an ` · ` und Satzgrenzen geteilt). Haken-Schlüssel `zf-gelesen-…` unverändert.
  **Seit 04.11.2026 steht der ganze Text jeder Zusammenfassung im Buch** (ihr Wunsch: *„Ich kann nicht diese Link öffnen in diesem
  Buch … alles wieder in dem Buch, damit ich die Zusammenfassung in dem Buch lesen kann“*). `node zusammenfassungen/lesestoff.js` öffnet
  jede Zusammenfassung in Chromium und schreibt Inhalt + CSS (eingegrenzt auf `#zfansicht .zfl`, ohne Dunkelmodus, fixed/sticky → static,
  ids mit Präfix, relative Links → GitHub) nach `zusammenfassungen/lesestoff.json`; `build.py` nimmt es von dort (`D.lesen`). Im Buch: Knopf
  „📖 Zusammenfassung hier im Buch lesen“ → der Text wird ab der nächsten Seite gesetzt (Blöcke, die nicht passen, wandern weiter oder
  werden zerlegt; lange Absätze an Satzgrenzen; Tabellenkopf wiederholt). **Immer nur eine aufgeschlagen** (`zf-offen-v1`), sonst wird es
  zu langsam; Lesezeichen genau (jedes Element hat eine Marke). **Nach jeder neuen oder geänderten Zusammenfassung erst `lesestoff.js`,
  dann `build.py`.** Kurse ohne `zusammenfassung.html` stehen in `DATEI` in `lesestoff.js`.
  **Seit 04.11.2026 werden die Zusammenfassungen NEU GESCHRIEBEN** (ihr Wunsch: *„Die Zusammenfassung müssen sehr gut erklärt … einfach
  … auf genau den PDF … mit der Skill“*). Auf Nachfrage gewählt: **erst ein Testkurs**, Skill **pflege-pdf-experte**, die neue Fassung
  **ersetzt** die alte (alte in der Git-Historie). **Testkurs = Diabetes** (`schulung-diabetes/zusammenfassung.html`): PDFs aus dem
  Drive-Ordner geladen (11 Dateien, alle Seiten gelesen, Bildfolien angesehen), Aufbau: Kernsatz · „Auf einen Blick“-Schema · 12 Themen
  mit ★, Tabelle/Schema, **Merke** und 🇫🇷-Zeile, Quelle mit Seiten · Top 10 · 5 Prüfungsfragen (nur ihre Operatoren) · Spickzettel ·
  „Woraus gebaut“. Kurze Sätze, B1, Fachwörter in Klammern erklärt, Herleitungen markiert. Vor der Abgabe prüft ein unabhängiger
  Subagent gegen die Seitentexte (beim Diabetes 30 Korrekturen). **Die übrigen 20 Kurse erst, wenn sie den Testkurs freigibt.**
  **Ihre Rückmeldung am 04.11.2026 abends:** *„c'est bien, mais il faut encore plus d'explications … une définition claire et nette …
  bien expliquer les symptômes, les thérapies, les Ursachen, les causes“*. Deshalb zweite Fassung, **16 Kapitel**: Definition im Wortlaut
  der Folie **und** Wort für Wort einfach (Kasten `.def`) + Grundwörter-Liste · „Was im Körper passiert: mit/ohne Insulin“ · Ursachen
  (Typ-1-Kette, Typ-2-Teufelskreis, Risikofaktoren, metabolisches Syndrom, andere Formen, GDM) · **Symptome je mit „Warum?“** · Folgeschäden ·
  Notfälle und Hypoglykämie mit Ursache/Zeichen/Therapie **je mit „Warum?“**. Nicht belegte Gründe stehen als „nennen deine Folien nicht“
  oder mit Abzeichen **Herleitung**. Diese Gliederung gilt für alle weiteren Kurse.
  **Am 04.11.2026 freigegeben** (*„C'est très bien. Fais les autres cours comme ça.“*) — **alle 20 übrigen Buch-Kurse am selben Tag neu
  geschrieben**, je ein Schreib-Subagent (Auftrag: `scratchpad/auftrag-zusammenfassung.md`, Quellen aus Drive bzw. `quellen/`, jede Seite
  gelesen, Bildfolien angesehen/OCR) und danach ein **unabhängiger Prüf-Subagent** gegen die Seitentexte (`auftrag-pruefung.md`; 10–41
  Korrekturen je Kurs). Asthma hat jetzt eine eigene `schulung-asthma/zusammenfassung.html` (im Buch statt `asthma.html`; `asthma.html`
  bleibt unverändert). Die Einzel-Artifacts der Zusammenfassungen sind **nicht** neu veröffentlicht — gelesen wird im Buch. Im Buch-Umbruch
  (`_template.html`) neu: zu hohe Tabellenzeilen werden an Satzgrenzen in zwei Zeilen geteilt (`zeileTeilen`), Fließtext/`li` auch auf
  leerer Seite an Satzgrenzen oder „·“.
- **`schulungen/` — die alte Übersichtsseite ist am 16.09.2026 auf ihren Wunsch gelöscht.**
  Ihr Wortlaut: *„Du musst 📚 Schulungen mit allen Quellen löschen."* Das Artifact
  `70ca4043-…` existiert **nicht mehr** und darf **nicht neu angelegt werden**.
  **Aber `schulungen/schulungen.json` bleibt** — sie ist die Datenquelle der
  Zusammenfassungsseite. Dort wird weiterhin jede neue Schulung eingetragen;
  `schulungen/build.py` und `schulungen/index.html` werden **nicht mehr veröffentlicht**.
  Die Original-PDFs liegen unverändert im Repo (`schulung-*/quellen/`, `PDFs*/`) und sind
  über GitHub erreichbar.
- `schulung-pflegeplanung/` — Pflegeplanung in fünf Tagen (siehe oben)
- `klausuren/` — Klausur-Protokoll, gebaut aus `klausuren.json` + `build.py`
- `schulung-recht/uebungsfaelle.html` — neun Übungsfälle im Schema der Dozentin

Beim Recht gilt: **nur** die neun Tatbestände der Dozentin
(§§ 223, 203, 239, 212, 303, 323c, 221, 216, 267 StGB). Es gibt **kein** eigenes
Fahrlässigkeitsdelikt — Körperverletzung ist immer § 223, und Vorsatz oder
Fahrlässigkeit wird erst in **III. Schuld** entschieden.

Alle Artifact-Links bleiben stabil. Für eine bestehende Seite **nie** eine neue URL
anlegen — immer denselben `file_path` bzw. dieselbe `url` verwenden.

---

## Prüfungsplan telc B2 — eigene Seite

`deutsch-taeglich/pruefung.html` → `https://claude.ai/code/artifact/46864e04-1000-4201-8cf3-d76d6c889c1d`
Favicon 🎯. Enthält das offizielle Format mit allen Punkten, die Bestehensgrenze, die Notenskala,
die 16 Themen und die Anmeldekriterien. Bei jeder Änderung am Prüfungsformat **zuerst hier**
nachsehen und diese Seite mitpflegen.
