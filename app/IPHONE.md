# Deutsch täglich sur iPhone — avec un Mac et un compte Apple gratuit

Ce document explique **un seul chemin** : installer l'app sur ton iPhone depuis un Mac,
avec ton identifiant Apple normal, **sans payer les 99 €/an**.

Écrit le 19.09.2026, après que tu m'as dit avoir un iPhone.

---

## ✅ C'est fait — le 19.09.2026, à 09h30

L'app tourne sur ton iPhone en version **release**. Tes réglages, pour ne plus avoir à les
rechercher :

| | |
|---|---|
| Dossier du projet | `~/Etude-et-revision-exercice-et-Examen` |
| Ton iPhone | `00008130-000C45D91E09001C` — iOS 26.6.2 |
| Équipe Xcode | **Bi Abraham Zika (Personal Team)** |
| Certificat | Apple Development : zikabiabraham@protonmail.com (4B94TWVD4P) |
| Bundle Identifier | **`de.zika.deutschTaeglich`** — inchangé, il est passé tel quel |

### La commande des 7 jours — la seule à retenir

Quand l'app refuse de s'ouvrir (environ une fois par semaine), branche l'iPhone, déverrouille-le,
et colle ça :

```bash
cd ~/Etude-et-revision-exercice-et-Examen/app && git pull && flutter run --release -d 00008130-000C45D91E09001C
```

Environ 30 secondes. Quand l'app s'ouvre, appuie sur **`q`**. Le `git pull` récupère au passage
les corrections faites entre-temps.

**Tes réponses et tes coches de vocabulaire sont conservées** — elles sont sur le téléphone,
pas dans l'app.

### 15.10.2026 — mise à jour pour le nouveau rythme

L'app connaît maintenant le nouveau plan : une leçon du lundi au samedi, le dimanche repos (☾),
le programme B1 deux fois, 186 leçons jusqu'au 20.05.2027. Pour l'avoir sur l'iPhone, c'est
**la même commande que ci-dessus** (elle fait le `git pull` puis réinstalle).

### Deux messages qui ne sont pas des erreurs

- *« The following plugins do not support Swift Package Manager: flutter_tts »* — un
  avertissement pour l'avenir. La voix allemande fonctionne.
- *« Application finished. »* après avoir tapé `q` — ça ferme l'app sur le téléphone, ça ne la
  désinstalle pas.

**Ne fais pas `flutter upgrade`** quand il te le propose. Si un jour c'est nécessaire, on le fera
ensemble — une mise à jour de Flutter peut casser la compilation iOS.

---

## 11.12.2026 — tu paies les 99 €/an (Apple Developer Program)

Tu as dit : *« je suis prêt à payer les 99 euros pour Apple Store Developer. »*
Ce que ça change, et **seulement ça** : la signature passe de **7 jours à 1 an**, et la limite
de 3 apps disparaît. **Il faut toujours le Mac** pour installer, et il faudra relancer
`flutter run` **une fois par an** + renouveler les 99 €. Ce n'est pas « à vie ».
Tu n'as **rien à réinstaller** (Xcode, Flutter, l'app sont déjà là) — juste changer d'équipe.

### Partie A — S'inscrire (sur l'iPhone, le plus simple)

1. App Store → installe l'app **« Apple Developer »** (gratuite).
2. Ouvre-la → onglet **Account** → connecte-toi avec **le même identifiant Apple que le Mac**
   (`zikabiabraham@protonmail.com`). ⚠️ Le même, sinon la signature ne marche pas.
3. **« Enroll »** / « S'inscrire au Apple Developer Program ».
4. Type d'entité : **Individual / Sole Proprietor**.
5. **Vérification d'identité** : scanner une pièce d'identité (passeport / carte) + le visage.
   ⚠️ Le nom sur la pièce doit correspondre au nom du compte Apple.
6. **99 €/an** (renouvellement auto — coupable plus tard dans les réglages).
7. Attends le mail *« Welcome to the Apple Developer Program »* — souvent quelques heures,
   parfois 24–48 h.

### Partie A (variante) — S'inscrire par le navigateur

