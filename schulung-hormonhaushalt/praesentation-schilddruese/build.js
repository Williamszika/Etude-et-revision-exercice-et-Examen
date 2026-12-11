const pptxgen = require("pptxgenjs");
const { applyTheme } = require("/root/.claude/skills/synced/ba7bd801-f507-49c7-ae51-baa9a3531756_d9733f71-8fda-47e9-9047-d88259d37c72/pptx/scripts/apply_theme.js");
const sizeOf = (f) => { const b = require("fs").readFileSync(f); return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) }; };

const THEME = {
  name: "Schilddruese Referat",
  headFontFace: "Cambria",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "262626", lt1: "FFFFFF", dk2: "2E4A5C", lt2: "EEF3F2",
    accent1: "2E6E73", accent2: "B5523B", accent3: "7A9E9F", accent4: "D9A441",
    accent5: "5B6770", accent6: "8C6E5D", hlink: "2E6E73", folHlink: "5B6770",
  },
};

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.33 x 7.5
pres.author = "Williams";
pres.title = "Die Schilddrüse und ihre Erkrankungen";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
const C = pres.SchemeColor;

const FOOT = "Die Schilddrüse und ihre Erkrankungen · CE 05 UE 5";

pres.defineSlideMaster({
  title: "Titelfolie",
  background: { color: C.background1 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.7, y: 2.2, w: 6.6, h: 1.9, fontSize: 40, bold: true, color: C.text2, valign: "bottom", align: "left", margin: 0 }, text: "" } },
    { placeholder: { options: { name: "body", type: "body", x: 0.7, y: 4.3, w: 6.6, h: 1.6, fontSize: 18, color: C.accent5, valign: "top", margin: 0 }, text: "" } },
  ],
});

pres.defineSlideMaster({
  title: "Titel und Inhalt",
  background: { color: C.background1 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.4, w: 12.1, h: 0.9, fontSize: 32, bold: true, color: C.text2, valign: "middle", align: "left", margin: 0 }, text: "" } },
    { text: { text: FOOT, options: { x: 0.6, y: 7.0, w: 8, h: 0.3, fontSize: 10, color: C.accent5, margin: 0 } } },
  ],
  slideNumber: { x: 12.2, y: 7.0, w: 0.5, h: 0.3, fontSize: 10, color: C.accent5, align: "right" },
});

let n = 0;
function content(title, section) {
  const s = pres.addSlide({ masterName: "Titel und Inhalt", sectionTitle: section });
  s.addText(title, { placeholder: "title" });
  return s;
}
function bullets(s, items, opt) {
  const arr = items.map((t, i) => {
    const o = { bullet: true, breakLine: i < items.length - 1, paraSpaceAfter: 8 };
    if (typeof t === "string") return { text: t, options: o };
    return { text: t.text, options: Object.assign(o, t.opt || {}) };
  });
  s.addText(arr, Object.assign({ fontSize: 18, color: C.text1, valign: "top", isTextBox: true, margin: 0 }, opt));
}
function picture(s, file, box, caption, name) {
  const { w, h } = sizeOf(file);
  let pw = box.w, ph = (box.w * h) / w;
  if (ph > box.h) { ph = box.h; pw = (box.h * w) / h; }
  const px = box.x + (box.w - pw) / 2, py = box.y + (box.h - ph) / 2;
  s.addImage({ path: file, x: px, y: py, w: pw, h: ph, altText: name, objectName: name });
  if (caption) s.addText(caption, { x: box.x, y: py + ph + 0.05, w: box.w, h: 0.3, fontSize: 10, italic: true, color: C.accent5, isTextBox: true, margin: 0, align: "left" });
}

// 1 Titel
pres.addSection({ title: "Einstieg" });
let s = pres.addSlide({ masterName: "Titelfolie", sectionTitle: "Einstieg" });
s.addText("Die Schilddrüse und ihre Erkrankungen", { placeholder: "title" });
s.addText("Referat · CE 05 UE 5 Hormonhaushalt\nWilliams · Pflegeausbildung, 2. Ausbildungsjahr\n11.12.2026", { placeholder: "body" });
picture(s, "img/lage.png", { x: 7.8, y: 0.8, w: 4.9, h: 5.6 }, "Abb.: Lage der Schilddrüse (Kursunterlagen)", "Bild Lage");
s.addNotes("Guten Morgen. Ich heiße Williams. Heute spreche ich über die Schilddrüse und ihre Erkrankungen. Die Schilddrüse ist klein, aber sie steuert fast den ganzen Stoffwechsel. Deshalb ist sie auch für uns in der Pflege wichtig. Mein Vortrag dauert ungefähr zehn Minuten.");

