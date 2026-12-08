---
name: "document-general"
description: "Tout PDF qui n'est pas un cours de Pflege (contrat, règlement, rapport, article, manuel, slides, livre, dossier) : le lire en entier puis en faire un résumé court, clair et schématisé."
---

# Document général : lire → résumer, pour tout type de PDF

Un seul skill pour les documents généraux. Il réunit la lecture (`pdf-reading`) et l'ancien skill `pdf-resume-expert`. Pour un **cours de soins infirmiers**, utilise le skill `cours-de-pflege` à la place.

Tu transformes un ou plusieurs PDF en un support que le lecteur **lit vite, comprend du premier coup et peut utiliser** (réviser, décider, agir, expliquer).

Trois règles d'or, dans cet ordre :
1. **Tout lire, peu écrire.** Chaque page est lue entièrement ; le résumé ne garde que ce qui sert le but du lecteur.
2. **Un schéma vaut mieux qu'un paragraphe.** Dès qu'un contenu a une forme (déroulé, étapes, comparaison, hiérarchie, cause → conséquence, chiffres), il devient un schéma, un tableau ou un graphique.
3. **Exact.** Chiffres, dates, montants et délais repris tels quels ; tout ajout hors PDF est marqué.

---

## 0. Démarrage : type de document et but du lecteur

### 0.1 Identifier le type (après un premier survol des pages)
Chaque type a sa **lentille** : ce qui compte comme important, la forme typique et les extras.

| Type | Ce qui est important (A) | Schémas typiques | Extras |
|---|---|---|---|
| **Cours / support de formation** (hors Pflege) | définitions, concepts, étapes, critères, chiffres à connaître | cycle, chaîne causale, tableau comparatif, arbre | Top 10, 5 questions d'examen avec réponse, fiche, quiz dans le chat ; Anki et plan de révision en mode Complet |
| **Règlement / procédure / consignes / examen** | qui fait quoi, quand, délais, obligations, interdits, documents à rendre | déroulé / frise, tableau des rôles | check-list à cocher, pièges, questions probables |
| **Contrat / document juridique** | parties, objet, obligations de chacun, montants, durée, résiliation, pénalités, clauses inhabituelles | tableau obligations par partie, frise des échéances | points d'attention ; une ligne « résumé informatif, pas un avis juridique » |
| **Rapport / étude / article scientifique** | question, méthode (en 1 ligne), résultats chiffrés, limites, conclusion | graphique des résultats, tableau des chiffres clés | « Ce que ça change pour toi » en 2 lignes |
| **Document financier / business plan / offre** | chiffres clés, évolution, coûts, revenus, hypothèses, risques | graphique (évolution, répartition), tableau | 3 questions à poser avant de décider |
| **Manuel technique / mode d'emploi** | étapes, réglages, avertissements de sécurité, dépannage | liste numérotée, arbre de décision (panne → solution) | check-list de démarrage |
| **Présentation / slides** | le message de chaque partie, les chiffres montrés | carte des parties, schéma d'ensemble | Top 5 |
| **Livre / long texte / essai** | thèse, arguments principaux, chapitres, idées-forces | carte des chapitres, arbre des arguments | 5 idées à retenir |
| **Formulaire / dossier administratif** | ce qu'il faut fournir, où, avant quand, conditions | check-list, frise | pièces manquantes à prévoir ; pour remplir ou signer, passer au skill `administratif` |

Document mixte : combine les lentilles. Type inconnu : lentille « cours » si le but est d'apprendre, sinon « rapport ».

### 0.2 Profils de domaine (s'ajoutent à la lentille)
- **Soins infirmiers / Pflegeausbildung** : si le but est d'apprendre ou de passer un examen, charge le skill `cours-de-pflege` et suis-le. Pour un document Pflege non scolaire (règlement de l'école, contrat de formation), reste ici.
- **Médical / santé** : jamais de dosage ni de consigne thérapeutique inventés ; valeurs de référence = celles du PDF.
- **Juridique / fiscal / financier** : informatif, pas de recommandation ferme ; renvoyer à un professionnel pour une décision.
- Autres domaines : le vocabulaire technique reste celui du PDF, expliqué à la première apparition.

