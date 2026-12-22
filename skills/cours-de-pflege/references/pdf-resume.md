# Résumer et s'entraîner : sections 2 à 5c

Suite de `pdf-cours.md` (mêmes numéros de section). La lecture avec les yeux (1b) et le test de qualité (6) y sont décrits et restent obligatoires.

---

## 2. Trier avant d'écrire (étape obligatoire)

Avant de rédiger, fais en notes de travail (pas dans le livrable) :
1. **La Kernbotschaft** : en 1 phrase, de quoi parle ce PDF et ce qu'il faut en retenir.
2. **Les 3 à 7 thèmes** du PDF (regroupe les pages par idée, jamais une section par page en Kompakt).
3. Pour chaque fait, classe-le :
   - **A = examen** : définitions, chiffres, étapes, critères, ce qui est explicitement exigé → garder.
   - **B = compréhension** : ce sans quoi A ne se comprend pas → garder en une phrase.
   - **C = détail / organisation secondaire / répétition** → supprimer (ou une ligne en Komplett).
4. Pour chaque thème, choisis sa **forme** (section 4) avant d'écrire un mot.

---

## 3. Écriture claire et courte

- Phrases de **moins de 20 mots**, une idée par phrase, verbes actifs.
- Niveau de langue **B1–B2** : mots simples, pas de jargon non expliqué.
- Chaque Fachbegriff est expliqué **en 8 mots maximum** à sa première apparition (puis au glossaire en Komplett).
- **Chaque fait n'apparaît qu'une fois** dans tout le document. Le Top 10 et le Spickzettel reprennent les mêmes faits, mais en mots-clés.
- La première phrase de chaque section dit **le point** (avec son chiffre), jamais « Dieser Abschnitt behandelt… ».
- Pas d'intro, pas de récapitulatif, pas de « Fazit », pas de remplissage, pas d'emoji décoratif (⭐ seulement pour l'importance).
- Un **exemple concret** (Station, ambulante Pflege) seulement s'il rend une notion abstraite claire ; une ligne.
- Mise en avant : **gras** pour 1 à 3 mots clés par thème maximum.

### Format d'un thème (Kompakt)
```
## [Thème] ⭐⭐⭐
[1 phrase : le point essentiel, avec le chiffre clé.]
[Schéma OU tableau OU 3–5 puces courtes — selon la forme choisie]
**Merke:** [1 ligne : Merksatz / Eselsbrücke, ou le piège typique]
(Seiten 4–7)
```
Étoiles : ⭐⭐⭐ tombe souvent à l'examen · ⭐⭐ utile pour argumenter · ⭐ contexte (souvent supprimé en Kompakt).

---

## 4. Schémas : la forme suit le contenu

| Le contenu est… | Forme |
|---|---|
| un déroulé dans le temps (journée, examen, soin, Pflegeprozess) | **schéma de flux** gauche → droite, une rangée par jour/phase |
| un cycle (Pflegeprozess, PDCA) | **cycle** en boucle |
| des choix / une décision (si… alors…) | **arbre de décision** |
| des causes → conséquences (physiopathologie) | **chaîne causale** |
| des éléments comparés sur plusieurs critères | **tableau** (une ligne par élément) |
| une hiérarchie / des catégories (stades, types) | **arbre** ou tableau de stades |
| des valeurs / chiffres à retenir | **tableau** de valeurs |
| une liste d'étapes simple | **liste numérotée** |

Obligations :
- **Toujours un schéma d'ensemble** en haut du document : « comment tout s'enchaîne » (déroulé ou carte des thèmes reliés).
- **Au moins un schéma par thème ⭐⭐⭐ qui a une forme.** Un thème sans forme (une définition) reste en texte.

Règles d'un bon schéma :
- **Titre = la conclusion** à retenir (« Alles hängt an der Pflegeplanung »), pas le sujet (« Ablauf »).
- **4 à 10 boîtes**, lecture gauche → droite ou haut → bas, flèches dans les espaces, jamais à travers une boîte.
- Chaque boîte : **un nom (1–3 mots) + 1 ou 2 lignes courtes** (chiffre, durée, critère). Si ça ne tient pas, c'est trop long.
- **Une seule couleur d'accent** pour l'étape la plus importante ; le reste neutre.
- Uniquement des faits du PDF (ou marqués Ergänzung) ; jamais de chiffre inventé.
- Une phrase de lecture sous le schéma, pas plus.
- **Contrôle visuel obligatoire** : regarde le rendu (capture d'écran du widget, ou PNG rendu) et corrige textes coupés, chevauchements, flèches mal placées avant de livrer.

Technique :
- Livrable Docs (artefact de type Docs) : schémas en **widget SVG** selon le guide du connecteur (`topic.diagram`), un appel par schéma ; puis capture d'écran pour vérifier.
- Livrable .docx / PDF : dessine en SVG ou Mermaid, rends en PNG (ex. `mmdc` ou `cairosvg`), insère l'image, regarde-la avec Read.
- Dans le chat, sur demande : visuel inline.

---

## 5. Structure du livrable

### Kompakt
1. **Titre** + ligne date/auteur.
2. **Kernbotschaft** : 1–2 phrases.
3. **Lernziele** : « Nach dieser Lektion kann ich … », 2 à 4 capacités **concrètes et vérifiables** (« Ich kann die vier Schockarten unterscheiden »), jamais vagues (« Ich verstehe Schock »). Chaque Lernziel est couvert par au moins une des 5 Prüfungsfragen.
4. **Auf einen Blick** : le schéma d'ensemble.
5. **Les thèmes** (3–7, format section 3), du plus important au moins important.
6. **Prüfungsrelevanz** : 3 à 6 puces sur ce qui sera probablement demandé et où l'on se trompe : pièges classiques, paires faciles à confondre (*kardiogen* vs *hypovolämisch*), chiffres à retenir, Pflegemaßnahmen typiques. Ne pas répéter le Top 10 : ici, ce sont les **pièges**, pas la liste des faits.
7. **Top 10 fürs Examen** : 10 lignes, mots-clés + chiffres.
8. **5 Prüfungsfragen** avec réponse modèle courte (Operatoren, nombre de points attendus).
9. **Spickzettel** : ≤ 12 lignes.
10. **Vokabelliste** (apprenant francophone).
11. Sources (si recherche web) : liste courte.

Puis, dans le chat : **quiz interactif** de 5–8 QCM (outil de quiz si disponible), et une ligne : « Als Nächstes: MC-Fragen, schriftliche Übungen, ein Fallbeispiel oder mündlich üben? »

### Komplett (en plus)
- **Seite für Seite** après les thèmes : par page **2 à 4 puces maximum**, sans champs fixes ; pages sans contenu ou purement organisationnelles regroupées en une ligne (« Seiten 20–24: Organisation, siehe Thema X »). Pas de répétition de ce qui est déjà dans les thèmes : renvoie au thème.
- **Mini-Fallbearbeitung** (cas fictif court, Pflegeproblem au format PESR de SKILL.md, ou Pflegeprozess).
- **Glossar** en tableau.
- **Wiederholungsplan** J+1, J+3, J+7, J+14, J+30 en tableau (calé sur la date d'examen si connue ; proposer des rappels planifiés seulement si l'utilisateur dit oui).
- **Cartes Anki** : `anki_[thema].csv`, UTF-8, `Vorderseite;Rückseite;Tags`, 1 fait par carte, envoyé avec SendUserFile.

### Plusieurs PDF
Une seule synthèse par thème avec références « [PDF 2, S. 14] », plus un tableau court « Widersprüche » si deux sources divergent.

### Format
Artefact de type **Docs** s'il est disponible : plan d'abord (blocs en attente), puis une section par appel pour que l'utilisateur voie le document se remplir. Sinon `.docx` (skill docx), ou PDF si demandé.

---

## 5b. Lernpaket : Übungen, MC-Fragen, Fallbeispiele

Tout doit pouvoir se résoudre **à partir du PDF** et a toujours une solution. Les règles de langue B1 (section 0) s'appliquent à chaque consigne.

### A) MC-Fragen / QCM
- **8 à 12 questions** pour un document normal (plus si le PDF est long), 4 options A–D, **une seule bonne réponse** (sinon marquer « Mehrfachauswahl » et dire combien sont justes).
- Distracteurs **plausibles** : faux pour une vraie raison (notions souvent confondues), jamais absurdes.
- Environ moitié rappel (« Was ist … ? »), moitié application (« Ein Patient zeigt …, was tun Sie zuerst? »).
- Varier la lettre correcte ; indiquer la difficulté (leicht / mittel / schwer) si utile.
- **Lösungen à la fin** : pourquoi la bonne réponse est juste **et** pourquoi chaque autre est fausse. Jamais une lettre seule.

Format écrit :
```markdown
**Frage 1.** [Klarer Fragesatz?]
- A) …  - B) …  - C) …  - D) …
---
## Lösungen
**1. → C.** [Warum C richtig ist.] (A falsch, weil …; B falsch, weil …; D falsch, weil …)
```

Versions interactives :
- **Dans le chat** (défaut, surtout sur mobile) : outil de quiz s'il est disponible ; sinon une question à la fois, attendre la réponse, puis donner la bonne option avec une courte Begründung. Ne jamais montrer les réponses à l'avance.
- **Fichier `[Thema]_Quiz.html`** si l'utilisateur veut un quiz à garder : partir de `assets/quiz-template.html` ; une page autonome qui marche hors ligne, avec un tableau JS `QUIZ` d'objets `{ q, options[], correct (index à partir de 0), explain }`, clic sur une réponse → retour immédiat avec l'explication, score final. Titre du thème dans le `<h1>`.
- **Mixed-Quiz** : si plusieurs PDF ont été traités, proposer un quiz qui mélange les thèmes, comme à l'examen.

### B) Schriftliche Übungen (mélanger au moins deux types)
- **Offene Fragen** : « Erklären Sie in 2–3 Sätzen, warum … » + *Musterlösung* de la longueur attendue d'un élève (pas une dissertation). Utiliser les Operatoren (R3).
- **Lückentext** : enlever les mots-clés, pas des mots au hasard ; banque de mots pour les textes difficiles ; *Lösung* numérotée.
- **Zuordnung** : associer 1–2–3 à a–b–c ; *Lösung* « 1–b, 2–a, 3–c ».
- **Definitionen** : l'élève définit un Fachbegriff avec ses mots ; définition modèle.
- Tester le contenu important (faits A de la section 2), pas les détails. Consignes en allemand simple, mot difficile glosé dans la consigne.

### C) Fallbeispiele (le plus important pour l'examen)
L'examen teste le raisonnement clinique le long du Pflegeprozess, pas seulement les faits.

```markdown
## Fallbeispiel: [kurzer Titel]
### Situation
[4–8 Sätze, réaliste : Alter, Geschlecht, Diagnose/Anlass, Symptome, Vitalwerte (RR, Puls, Temp, SpO₂), Verhalten/Aussagen des Patienten.]
### Leitfragen (3–5, vom Beobachten zum Handeln)
1. Welche Beobachtungen sind auffällig? Warum?
2. Welches Problem / welche Diagnose vermuten Sie? Begründen Sie.
3. Welche Pflegemaßnahmen leiten Sie ein — in welcher Reihenfolge?
4. Worauf achten Sie besonders / was dokumentieren Sie?
### Musterlösung
**Zu 1 (Beobachtung):** … **Zu 2 (Einschätzung/Begründung):** … **Zu 3 (Maßnahmen, Reihenfolge mit Begründung):** … **Zu 4 (Achten/Dokumentieren):** …
```

Règles :
- **Réaliste et précis** : les Vitalwerte et symptômes correspondent au problème supposé, pour que l'élève raisonne à partir des données. Cas fictif, jamais de vraies données de patients.
- Chaîne de raisonnement : beobachten → einschätzen/begründen → handeln → überwachen/dokumentieren.
- **Maßnahmen dans l'ordre, avec la raison** : la priorisation est souvent le cœur de la question.
- La Musterlösung montre **le raisonnement**, pas seulement la réponse.
- Rester dans le niveau et le périmètre du cours : aucune intervention ni médicament que le PDF ne traite pas, aucun dosage inventé.
- Plusieurs cas sur un thème : 1) cas standard, signes clairs ; 2) variation, signes atypiques ou précoces ; 3) complication, le patient se dégrade et il faut re-prioriser (niveau examen).
- Une ligne de renvoi après la solution : « → Siehe Zusammenfassung: [Thema] ».