// 2 Gliederung
s = content("Gliederung", "Einstieg");
bullets(s, [
  "Lage und Aufbau",
  "Hormone T3 und T4, Jod",
  "Regelkreis und Wirkungen",
  "Erkrankungen: Struma, Hypothyreose, Hyperthyreose",
  "Operation und Pflege danach",
  "Fallbeispiel Frau K.",
].map((t, i) => (i + 1) + ".  " + t).map(t => ({ text: t, opt: { bullet: false } })), { x: 0.6, y: 1.7, w: 11.5, h: 4.8, fontSize: 24 });
s.addNotes("Zuerst zeige ich, wo die Schilddrüse liegt und wie sie aufgebaut ist. Danach erkläre ich die Hormone und den Regelkreis. Dann kommen die drei wichtigsten Erkrankungen. Am Ende spreche ich über die Pflege nach einer Operation und über ein Fallbeispiel.");

// 3 Lage
pres.addSection({ title: "Grundlagen" });
s = content("Lage und Aufbau", "Grundlagen");
bullets(s, [
  "Schmetterlingsform",
  "Liegt vor der Luftröhre, unterhalb des Kehlkopfs",
  "Zwei Lappen, verbunden durch den Isthmus",
  "Vier Nebenschilddrüsen an der Rückseite: bilden Parathormon",
  { text: "Pflege: Halsumfang und Schluckbeschwerden beobachten", opt: { bold: true, color: C.accent1 } },
], { x: 0.6, y: 1.6, w: 6.3, h: 4.8 });
picture(s, "img/nebensd.png", { x: 7.3, y: 1.4, w: 5.4, h: 5.1 }, "Abb.: Schilddrüse von hinten mit Nebenschilddrüsen (Kursunterlagen, Folie 5)", "Bild Nebenschilddruesen");
s.addNotes("Die Schilddrüse hat die Form von einem Schmetterling. Sie liegt vorne am Hals, vor der Luftröhre und unter dem Kehlkopf. Sie hat zwei Lappen. In der Mitte verbindet sie der Isthmus. Hinten liegen vier kleine Nebenschilddrüsen. Sie bilden Parathormon für das Kalzium. In der Pflege beobachten wir den Halsumfang und ob der Patient Probleme beim Schlucken hat.");

// 4 Hormone & Jod
s = content("Zwei Hormone brauchen Jod: T3 und T4", "Grundlagen");
const card = (x, head, lines) => {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.6, w: 3.9, h: 2.9, fill: { color: C.background2 }, line: { color: C.background2 }, rectRadius: 0.08, objectName: "Karte " + head });
  s.addText(head, { x: x + 0.3, y: 1.8, w: 3.3, h: 0.5, fontSize: 22, bold: true, color: C.accent1, isTextBox: true, margin: 0 });
  s.addText(lines.map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < lines.length - 1, paraSpaceAfter: 6 } })), { x: x + 0.3, y: 2.4, w: 3.4, h: 2.0, fontSize: 16, color: C.text1, valign: "top", isTextBox: true, margin: 0 });
};
card(0.6, "T3 (Trijodthyronin)", ["aktive Form", "drei Jodatome", "steigert Stoffwechsel, Herzschlag und Wärme"]);
card(4.7, "T4 (Thyroxin)", ["Speicherform, schwächer wirksam", "vier Jodatome", "im Blut 10-mal mehr als T3"]);
s.addText([
  { text: "Jodbedarf: ca. 200 µg pro Tag", options: { bold: true, breakLine: true } },
  { text: "Schwangere 230 µg · Stillende 260 µg", options: { breakLine: true } },
  { text: "Quellen: Seefisch, Milch, Eier, jodiertes Kochsalz" },
], { x: 0.6, y: 4.8, w: 8.0, h: 1.4, fontSize: 18, color: C.text1, valign: "top", isTextBox: true, margin: 0, paraSpaceAfter: 4 });
picture(s, "img/jod.png", { x: 9.0, y: 1.6, w: 3.7, h: 4.6 }, "Abb.: Jodversorgung weltweit (Kursunterlagen, physiologie.cc)", "Bild Jod");
s.addNotes("Die Schilddrüse bildet zwei Hormone: T3 und T4. T3 ist die aktive Form. Es hat drei Jodatome. T4 ist die Speicherform und hat vier Jodatome. Im Blut gibt es zehnmal mehr T4 als T3. Für beide Hormone braucht der Körper Jod, ungefähr 200 Mikrogramm am Tag. Schwangere und Stillende brauchen mehr. Jod finden wir in Seefisch, Milch, Eiern und in jodiertem Salz.");