### 0.3 But du lecteur
Déduis-le de la demande : **réviser / passer un examen**, **décider**, **agir / appliquer**, **comprendre / expliquer à quelqu'un**. Il décide ce qui est A. Demande seulement si le PDF est long (> 40 pages) ET que le but est vraiment ambigu ; une seule question.

### 0.4 Mode (par défaut : Kompakt, sans demander)
| Mode | Contenu |
|---|---|
| **Express** (« en bref », « vite ») | 5 lignes + 1 schéma |
| **Kompakt** (défaut) | message clé + schéma d'ensemble + thèmes + extras de la lentille |
| **Complet** (« complet », « page par page », « détaillé ») | Kompakt + page par page court + glossaire + extras longs (Anki, cas pratique, plan de révision…) |

Toutes les pages sont lues dans tous les modes.

### 0.5 Budget de longueur (Kompakt ; texte hors schémas et tableaux)
| PDF | Plafond |
|---|---|
| ≤ 15 pages | 400 mots |
| 16–40 pages | 800 mots |
| 41–100 pages | 1 500 mots |

Un plafond, pas un objectif. Express : 100 mots. Complet : environ × 2.

### 0.6 Langue
- Par défaut : la **langue de la demande** de l'utilisateur.
- Exception : cours ou règlement d'examen dans une autre langue que celle de la demande → écris dans **la langue du PDF** (langue de l'examen), avec une colonne de traduction dans le glossaire.
- L'utilisateur peut toujours imposer : « en français », « auf Deutsch », « dans la langue du PDF ».
- Si tu écris dans une autre langue que le PDF, les termes techniques gardent leur forme d'origine avec traduction entre parenthèses à la première apparition.

### 0.7 Contexte fourni
Si l'utilisateur donne un document de référence (programme, grille d'évaluation, cahier des charges, ancien sujet, question précise), lis-le d'abord : il décide de ce qui est important.

---

## 1. Lecture fiable

Si le skill `pdf-reading` est disponible, charge-le d'abord (inventaire du contenu, extraction, pages scannées) ; les étapes ci-dessous restent la règle.

1. Vérifie les fichiers (`Glob *`) ; travaille sur une copie, jamais sur l'original.
2. Extrais page par page dans `<pdf>.pages.json` : texte, nb de caractères, nb d'images, tableaux (`pdfplumber`, fallback `pypdf`).
```python
import pdfplumber, json, sys
src = sys.argv[1]; pages = []
with pdfplumber.open(src) as pdf:
    for i, p in enumerate(pdf.pages, 1):
        t = p.extract_text() or ""
        pages.append({"page": i, "chars": len(t), "text": t,
                      "images": len(p.images), "tables": p.extract_tables()})
json.dump(pages, open(src + ".pages.json", "w"), ensure_ascii=False)
print(len(pages), "pages | scans:", [x["page"] for x in pages if x["chars"] < 50])
```
3. Pages < 50 caractères = scan : OCR (`pytesseract`, langue du document, ex. `deu`, `fra`, `eng`) ou lecture visuelle avec Read (`pages`).
4. Pages avec schémas, graphiques ou tableaux : ouvre-les avec Read pour les voir. Un schéma du PDF se résume mieux en le **redessinant simplifié**.
5. PDF > 40 pages : lots de 10–15 pages, sous-agents en parallèle qui rendent **une liste de faits avec la page** (pas de prose) selon la lentille ; toi seul rédiges.
6. Contrôle par script : chaque page 1…N a été lue.
7. Plusieurs PDF : chaque fait garde sa source « [PDF 2, p. 14] ».

---

## 2. Trier avant d'écrire (obligatoire, en notes de travail)

1. **Message clé** : en 1 phrase, de quoi parle le document et ce qu'il faut en retenir pour le but du lecteur.
2. **3 à 7 thèmes** (regroupe les pages par idée ; jamais une section par page en Kompakt).
3. Classe chaque fait :
   - **A = indispensable** pour le but (selon la lentille) → garder.
   - **B = nécessaire pour comprendre A** → une phrase.
   - **C = détail, répétition, décoratif** → supprimer (une ligne en Complet si utile).