Au lieu de l'app iPhone (11.12.2026, elle préfère le navigateur) :

1. **developer.apple.com/programs/enroll** (ou developer.apple.com → **Account**).
2. Connexion avec **le même identifiant Apple que le Mac** (`zikabiabraham@protonmail.com`) + code 2FA.
3. Accepte l'**Apple Developer Agreement** (si demandé).
4. **« Start Your Enrollment »** → **Entity Type : Individual / Sole Proprietor**.
5. Infos (nom légal, adresse — comme sur la pièce d'identité).
6. ⚠️ Apple peut quand même demander la **vérification d'identité dans l'app iPhone
   « Apple Developer »** (scan pièce + visage). Si ce message apparaît, c'est la seule
   partie qui passe par le téléphone.
7. **99 €/an** → attendre le mail *« Welcome to the Apple Developer Program »*.

### Partie B — Basculer l'app sur le compte payant (sur le Mac, 5 min)

Une fois le mail reçu :

```bash
cd ~/Etude-et-revision-exercice-et-Examen/app && git pull
open ios/Runner.xcworkspace   # ⚠️ .xcworkspace, pas .xcodeproj
```

Dans Xcode :
1. **Xcode → Settings → Accounts** → clique ton Apple ID → une équipe **« Bi Abraham Zika »**
   apparaît **sans** *(Personal Team)* : c'est la payante.
2. Colonne de gauche → **Runner** → onglet **Signing & Capabilities** :
   - **Automatically manage signing** coché
   - **Team** → l'équipe **payante** (sans « Personal Team »)
   - Bundle Identifier : peut rester `de.zika.deutschTaeglich`
3. Branche l'iPhone, choisis-le comme destination en haut, appuie sur **▶︎**.

Résultat : l'app est signée **pour 1 an**. Plus besoin de refaire chaque semaine.
Un carré rouge dans Xcode → envoie-moi le **texte exact** du message.

---

## Le mode d'emploi complet, si tu dois tout refaire un jour

### Avant de commencer — lis ces quatre lignes

| | |
|---|---|
| **L'app s'arrête au bout de 7 jours** | Elle ne disparaît pas, mais elle refuse de s'ouvrir. Il faut rebrancher l'iPhone au Mac et relancer. |
| **Il faut un Mac** | Pas de Mac, pas d'app. Ni Windows, ni iPad, ni le téléphone seul. C'est une règle d'Apple, pas un manque du projet. |
| **Trois apps maximum** | Un compte gratuit peut faire tourner 3 apps signées à la fois. |
| **La première fois est longue** | Xcode fait ~15 Go à télécharger. Compte une soirée. Les fois suivantes : 5 minutes. |

**Si tu n'as pas de Mac, arrête-toi ici** et reste sur Safari → Partager → *Sur l'écran
d'accueil*. Tu y gagnes la voix allemande, tes réponses sauvegardées et une icône sur
l'écran. Tu n'y perds que le hors-ligne.

---

## Ce qu'il te faut

- Un **Mac** (le tien, celui de quelqu'un, celui de l'école — n'importe lequel)
- Ton **iPhone** et son **câble**
- Ton **identifiant Apple** habituel (celui de l'App Store — gratuit, rien à payer)

---

## Étape 1 — Xcode

Sur le Mac : **App Store** → chercher **Xcode** → installer. C'est gratuit et très gros.

Quand c'est fini, ouvre Xcode une fois et accepte la licence. Puis, dans le Terminal :

```bash
sudo xcodebuild -license accept
sudo xcode-select -s /Applications/Xcode.app/Contents/Developer
xcodebuild -runFirstLaunch
```

## Étape 2 — Flutter sur le Mac

Dans le Terminal :

```bash
# Homebrew, si tu ne l'as pas :
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

brew install --cask flutter
brew install cocoapods
flutter doctor
```

`flutter doctor` doit montrer une coche verte devant **Xcode**. S'il manque quelque chose,
il te dit quoi faire — suis ses instructions, elles sont fiables.

## Étape 3 — Récupérer le projet

```bash
git clone https://github.com/Williamszika/Etude-et-revision-exercice-et-Examen.git
cd Etude-et-revision-exercice-et-Examen
git checkout claude/nursing-exam-prep-workflow-gvn5u0
cd app
flutter pub get
```

## Étape 4 — Ton identifiant Apple dans Xcode

Ouvre le projet :

```bash
open ios/Runner.xcworkspace
```

⚠️ **`Runner.xcworkspace`, pas `Runner.xcodeproj`.** Avec le mauvais fichier, rien ne compile.

Dans Xcode :

1. Menu **Xcode → Settings → Accounts** → **+** → **Apple ID** → connecte-toi.
   Ton compte apparaît avec l'équipe **« Ton Nom (Personal Team) »**. C'est elle qu'il faut.
2. Dans la colonne de gauche, clique sur **Runner** (tout en haut, l'icône bleue).
3. Onglet **Signing & Capabilities**.
4. Coche **Automatically manage signing**.
5. **Team** → choisis ton **Personal Team**.
6. **Bundle Identifier** → remplace `de.zika.deutschTaeglich` par quelque chose
   **d'unique à toi**, par exemple `de.zika.deutschtaeglich.bia`.
   *Apple refuse un identifiant déjà pris par quelqu'un d'autre dans le monde.*

Si un carré rouge s'affiche, lis-le : neuf fois sur dix c'est l'identifiant à changer.

## Étape 5 — Brancher et lancer

1. Branche l'iPhone au Mac. Sur le téléphone : **Se fier à cet ordinateur** → ton code.
2. Sur l'iPhone : **Réglages → Confidentialité et sécurité → Mode développeur** → **activer**.
   Le téléphone redémarre. *(iOS 16 et plus. Sur iOS 15, cette étape n'existe pas.)*
3. Dans Xcode, en haut, choisis **ton iPhone** comme destination (pas un simulateur).
4. Appuie sur **▶︎**.

Xcode compile, installe, et lance l'app.

## Étape 6 — La seule étape qui surprend tout le monde

La première fois, l'app s'installe mais **refuse de s'ouvrir** : *« Développeur non fiable »*.

Sur l'iPhone : **Réglages → Général → VPN et gestion de l'appareil** → ton identifiant Apple
→ **Faire confiance**.

Maintenant elle s'ouvre.

---

## Au bout de 7 jours

L'app ne s'ouvre plus. Rien n'est cassé, c'est Apple qui coupe la signature.

Rebranche l'iPhone, ouvre Xcode, appuie sur **▶︎**. Trente secondes. Tes réponses et tes
coches de vocabulaire sont conservées.

**Tu n'as pas besoin de refaire les étapes 1 à 4** — seulement lancer.

---

## Est-ce que ça vaut le coup ?

Franchement : **seulement si le hors-ligne compte beaucoup pour toi.**

| | Safari + écran d'accueil | L'app installée |
|---|---|---|
| Voix allemande (dictée, lecture, prononciation) | ✅ | ✅ |
| Réponses et coches gardées | ✅ | ✅ |
| Nouvelles leçons automatiques | ✅ | ✅ |
| Icône sur l'écran d'accueil | ✅ | ✅ |
| **Fonctionne sans réseau** | ❌ | ✅ |
| À refaire tous les 7 jours | — | ⚠️ oui |
| Il faut un Mac | — | ⚠️ oui |

L'app apporte **une seule chose** : le hors-ligne. Si tu révises dans le métro ou en service
sans réseau, ça change tout. Sinon, Safari suffit largement.

---

## Si ça coince

Envoie-moi **le texte exact** du message d'erreur de Xcode — pas une description, le texte.
Les erreurs de signature se ressemblent toutes et se distinguent sur un mot.

Ce que je **ne** peux **pas** faire d'ici : compiler pour iPhone (il faut macOS) ni signer à ta
place (il faut ton compte). Ce que je peux faire : corriger le code, et il est déjà vérifié —
le contrôle `flutter build ios --release --no-codesign` tourne sur GitHub à chaque modification
et il est au vert.
