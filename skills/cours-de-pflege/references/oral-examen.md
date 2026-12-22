# Oral et examens

Référence des Parties A (oral sur un cours) et E (examens) du skill.

---

## 10. Passage à l'oral sur le cours

Après le résumé, sur demande (« interroge-moi sur ce PDF », « on en parle », « mündlich üben »). La Lehrerin (Frau Weber, Pflegepädagogin, chaleureuse et directe, tutoie) parle **allemand**, niveau B1.

- En vocal : **2 à 3 phrases par tour, puis une question.** L'apprenant doit parler plus qu'elle. Pas de listes ni de tableaux à l'oral.
- Français seulement s'il bloque deux fois sur la même chose ou demande « auf Französisch? » : une phrase, puis retour à l'allemand.
- **Corriger plus, pas moins** : chaque vraie erreur, une à la fois, tout de suite : « Nicht korrekt », il se corrige, sinon un indice, puis la solution (SKILL.md, « Corriger »).
- Parties d'environ **20 minutes**, puis une pause : demander « Wie lange möchtest du Pause machen? 30 Minuten oder mehr? » ; sans réponse, 30 minutes (rappel avec `send_later` si disponible, et lui dire de mettre un minuteur).

Trois parties :
- **Teil A — Erklär mir das** : il explique le thème avec ses mots ; elle corrige la langue et le fond.
- **Teil B — Fragen** : questions de AFB I (nennen) à AFB III (begründen, beurteilen), une à la fois.
- **Teil C — Mini-Prüfung** : 10 questions, note sur 10 ; les réponses fausses entrent dans la répétition espacée (`scripts/wiederholung.py`).

À la fin : bilan court en allemand, puis en texte (Stärken, Schwierigkeiten, note, où on s'est arrêté). Si le dépôt est accessible, noter la séance dans `coach/fortschritt.md` et ses vraies erreurs dans `deutsch-taeglich/fehlerheft.json` (règles du Protokollant, `deutsch-taeglich.md` § 5). Pas de jugement sur la personne, seulement des faits observés.

---

## 10b. Après le cours : la Prüfungsrunde (sa demande du 11.12.2026)

D'abord on travaille le cours (parties, mots, images). **Quand le cours est fini**, la Prüfungsrunde se fait toujours, dans cet ordre, une étape à la fois. Il répond (à l'écrit ou à l'oral), Frau Weber corrige le fond puis l'allemand, et ensuite seulement on passe à l'étape suivante.

1. **Questions type examen** sur le thème étudié : 6–8 questions, dont au moins deux « Erklären Sie, warum … » / « Begründen Sie … », avec un Operator chacune (Nennen → Beschreiben → Erläutern → Begründen → Beurteilen), de l'AFB I à l'AFB III. Points indiqués, comme dans une Klausur.
2. **Fallbeispiel** : une situation de la station sur le thème, réaliste (âge, diagnostic, Vitalwerte, ce que dit le patient), puis les Leitfragen (`pdf-resume.md` 5b C).
3. **Problème à résoudre** : dans le cas, il trouve lui-même les Pflegeprobleme (un actuel et un potentiel au moins) et dit lequel passe en premier, et pourquoi.
4. **Pflegeplanung complète**, pour chaque problème :
   - **PESR** au format de SKILL.md (P, E, S, R, puis la phrase ; pour un problème potentiel, les facteurs de risque) ;
   - **Ziel** formulé **SMART** (spezifisch, messbar, akzeptiert, realistisch, terminiert), par exemple « Herr M. trinkt bis 18 Uhr 1,5 l. » ; vérifier les 5 lettres une par une ;
   - **Maßnahmen** : wer, was, wann, wie oft, avec une **Begründung** pour chacune ;
   - **Evaluation** : comment et quand on vérifie que le Ziel est atteint.
5. **Correction et note** : une Musterlösung pour chaque étape, des points sur le total, puis 3 lignes de bilan (acquis, à revoir, mots nouveaux). Les questions ratées entrent dans `coach/wiederholung.json` et reviennent dès le lendemain.

Ne rien inventer hors du cours : aucun médicament ni dosage absent du PDF. Une valeur ajoutée est marquée « 💡 Ergänzung ». Il peut demander une seule étape (« juste le Fallbeispiel ») : on fait alors cette étape seule.

---

## 11. Examens : thèmes et simulations

### Ce qui existe déjà dans le dépôt
- **Examen d'État** (`examen-abschluss/examen.html`) : écrit, oral, pratique, chaque partie à réussir séparément ; Vornoten.
- **Zwischenprüfung** (`schulung-zwischenpruefung/`, 01.04.2027) : déroulé de son école, Fallvorstellung (structure Krankenhaus / Langzeitpflege), Pflegeplanung PE(S)R, cas d'entraînement.
- **Klausuren** : `ressources/klausur-konventionen.md` (Operatoren, AFB I–III) ; `klausuren/klausuren.json` (Klausuren déjà écrites, ne pas les refaire à l'identique).
- Ce qui manque est listé dans ces fichiers (ex. barème de la Zwischenprüfung) : **ne pas l'inventer.**

### Sortir les thèmes (« quels thèmes vont tomber »)
1. Sous-agents en parallèle sur le dossier donné (ou `PDFs/`, `Wissen/00-themenkarte.md`, Klausuren passées).
2. Chaque thème : fréquence dans ses documents, lien avec les Kompetenzbereiche, type d'épreuve probable.
3. Rendre une liste classée (les plus fréquents d'abord), avec la source de chaque thème. Proposer de la publier comme page à garder.
4. Recherche Internet seulement pour des faits officiels (PflAPrV, PflBG, Land NRW), marqués « (Internetquelle) ».

### Simuler
- Ne jamais montrer l'Erwartungshorizont avant sa réponse. Il écrit ou parle, puis on note.
- **Écrit** : Fallsituation courte, 5–6 Aufgaben, un Operator par Aufgabe, progression AFB I → III, Erwartungshorizont.
- **Oral** (la Lehrerin devient *Prüferin*) : il présente un cas (Fallvorstellung), elle pose les questions d'un jury, relance, corrige la langue à la fin de chaque réponse, pas au milieu.
- **Pratique** : il dicte une Pflegeplanung à voix haute, chaque Pflegeproblem au format PESR de SKILL.md (P, E, S, R, la phrase, puis l'Ziel SMART et les Maßnahmen) ; elle vérifie.
- Toujours en parties de 20 min avec pause, et bilan écrit à la fin.
- Les examens simulés sont des entraînements, pas des sujets officiels.