### Format du Lernpaket
Même document que le résumé (nouvelles sections après le Spickzettel) ; solutions regroupées à la fin. Le quiz HTML est toujours un fichier séparé. Un PDF à imprimer seulement si l'utilisateur le demande.

---

## 5c. Résumé fidèle : « comme si on avait lu le cours »

But : après avoir lu le résumé, l'apprenant connaît tout le cours. Le résumé est plus court, pas plus pauvre.

### Méthode
1. Pars de l'Abschrift (1b) et avance **page par page, paragraphe par paragraphe**. Pour chaque paragraphe, note en travail : l'idée, le pourquoi ou le comment, les chiffres, la page.
2. Garde **l'ordre et les titres du cours** (pas de regroupement par thème comme en Kompakt) : l'apprenant doit retrouver son cours.
3. Ne supprime que : répétitions, anecdotes, phrases d'organisation, exemples en double. **Restent toujours** : chaque définition, chiffre, étape, classification, cause, symptôme, mesure de soin, complication, base légale.
4. Longueur : **25 à 35 % du texte du PDF**. Un chapitre dense peut prendre plus ; un chapitre d'organisation prend une ligne.

### Format d'une section
```
## [Titre du cours, tel quel] (Seiten 4–7)
[L'essentiel en phrases complètes et courtes, dans l'ordre du cours.]
**Erklärung:** [les 10 questions « Warum ? » de SKILL.md pour chaque notion importante : définition, mot, lieu, mécanisme pas à pas, pourquoi, déclencheur, mouvement, fin, panne, Pflege.]
[Schéma, tableau ou image du cours si le contenu a une forme]
**Beispiel:** [1 ligne de pratique, seulement si la notion est abstraite]
**Merke:** [1 ligne]
```
- Les **images importantes du PDF** (déjà capturées dans `bilder/`) sont reprises avec une légende qui dit ce qu'il faut y voir ; « Quelle: Kursunterlagen, S. X ».
- Langue : règles B1 de la section 0, Vokabelliste à la fin.
- Fin du document : Top 10 fürs Examen, puis proposition du Lernpaket.

### Contrôle propre à ce mode : le test « sans le cours »
Un sous-agent tire **10 questions du PDF** (réparties sur toutes les pages). Un second sous-agent, qui n'a **que le résumé**, y répond. Moins de 9/10 : ajoute ce qui manque et recommence une fois.
