# Présentation et Plakat : sections 5d et 5e

Suite de `pdf-cours.md` (mêmes numéros de section). La lecture avec les yeux (1b) et le test de qualité (6) y sont décrits et restent obligatoires.

---

## 5d. Präsentation : un vrai PowerPoint, au design naturel

Livrable : un fichier **.pptx** (skill pptx, chargé après avoir rassemblé le contenu), 16:9, modifiable dans Microsoft PowerPoint.

### Avant de construire
Sans indication : 10 minutes, 8–10 slides, public = la classe, langue = allemand. Ne demande que ce qui manque vraiment (durée ou consigne de l'enseignant s'il en parle).

### Structure
1. **Titelfolie** : thème, nom, classe/Kurs, date.
2. **Gliederung** (3–5 points).
3. Une idée par slide : Definition → Ursachen → Symptome → Diagnostik/Therapie → **Pflege** (le cœur) → Komplikationen, selon le thème.
4. **Praxisbezug / Fallbeispiel** : 1 slide tirée de la Station ou de l'ambulante Pflege (cas fictif).
5. **Zusammenfassung** : 3–4 points.
6. **Quellen** (texte) et **Bildquellen** (images).
7. **Fragen?**

### Texte
- Titre de slide = une phrase simple ou le sujet, comme l'écrirait un élève ; pas de slogan.
- **5 puces maximum, 8 mots par puce** ; des mots-clés, pas des phrases.
- Tout le détail va dans les **notes de l'orateur** : le texte à dire (Sprechtext) en allemand B1, phrases courtes, 60–90 secondes par slide. Il peut ensuite le répéter à l'oral (`oral-examen.md`).
- Chiffres du cours repris tels quels ; ajout hors PDF marqué dans les notes.

### Bibliothèque de styles (en choisir **un seul** par présentation ; changer d'une présentation à l'autre)
Polices présentes dans Microsoft Office uniquement.
| Style | Fond | Titres | Texte | Accent | Polices (titres / texte) |
|---|---|---|---|---|---|
| Klinik Blau | blanc | 1F3864 | 262626 | 2E75B6 | Calibri Light / Calibri |
| Salbei | F7F7F2 | 3F6B5A | 404040 | 8FB39F | Georgia / Calibri |
| Schlicht | blanc | 262626 | 404040 | C0392B | Arial / Arial |
| Warm | FBF7F0 | 5B4636 | 3A3A3A | D9822B | Cambria / Calibri |
| Dunkel (salle sombre seulement) | 1E2A38 | FFFFFF | E6E6E6 | 4FC3F7 | Segoe UI / Segoe UI |
Tailles : titres 32–40 pt, texte 20–24 pt, sources 12 pt. Numéro de page en bas à droite.

### Ce qui rend un deck naturel
Faire :
- mises en page standard d'Office (« Titel und Inhalt », « Zwei Inhalte », « Bild mit Beschriftung »), alignées à gauche ;
- 2 ou 3 mises en page qui alternent, pas la même partout ni une différente à chaque slide ;
- vraies photos et vrais schémas médicaux, un tableau simple quand on compare ;
- marges régulières, beaucoup de blanc, une seule couleur d'accent.

Ne pas faire : dégradés (surtout violets), ombres et lueurs, emojis, une icône devant chaque puce, cartes arrondies partout, tout centré, titres en forme de slogan, tirets longs dans le texte, images générées par IA, animations.

Si l'école demande d'indiquer les aides utilisées, le rappeler en une ligne dans le chat. Ne jamais écrire dans le fichier qu'il a été fait sans aide.

### Construire avec le kit
Ne pas repartir de zéro. Écrire le contenu dans un `folien.json`, puis :
`python3 scripts/praesentation.py folien.json Nom.pptx` (exemple complet : `python3 scripts/praesentation.py beispiel`).
Le kit fait un vrai fichier modifiable, avec les mises en page d'Office et l'un des 5 styles. Types de Folie : `titel`, `punkte`, `bild`, `vergleich`, `schluss`. Il ajoute lui-même la Folie « Quellen und Bildquellen ».
Il signale : plus de 5 puces ou de 8 mots, notes absentes ou trop courtes, image sans source ou sans noms allemand + latin, image introuvable. Il crée aussi les images de contrôle (`Nom-Folie-01.png`…) : **les regarder toutes**. Corriger jusqu'à « OK ».