// 5 Regelkreis
s = content("Der Regelkreis funktioniert wie ein Thermostat", "Grundlagen");
s.addText([
  { text: "Hypothalamus → TRH", options: { breakLine: true } },
  { text: "Hypophyse → TSH", options: { breakLine: true } },
  { text: "Schilddrüse → T3 / T4" },
], { x: 0.6, y: 1.6, w: 6.0, h: 1.7, fontSize: 24, bold: true, color: C.accent1, valign: "top", isTextBox: true, margin: 0, paraSpaceAfter: 6 });
bullets(s, [
  "Zu viel T3/T4 im Blut hemmt TRH und TSH",
  "Zu wenig T3/T4 regt TRH und TSH an",
  "Bild aus dem Unterricht: Heizung = Schilddrüse, Thermostat = Hypophyse",
  "Wirksam ist nur das freie Hormon (fT3, fT4)",
], { x: 0.6, y: 3.6, w: 6.4, h: 3.0 });
picture(s, "img/regelkreis.png", { x: 7.5, y: 1.4, w: 5.2, h: 5.3 }, "Abb.: Regelkreis (Thiemes Pflege, 11. Aufl. 2009, in den Kursunterlagen)", "Bild Regelkreis");
s.addNotes("Die Schilddrüse arbeitet nicht allein. Der Hypothalamus gibt TRH ab. Dann bildet die Hypophyse TSH. TSH sagt der Schilddrüse: Bilde T3 und T4. Wenn genug Hormon im Blut ist, bremst das TRH und TSH. Wenn zu wenig Hormon da ist, steigt das TSH. Das ist wie ein Thermostat und eine Heizung. Wirksam ist nur das freie Hormon, also fT3 und fT4.");

// 6 Wirkungen
s = content("Wirkungen der Schilddrüsenhormone", "Grundlagen");
const rows = [["Herz", "Puls und Schlagkraft steigen"], ["Muskeln", "Aufbau wird gefördert"], ["Wärme", "Körpertemperatur und Grundumsatz steigen"], ["Gehirn", "Wachstum und Reifung; bei Kindern nicht reversibel"]];
s.addTable(rows.map(r => [{ text: r[0], options: { bold: true, color: C.accent1 } }, { text: r[1] }]), { x: 0.6, y: 1.7, w: 6.4, colW: [1.6, 4.8], fontSize: 17, color: C.text1, border: { type: "solid", pt: 0.75, color: "C9D3D2" }, rowH: 0.75, valign: "middle", margin: 0.1 });
picture(s, "img/wirkung.png", { x: 7.4, y: 1.5, w: 5.3, h: 5.1 }, "Abb.: Wirkungen von T3/T4 (Elsevier 2007, in den Kursunterlagen)", "Bild Wirkungen");
s.addNotes("Die Hormone wirken fast überall im Körper. Am Herzen steigen Puls und Schlagkraft. Die Muskeln werden aufgebaut. Der Körper wird wärmer und verbraucht mehr Energie. Im Gehirn fördern sie Wachstum und Reifung. Bei Kindern sind Schäden hier nicht reversibel. Deshalb untersucht man alle Neugeborenen.");

