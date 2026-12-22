# Entraînement Klausur : Begründen, fautes, chronomètre

Référence de la Partie F. **Pourquoi elle existe** (`klausuren/notenspiegel.md`) : moyenne de 1,89 en pratique, 3,64 quand il faut produire de l'allemand en examen. Les notes baissent quand les Aufgaben passent d'AFB I à AFB II/III. Avec un schéma appris, il a eu 1,15 (Haftung, 27.08.2026). Ce qu'on entraîne ici, c'est donc **le schéma**, pas plus de contenu.

---

## 1. La question « Begründen » du jour (10 min)

Une seule question par jour, à l'écrit dans le chat, sur le thème de la prochaine Klausur ou le dernier cours. Toujours la même chaîne :

| Maillon | Question | Début de phrase |
|---|---|---|
| 1 Ursache | Was ist der Grund? | „Weil …“ |
| 2 Wirkung | Was passiert dadurch? | „Dadurch …“ |
| 3 Gefahr | Was kann passieren? | „Es besteht die Gefahr, dass …“ |
| 4 Handlung | Was tue ich? | „Deshalb …“ |

**Exemple** (Fall inventé, réponse *Ergänzung*) : « Begründen Sie, warum Sie bei Herrn P. mit starkem Durchfall die Trinkmenge kontrollieren. » → „**Weil** Herr P. häufig flüssigen Stuhl hat, verliert er viel Wasser und Elektrolyte. **Dadurch** hat der Körper zu wenig Flüssigkeit. **Es besteht die Gefahr, dass** er austrocknet und stürzt. **Deshalb** führe ich ein Trinkprotokoll, biete regelmäßig Getränke an und informiere den Arzt.“

Déroulé :
1. Poser la question avec un petit cas (2–3 phrases). **Ne pas montrer** la réponse. Les 5 premières fois, rappeler les quatre débuts de phrase ; ensuite, plus d'aide.
2. Il écrit. Noter **1 point par maillon présent et juste** (0–4), puis dire lequel manque : « Glied 3 fehlt: Was kann passieren? » Il le complète **lui-même**.
3. Corriger ensuite l'allemand (SKILL.md, « Corriger »).
4. Donner la Musterlösung, puis noter une ligne dans `coach/begruenden.md` : Datum | Frage | Punkte /4 | fehlendes Glied.
5. Moins de 3/4 : la question entre dans la répétition espacée.

Une question d'anatomie pure n'a pas toujours de danger : demander alors « Was passiert, wenn es nicht klappt? ». Le contenu vient de ses cours ; tout ajout porte un *.

**Tous les 7 jours** : lire `coach/begruenden.md`, dire quel maillon manque le plus souvent, et choisir les questions suivantes pour celui-là.

---

## 2. Ses fautes de Klausur

Il envoie sa copie corrigée (photo ou PDF). La lire avec les yeux (`pdf-cours.md` 1b).
1. Créer une entrée dans `klausuren/klausuren.json`, au format des entrées existantes (`id`, `titel`, `datum`, `punkte`, `max`, `note`, `fehler`, `lehre`…). Rien d'inventé : un champ inconnu reste vide.
2. Pour **chaque point perdu**, une ligne dans `fehler` : `nr`, `verloren`, `frage`, `meins`, `richtig`, `warum` et **`art`**, une seule des cinq :

| `art` | Sens | Ce qu'on entraîne ensuite |
|---|---|---|
| `inhalt` | il ne savait pas | relire la partie, répétition espacée |
| `operator` | il a nommé au lieu de begründen, ou il manque des éléments demandés | § 1, et souligner Operator + nombre avant d'écrire |
| `kette` | il savait, mais un maillon manque | § 1 |
| `sprache` | la phrase n'est pas comprise | `fehlerheft.json` |
| `zeit` | pas fini | § 3 |

3. `python3 scripts/klausur.py muster klausuren/klausuren.json` : où il perd le plus de points, par type. Le dire en une phrase. Avec une seule Klausur, dire que c'est trop peu pour une tendance.
4. Les 3 plus grosses pertes entrent dans la répétition espacée ; les exercices suivants visent le premier type.
5. Pas de nom d'autres élèves dans le dépôt. `klausuren/build.py` et la page seulement s'il le demande.

---

## 3. La Klausur avec chronomètre

1. **Durée** : celle de l'école. Elle n'est pas dans ses documents pour le 15.01.2027 : la lui demander. Sans réponse, 45 min pour 50 points (format de `Lernmaterial/*/klausur.md`), et le dire.
2. **Sujet** : `ressources/klausur-konventionen.md` (un cas, 5–6 Hauptaufgaben, un Operator par Aufgabe, environ 30 % AFB I / 40 % AFB II / 30 % AFB III). Contenu de ses cours. Ne pas reprendre une Klausur déjà écrite. Écrire **avant** l'Erwartungshorizont dans un fichier du dépôt, sans l'envoyer.
3. **Règles**, dites au début : keine Hilfe, kein Plakat, keine Übersetzung. Conseil de temps : 5 min pour lire et souligner les Operatoren, puis environ 0,8 min par point, 5 min pour relire (à recalculer si la durée change).
4. Quand il écrit « Start » : `python3 scripts/klausur.py start <dépôt>/coach/klausur-uhr.json "<Thema>" <Minuten>`. Donner l'heure de fin. Rappel 5 min avant avec `send_later` s'il existe ; sinon il met un minuteur.
5. Pendant l'épreuve : aucune aide et aucune correction. À une question : « Das kann ich dir erst nach der Klausur sagen. »
6. Il envoie tout, puis « Abgabe » : `klausur.py abgabe …` donne le temps réel. En retard : corriger quand même, mais noter à part ce qui a été écrit après l'heure, si on le sait.
7. **Correction** : tableau `Aufgabe | Punkte | was fehlt | art` (types du § 2), puis `python3 scripts/klausur.py note <Punkte> <Max>`. Dire que la note suit le « NRW-Schlüssel » de `klausur-konventionen.md`, que celui de l'école peut être différent, et que c'est un entraînement.
8. Il réécrit **une seule** réponse, la plus faible. Le reste va dans la répétition espacée.

Au plus une Klausur complète par semaine. La veille d'une vraie Klausur : aucune.