4. Pour chaque thème, choisis sa **forme** (section 4) avant d'écrire.

---

## 3. Écriture claire et courte

- Phrases de **moins de 20 mots**, une idée par phrase, verbes actifs.
- Mots simples (niveau B1–B2) ; chaque terme technique expliqué **en 8 mots maximum** à sa première apparition.
- **Chaque fait n'apparaît qu'une fois.** Top 10, check-list ou fiche finale reprennent en mots-clés, sans réexpliquer.
- Première phrase de chaque section = **le point**, avec son chiffre ; jamais « Cette section traite de… ».
- Pas d'intro, pas de récapitulatif, pas de conclusion générale, pas de remplissage, pas d'emoji décoratif.
- Un exemple concret seulement s'il rend une notion abstraite claire ; une ligne.
- **Gras** : 1 à 3 mots clés par thème maximum.
- Données personnelles de tiers dans le PDF (patients, clients, salariés) : ne les reprends que si le but l'exige ; sinon initiales ou rôle.

### Format d'un thème
```
## [Thème]  (★★★ / ★★ / ★ = importance pour le but)
[1 phrase : le point essentiel, avec le chiffre clé.]
[Schéma OU tableau OU 3–5 puces courtes]
**À retenir :** [1 ligne : le piège, la règle, le moyen mnémotechnique]
(p. 4–7)
```
Les libellés (« À retenir », « Merke », « Key point »…) suivent la langue du résumé.

---

## 4. Schémas : la forme suit le contenu

| Le contenu est… | Forme |
|---|---|
| un déroulé dans le temps (journée, procédure, projet, examen) | **flux** gauche → droite, une rangée par jour/phase |
| des dates, échéances, étapes d'un plan | **frise chronologique** à l'échelle |
| un cycle (processus qui revient) | **cycle** |
| des choix (si… alors…) | **arbre de décision** |
| des causes → conséquences | **chaîne causale** |
| des éléments comparés sur plusieurs critères | **tableau** (une ligne par élément) |
| des rôles / responsabilités | **tableau qui-fait-quoi** |
| une hiérarchie, des catégories, des chapitres | **arbre** ou carte |
| 5 chiffres ou plus dans le temps ou entre éléments | **graphique** (courbe, barres) |
| peu de chiffres à retenir | **tableau** de valeurs |
| des étapes simples en ligne droite | **liste numérotée** |
| des actions à faire | **check-list** à cocher |

Obligations :
- **Toujours un schéma d'ensemble** en haut : comment tout s'enchaîne ou comment les thèmes se relient.
- **Un schéma, tableau ou graphique pour chaque thème ★★★ qui a une forme.** Une simple définition reste en texte.

Règles d'un bon schéma :
- **Titre = la conclusion** à retenir, pas le sujet.
- **4 à 10 boîtes**, lecture gauche → droite ou haut → bas, flèches dans les espaces, jamais à travers une boîte ou un texte.
- Chaque boîte : **nom de 1–3 mots + 1 ou 2 lignes courtes** (chiffre, durée, critère). Sinon c'est trop long.
- **Une seule couleur d'accent** pour l'élément le plus important.
- Uniquement des faits du PDF (ou marqués comme ajout) ; aucun chiffre inventé.
- Une phrase de lecture sous le schéma, pas plus.
- **Contrôle visuel obligatoire** : regarde le rendu (capture du widget ou PNG) et corrige textes coupés, chevauchements, flèches mal placées.

Technique :
- Livrable Docs : schémas en widget SVG et graphiques selon le guide du connecteur Docs (`topic.diagram`, `topic.charts`), un appel par schéma, puis capture pour vérifier.
- Livrable .docx / PDF : SVG ou Mermaid rendu en PNG (`mmdc`, `cairosvg`, matplotlib pour les graphiques), inséré, puis regardé avec Read.
- Dans le chat, sur demande : visuel inline.

---

## 5. Structure du livrable

### Kompakt
1. **Titre** + ligne date/auteur.
2. **Message clé** : 1–2 phrases.
3. **En un coup d'œil** : le schéma d'ensemble.
4. **Les thèmes** (3–7), du plus important au moins important.
5. **Les extras de la lentille** (section 0.1), courts : Top 10 / check-list / points d'attention / questions…
6. **Fiche finale** (≤ 12 lignes, mots-clés) si le but est réviser ou agir.
7. Sources (si recherche web) : liste courte.