// 7 Erkrankungen Vergleich
pres.addSection({ title: "Erkrankungen" });
s = content("Drei Erkrankungen im Vergleich", "Erkrankungen");
const H = (t) => ({ text: t, options: { bold: true, color: "FFFFFF", fill: { color: THEME.colors.accent1 } } });
const B = (t) => ({ text: t, options: { bold: true, color: C.accent1 } });
s.addTable([
  [H(""), H("Struma"), H("Hypothyreose"), H("Hyperthyreose")],
  [B("Labor"), "TSH, fT3, fT4 normal (euthyreot)", "TSH ↑, fT4 ↓, TPO-AK positiv", "TSH ↓, fT3/fT4 ↑, TRAK positiv"],
  [B("Ursache"), "Jodmangel", "Hashimoto (Autoimmun)", "Morbus Basedow (Autoimmun)"],
  [B("Leitsymptome"), "Druck am Hals, Schluckbeschwerden, Atemnot im Liegen", "Müdigkeit, Kälte, Puls langsam, Gewicht ↑", "Unruhe, Schwitzen, Puls schnell, Gewicht ↓"],
  [B("Therapie"), "Operation", "Hormon als Tablette", "Medikamente, Operation, Radiojod"],
], { x: 0.6, y: 1.6, w: 12.1, colW: [2.1, 3.3, 3.3, 3.4], fontSize: 15, color: C.text1, border: { type: "solid", pt: 0.75, color: "C9D3D2" }, valign: "middle", margin: 0.08, rowH: [0.5, 0.95, 0.75, 1.1, 0.75] });
s.addText("Quelle: Gruppenarbeit und Ergebnissicherung, CE 05 UE 5", { x: 0.6, y: 6.3, w: 8, h: 0.3, fontSize: 10, italic: true, color: C.accent5, isTextBox: true, margin: 0 });
s.addNotes("Hier sehen Sie die drei Erkrankungen nebeneinander. Bei der Struma ist die Schilddrüse vergrößert, meistens durch Jodmangel. Die Hormone sind normal. Bei der Hypothyreose gibt es zu wenig Hormon. Das TSH ist hoch, weil die Hypophyse mehr anregen will. Bei der Hyperthyreose gibt es zu viel Hormon, deshalb ist das TSH sehr niedrig. Beide Funktionsstörungen sind oft Autoimmunerkrankungen.");

// 8 Hypo vs Hyper
s = content("Zu wenig oder zu viel Hormon: die Symptome", "Erkrankungen");
const col = (x, head, sub, items, color) => {
  s.addText(head, { x, y: 1.55, w: 5.8, h: 0.5, fontSize: 24, bold: true, color, isTextBox: true, margin: 0 });
  s.addText(sub, { x, y: 2.05, w: 5.8, h: 0.4, fontSize: 15, italic: true, color: C.accent5, isTextBox: true, margin: 0 });
  s.addText(items.map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < items.length - 1, paraSpaceAfter: 14 } })), { x, y: 2.7, w: 5.8, h: 3.9, fontSize: 21, color: C.text1, valign: "top", isTextBox: true, margin: 0 });
};
col(0.6, "Hypothyreose", "Fall Frau B., 36 Jahre", ["Herz: Puls langsam (52/min)", "ZNS: müde, antriebslos, vergesslich", "Stoffwechsel: friert, Verstopfung, nimmt zu", "Haut: trocken, Haarausfall"], C.accent1);
col(6.9, "Hyperthyreose", "Fall Frau S., 31 Jahre", ["Herz: Herzrasen (118/min)", "ZNS: unruhig, gereizt, schläft schlecht, zittert", "Stoffwechsel: schwitzt, Durchfall, nimmt ab trotz Hunger", "Augen: treten hervor, brennen, tränen"], C.accent2);
s.addShape(pres.shapes.LINE, { x: 6.6, y: 1.6, w: 0, h: 4.8, line: { color: "C9D3D2", width: 1 }, objectName: "Trennlinie" });
s.addNotes("Bei einer Unterfunktion ist alles langsam. Frau B. ist müde, friert, hat Verstopfung und nimmt zu. Ihr Puls ist nur 52. Bei einer Überfunktion ist alles schnell. Frau S. hat Herzrasen mit 118, schwitzt, ist unruhig und nimmt ab, obwohl sie viel isst. Bei Morbus Basedow können auch die Augen hervortreten. Das heißt endokrine Orbitopathie.");

// 9 OP
pres.addSection({ title: "Operation und Pflege" });
s = content("Operation an der Schilddrüse", "Operation und Pflege");
bullets(s, [
  "Enukleation: ein Knoten wird ausgeschält",
  "Subtotale Resektion: Rest bleibt (so groß wie ein Daumenendglied)",
  "Hemithyreoidektomie: ein Lappen wird entfernt",
  "Thyreoidektomie: die ganze Schilddrüse wird entfernt",
], { x: 0.6, y: 1.6, w: 5.9, h: 3.6 });
s.addText("Wann? Große Struma, Hyperthyreose, Knoten (Adenome), Schilddrüsenkrebs", { x: 0.6, y: 5.3, w: 5.9, h: 0.9, fontSize: 16, italic: true, color: C.accent5, isTextBox: true, margin: 0, valign: "top" });
picture(s, "img/op.png", { x: 6.9, y: 1.6, w: 5.8, h: 4.6 }, "Abb.: Teil- und Totalentfernung (Kursunterlagen „Operative Therapie“)", "Bild OP");
s.addNotes("Man operiert die Schilddrüse bei einer großen Struma, bei einer Überfunktion, bei Knoten oder bei Krebs. Es gibt vier Arten. Bei der Enukleation nimmt man nur einen Knoten heraus. Bei der subtotalen Resektion bleibt ein kleiner Rest. Bei der Hemithyreoidektomie entfernt man einen Lappen, bei der Thyreoidektomie die ganze Schilddrüse.");