### Images : de vraies images trouvées, jamais fabriquées (sa demande du 11.12.2026)
Il veut une présentation **comme une personne l'a faite dans PowerPoint** : des images prises dans des banques d'images, dans PowerPoint ou sur Google, et **pas d'images inventées ou générées par une IA**.
1. **Les images de son cours d'abord** : figures du PDF déjà capturées dans `bilder/` (1b). Source : « Quelle: Kursunterlagen, S. X ».
2. **Banques d'images libres** : Wikimedia Commons, Servier Medical Art (dessins médicaux, CC BY), OpenStax Anatomy & Physiology (CC BY), Openverse, Pexels, Unsplash, Pixabay.
3. **Google Images** : seulement avec le filtre de licence Creative Commons, et en vérifiant la licence sur la page d'origine avant de prendre l'image.
4. Chercher en allemand **et** en anglais (« Dekubitus Stadien », « pressure ulcer stages »). Prendre l'image qui montre **exactement** ce que dit la slide.
5. **Télécharger** : d'abord depuis l'espace de travail. Si le réseau refuse, passer par son navigateur (Claude in Chrome) pour enregistrer l'image dans un dossier connecté de son ordinateur, puis la reprendre avec les outils de l'appareil (`device_stage_files`).
6. **Plan B, sans jamais fabriquer une fausse photo** :
   - pour un schéma simple (cycle, déroulé), le **redessiner proprement** comme le ferait un élève avec les formes de PowerPoint (SmartArt, flèches, zones de texte) ;
   - sinon, laisser un cadre « Bild einfügen » avec le mot-clé de recherche et le lien de l'image choisie. Il peut aussi l'ajouter lui-même avec **PowerPoint → Einfügen → Bilder → Stockbilder** (images de stock d'Office, libres pour PowerPoint). Le dire clairement dans le message final.
- Pour chaque image : **auteur, licence, lien** → slide « Bildquellen » (petite légende sous l'image si l'école le demande).
- Vérifier que l'image est **médicalement juste**. Pas de patient reconnaissable, pas de logo, pas de filigrane, pas de photo d'une personne connue.
- Une image par slide, bonne résolution, jamais déformée (proportions gardées), recadrée proprement.

### Chaque image est annotée en allemand et en latin (règle du 11.12.2026)
Toute image mise dans un Plakat, une présentation ou une explication porte **les noms de ce qu'elle montre, en allemand ET en latin** (ex. *Unterzungendrüse – Glandula sublingualis* ; allemand en gras, latin en gris italique ; règle du 11.12.2026). Abréviations latines seulement dans une clé trop courte (« Gl. »), le nom complet sur la grande image. Une image sans légende ne passe pas.
1. L'image a déjà des noms allemands (manuel du cours) : la garder telle quelle.
2. Sinon, **la regarder en grand**, repérer chaque structure, **vérifier les points** (les marquer sur une copie et la regarder) avant d'écrire les noms. Pas sûr d'une structure : ne pas la nommer.
3. **Grande image** (PowerPoint, page entière) : étiquettes allemandes dans les marges + traits fins jusqu'au point (script `scripts/annotate.py` : texte gras, terme latin en gris).
4. **Petite image** (Plakat A3, colonne de 9 cm) : **numéros** ① ② ③ sur l'image (`scripts/numbered.py`) + **clé allemand + latin** juste dessous (chaque numéro collé à son mot), et la même image **en grand avec étiquettes** sur une page à part (« Die Bilder · beschriftet »).
5. Les étiquettes ajoutées par nous sont une Ergänzung : le dire dans la légende (« Beschriftung: Ergänzung* »).

### Ce qui fait « fait par un humain »
- Le texte est celui d'un **Azubi qui présente** : des mots-clés sur la slide, les phrases complètes dans les notes de l'orateur.
- Mises en page standard d'Office (« Titel und Inhalt », « Bild mit Beschriftung », « Vergleich »), un thème sobre, des titres normaux (« Ursachen », « Pflegemaßnahmen »).
- Un **Fallbeispiel** tiré de la station, un tableau simple quand on compare, une slide « Quellen ».
- Rien de tout ça : dégradés, icônes partout, emojis, slogans, symétrie parfaite partout, images d'IA.

### Contrôle visuel obligatoire
Le kit rend déjà chaque slide en PNG (sinon LibreOffice → PDF → PNG). Regarde **chaque slide** : texte qui déborde, contraste, alignement, image floue. Corrige avant de livrer.

---

## 5e. Plakat : l'affiche où le prof t'explique (« placard »)

Une page **A3 portrait** (A4 si demandé), sur **un seul thème**. Ce n'est pas une affiche décorative : c'est **Frau Weber qui explique le cours sur une page**. Avec les images et ses explications, il comprend le thème. Ensuite, il s'entraîne sur la même page.

### Style : sketchnote (règle du 10.12.2026)
Comme ses exemples Instagram : titre gras en capitales, sections numérotées dans des pastilles de couleur, écriture manuscrite, surlignage, petits tableaux, encadrés « Merke » et « Tipp ». Référence : `ressources/plakat-stil.md`, `ressources/plakat-stil-beispiele/` et `ressources/plakat-stil-sketch.py` dans le dépôt (les lire et s'en servir s'il est accessible).

### Choisir le type
| Thème | Type de Plakat |
|---|---|
| organe, système | **anatomie légendée** : grande image, légendes numérotées, fonction de chaque partie |
| maladie | **Krankheitsbild** : Definition → Ursachen → Symptome → Diagnostik → Therapie → Pflege → Komplikationen, autour d'une image centrale |
| soin, technique | **Ablauf** : étapes numérotées, avec le *warum* de chaque étape |
| deux notions proches | **Vergleich** : deux colonnes, mêmes critères |
| urgence | **Notfall-Schema** : erkennen → handeln → melden |

### Ce que contient chaque Plakat
1. **Titre** très gros (le thème en allemand) et une phrase « Darum geht's ».
2. **Une vraie image** au centre (40–50 % de la page) : image du cours ou d'une banque d'images libre, comme en 5d. Jamais une image inventée.
3. **4 à 6 blocs numérotés** autour, reliés à l'image par des flèches ou des numéros. Chaque bloc contient :
   - les **faits du cours** (chiffres, critères), en 3–6 lignes courtes ;
   - une **bulle « Frau Weber erklärt: »** de 1 à 3 phrases simples en B1 qui disent le *warum*, avec des **mots de liaison** en couleur (*weil, deshalb, dadurch, wenn … dann, zuerst, danach, zum Schluss*) ;
   - les Fachbegriffe difficiles glosés en français, entre parenthèses et en petit.
4. Un fil qui relie les blocs : des **flèches avec un mot de liaison** dessus (« führt zu », « deshalb », « danach »), pour qu'il voie comment tout s'enchaîne.
5. Un encadré **« Merke »** (le point d'examen) et un encadré **« Achtung »** (le danger ou le piège).
6. Un encadré **« Jetzt du! »** avec 3 à 5 petits exercices sur l'affiche : un Lückentext avec les mots de liaison, une Zuordnung image ↔ mot, une question « Erklären Sie … » et une mini-situation avec un Pflegeproblem à écrire en PESR. **Les solutions** vont **à l'endroit** sur une **page 2** (le dos de l'affiche, même style) ; sur la page 1, un petit encadré « ✓ Lösungen → Seite 2 ». **Jamais de texte à l'envers** (demande de Williams du 11.12.2026).
7. Une petite **Vokabelliste** (5–8 mots : Deutsch avec article | Français).
8. En bas de page : sources, sources des images, nom et date.

### Design
- 2–3 couleurs, avec un code qui a du sens et qui est expliqué : rouge = danger ou complication, vert = Pflege, bleu = savoir.
- En A3 : titre ≥ 60 pt, titres de blocs ≥ 28 pt, texte ≥ 18 pt. Une police manuscrite lisible pour les titres et les bulles, une police simple pour les faits.
- Grille régulière, marges ≥ 15 mm, beaucoup de blanc. Rien ne touche le bord.
- Langue B1 partout. Pas de phrase de plus de 15 mots dans les bulles.
- S'il envoie des exemples de Plakat, reprendre leur **organisation**, pas leur dessin.

### Technique et livraison
Le kit est dans le skill ; ne pas repartir de zéro :
1. `python3 scripts/plakat.py neu <dossier>` copie `plakat.css`, les polices (Caveat, Anton) et `p1.html` (modèle avec tous les blocs : pastilles, bulle Frau Weber, Warum?, Merke, Achtung, Vokabeln, Jetzt du!).
2. **Une page = un fichier** `p1.html`, `p2.html`… Plusieurs cours : une page A3 par thème, jamais tout sur une seule, et les Lösungen sur la dernière page.
3. `python3 scripts/plakat.py <dossier> <Nom-du-PDF>` assemble un seul **PDF A3** léger (images réduites automatiquement) et un **PNG** par page. Il signale : page trop haute, texte qui sort, image absente ou sans noms allemand + latin, texte à l'envers, texte du modèle oublié. Corriger jusqu'à « OK » partout.

Le script ne voit pas tout, surtout pas les **grands trous vides** : une longue clé sous une image étroite vide les colonnes voisines. Donner alors deux colonnes à l'image (`class="bild span2"`) ou déplacer un bloc court. Contrôle visuel obligatoire : regarder le rendu en entier, puis zoomer sur chaque bloc (textes coupés, chevauchements, flèches qui traversent un texte, image floue). Ensuite, proposer de faire ensemble les exercices « Jetzt du! ».