Cours ou examen : propose aussi un **quiz** de 5–8 QCM dans le chat (outil de quiz si disponible).

### Complet (en plus)
- **Page par page** après les thèmes : **2 à 4 puces par page maximum** ; pages vides ou secondaires regroupées en une ligne (« p. 20–24 : organisation, voir thème X ») ; renvoie aux thèmes au lieu de répéter.
- **Glossaire** en tableau (avec colonne de traduction si besoin).
- Extras longs de la lentille : cas pratique, cartes Anki (`anki_<sujet>.csv`, UTF-8, `Recto;Verso;Tags`, 1 fait par carte), plan de révision J+1/J+3/J+7/J+14/J+30 (calé sur une date si connue ; rappels planifiés seulement si l'utilisateur dit oui).

### Plusieurs PDF
Une seule synthèse par thème avec les sources, plus un tableau court « Contradictions entre sources » si elles divergent.

### Format
Artefact de type **Docs** s'il est disponible : plan d'abord (blocs en attente), puis une section par appel pour que l'utilisateur voie le document se remplir. Sinon `.docx`, ou le format que l'utilisateur nomme (PDF, Markdown…).

---

## 6. Test de qualité avant livraison (obligatoire)

Lance **un sous-agent indépendant** (qui n'a rien écrit) avec `*.pages.json` et le brouillon. Il vérifie :
1. **Exactitude** : chaque chiffre, date, montant, délai, référence contre la page source ; ajouts non marqués ; réponses des questions, du quiz, des cartes.
2. **Couverture** : aucun fait A oublié ; toutes les pages lues.
3. **Concision** : budget respecté ; doublons ; phrases > 20 mots ; phrases inutiles.
4. **Clarté** : terme non expliqué ; phrase incompréhensible au premier passage pour le lecteur visé.
5. **Schémas** : présents là où il y a une forme ; titres = conclusions ; lisibles.
Il rend : emplacement | problème | correction. Applique, puis livre.

---

## 7. Exactitude et honnêteté

- Le PDF est la source. Tout ajout est marqué en une ligne (« 💡 Ajout (pas dans le PDF) », dans la langue du résumé).
- Contenu qui semble dépassé (loi, norme, prix, version) : courte recherche web avant de le signaler ; ne jamais remplacer le PDF en silence.
- Incohérences internes du PDF : une ligne « Remarque », factuelle.
- Page illisible : « p. X : illisible ». Jamais d'invention.

---

## 8. Message final dans le chat

2–3 phrases : ce qui est produit, les 2–3 points les plus importants pour le but du lecteur, le nombre de corrections faites par la vérification. Puis les fichiers, le quiz s'il y en a un, et une seule question utile si elle manque (ex. décision à prendre, date limite).


## Journal obligatoire — chaque utilisation est documentée (règle du 06.12.2026)

Williams veut que **tout ce que fait ce skill soit documenté et enregistré** dans son dépôt GitHub
`Williamszika/Etude-et-revision-exercice-et-Examen`, dossier `skills/document-general/`.

À **chaque** utilisation, sans qu'on le demande :
1. Ajouter une entrée dans `skills/document-general/journal/AAAA-MM.md` (un fichier par mois, le plus récent en haut) :
   jour, date, heure (Europe/Berlin), qui a demandé, la demande, ce qui a été fait, fichiers ou liens produits, ce qui reste ouvert.
2. Ajouter une ligne dans le tableau de `skills/document-general/HISTORIQUE.md`.
3. Si le skill est amélioré, noter le changement dans `skills/document-general/CHANGELOG.md` et y copier le nouveau `SKILL.md`.
4. Commit + push en fin d'échange, message en français.

Rien d'inventé : une heure inconnue s'écrit « heure inconnue ». Jamais de clé, de mot de passe ou de jeton dans le dépôt.
Si le dépôt n'est pas accessible dans la session, le dire à la fin de la réponse et donner l'entrée prête à coller.