// 10 Pflege nach OP
s = content("Worauf achten wir nach der Operation?", "Operation und Pflege");
const risk = [
  ["Nachblutung", "Verband, Hals, Atmung beobachten"],
  ["Rekurrensparese", "Stimme: Heiserkeit? Sprechen lassen"],
  ["Hypoparathyreoidismus", "Kribbeln um den Mund, Krämpfe (Kalzium ↓)"],
  ["Schluckstörung", "Schlucken beobachten, Schwellung"],
];
s.addTable([[{ text: "Gefahr", options: { bold: true, color: "FFFFFF", fill: { color: THEME.colors.accent2 } } }, { text: "Beobachten", options: { bold: true, color: "FFFFFF", fill: { color: THEME.colors.accent2 } } }]].concat(risk.map(r => [{ text: r[0], options: { bold: true } }, r[1]])), { x: 0.6, y: 1.6, w: 6.6, colW: [2.6, 4.0], fontSize: 16, color: C.text1, border: { type: "solid", pt: 0.75, color: "C9D3D2" }, valign: "middle", margin: 0.08, rowH: 0.8 });
s.addText("Außerdem: Schmerzen im Wund- und Nackenbereich, Hilfe bei Körperpflege, Kollapsgefahr bei der Mobilisation", { x: 0.6, y: 5.8, w: 6.6, h: 0.8, fontSize: 15, color: C.text1, isTextBox: true, margin: 0, valign: "top" });
picture(s, "img/recurrens.png", { x: 7.6, y: 1.5, w: 5.1, h: 5.0 }, "Abb.: N. laryngeus recurrens neben der Schilddrüse (Kursunterlagen)", "Bild Recurrens");
s.addNotes("Nach der Operation gibt es vier wichtige Gefahren. Die Schilddrüse hat viele Gefäße, deshalb kann es nachbluten. Der Nerv für die Stimmbänder, der Nervus recurrens, liegt direkt daneben. Wenn er verletzt ist, wird die Stimme heiser. Wenn die Nebenschilddrüsen verletzt sind, fehlt Kalzium. Dann kribbelt es um den Mund. Und durch die Schwellung kann das Schlucken schwer sein.");

// 11 Fallbeispiel PESR
pres.addSection({ title: "Fallbeispiel" });
s = content("Fallbeispiel: Frau K. nach Struma-OP", "Fallbeispiel");
s.addText("Frau K., 54 Jahre, Jodmangel-Struma mit kaltem Knoten. Sie hatte heute eine subtotale Resektion und hat Angst, nicht mehr normal sprechen zu können.", { x: 0.6, y: 1.5, w: 12.1, h: 0.9, fontSize: 17, italic: true, color: C.text1, isTextBox: true, margin: 0, valign: "top" });
const pesr = [
  ["P", "Gefahr einer Rekurrensparese"],
  ["E", "Operation nah am N. recurrens, Wundödem kann ihn drücken"],
  ["Risiko", "frische OP am Hals, Schwellung im Wundgebiet"],
  ["R", "wach, kann sprechen und Veränderungen selbst melden"],
];
s.addTable(pesr.map(r => [{ text: r[0], options: { bold: true, color: "FFFFFF", fill: { color: THEME.colors.accent1 }, align: "center" } }, r[1]]), { x: 0.6, y: 2.6, w: 6.2, colW: [1.1, 5.1], fontSize: 16, color: C.text1, border: { type: "solid", pt: 0.75, color: "C9D3D2" }, valign: "middle", margin: 0.08, rowH: 0.75 });
s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 7.2, y: 2.6, w: 5.5, h: 3.2, fill: { color: C.background2 }, line: { color: C.background2 }, rectRadius: 0.08, objectName: "Karte Satz" });
s.addText([
  { text: "Pflegeproblem in einem Satz", options: { bold: true, color: C.accent1, breakLine: true } },
  { text: "Frau K. hat die Gefahr einer Rekurrensparese, weil sie nah am N. recurrens operiert wurde und ein Wundödem den Nerv drücken kann. Sie kann wach sprechen und Veränderungen selbst melden.", options: { breakLine: true } },
  { text: " ", options: { breakLine: true, fontSize: 8 } },
  { text: "Ziel (SMART)", options: { bold: true, color: C.accent1, breakLine: true } },
  { text: "Eine Heiserkeit wird in den ersten 24 Stunden nach der OP sofort erkannt und dem Arzt gemeldet." },
], { x: 7.5, y: 2.8, w: 4.9, h: 2.9, fontSize: 16, color: C.text1, valign: "top", isTextBox: true, margin: 0, paraSpaceAfter: 4 });
s.addNotes("Hier ist ein Beispiel. Frau K. ist 54 Jahre alt und hatte eine Struma durch Jodmangel. Heute wurde sie operiert. Ein mögliches Pflegeproblem ist die Gefahr einer Rekurrensparese. Ich schreibe es im PESR-Format. Weil es ein Risiko ist, gibt es keine Symptome, sondern Risikofaktoren. Das Ziel ist: Eine Heiserkeit wird in den ersten 24 Stunden sofort erkannt. Dafür lasse ich Frau K. regelmäßig sprechen und höre auf ihre Stimme.");

// 12 Zusammenfassung
pres.addSection({ title: "Abschluss" });
s = content("Das Wichtigste in Kürze", "Abschluss");
bullets(s, [
  "Die Schilddrüse liegt vor der Luftröhre und bildet T3 und T4",
  "Die Hormone brauchen Jod (ca. 200 µg pro Tag)",
  "TSH aus der Hypophyse steuert die Schilddrüse",
  "Hypothyreose = alles langsam, Hyperthyreose = alles schnell",
  "Nach der OP: Blutung, Stimme, Kalzium und Schlucken beobachten",
], { x: 0.6, y: 1.6, w: 7.2, h: 4.9, fontSize: 20 });
picture(s, "img/regelkreis.png", { x: 8.4, y: 1.5, w: 4.3, h: 5.0 }, null, "Bild Regelkreis klein");
s.addNotes("Zum Schluss das Wichtigste. Die Schilddrüse bildet T3 und T4 und braucht dafür Jod. Das TSH steuert sie. Bei Unterfunktion ist alles langsam, bei Überfunktion alles schnell. Und nach einer Operation achten wir auf Blutung, Stimme, Kalzium und Schlucken. Vielen Dank. Haben Sie Fragen?");

// 13 Quellen
s = content("Quellen", "Abschluss");
s.addText([
  { text: "Text", options: { bold: true, color: C.accent1, breakLine: true } },
  { text: "Kursunterlagen CE 05 UE 5: „Schilddrüse & Erkrankungen der Schilddrüse“", options: { bullet: true, breakLine: true } },
  { text: "Kursunterlagen CE 05 UE 5: „Operative Therapie“ (R. Nienhaus)", options: { bullet: true, breakLine: true } },
  { text: "Infoblatt „Funktionsstörungen der Schilddrüse“, Gruppenarbeit und Ergebnissicherung", options: { bullet: true, breakLine: true } },
  { text: " ", options: { breakLine: true, fontSize: 8 } },
  { text: "Bilder", options: { bold: true, color: C.accent1, breakLine: true } },
  { text: "Alle Abbildungen aus den Kursunterlagen CE 05 UE 5", options: { bullet: true, breakLine: true } },
  { text: "Regelkreis: Thiemes Pflege, 11. Auflage, Georg Thieme Verlag 2009", options: { bullet: true, breakLine: true } },
  { text: "Wirkungen: Elsevier GmbH 2007 · Jodversorgung: physiologie.cc", options: { bullet: true } },
], { x: 0.6, y: 1.6, w: 12.1, h: 4.9, fontSize: 16, color: C.text1, valign: "top", isTextBox: true, margin: 0, paraSpaceAfter: 4 });
s.addNotes("Hier stehen meine Quellen. Alle Texte und Bilder kommen aus unseren Kursunterlagen.");

(async () => {
  await pres.writeFile({ fileName: "Schilddruese-Referat.pptx" });
  await applyTheme("Schilddruese-Referat.pptx", THEME);
  console.log("done");
})();
