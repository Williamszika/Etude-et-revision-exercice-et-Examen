---
name: "administratif"
description: "PDF administratifs : fusionner, découper, remplir un formulaire, puis ouvrir, annoter et signer (dossiers, formulaires, contrats, attestations, candidatures)."
---

# Administratif : préparer un PDF, puis l'annoter et le signer

Un seul point d'entrée pour le travail administratif sur des PDF. Il enchaîne deux outils existants : le skill `pdf` (fabriquer et modifier le fichier) et le plugin `pdf-viewer` (voir, annoter, signer sur l'ordinateur).

Pour **comprendre** un document avant de le remplir ou le signer, utilise d'abord le skill `document-general`.

## 1. Choisir l'outil

| Demande | Outil |
|---|---|
| fusionner, découper, réordonner, faire pivoter des pages | skill `pdf` |
| créer un PDF (lettre, attestation, dossier), convertir en PDF | skill `pdf` |
| remplir un formulaire PDF | skill `pdf` ; ou `pdf-viewer:fill-form` s'il veut voir et corriger les champs à l'écran |
| filigrane, mot de passe, OCR d'un scan | skill `pdf` |
| ouvrir et regarder un PDF sur l'ordinateur | `pdf-viewer:open` |
| surligner, commenter, annoter | `pdf-viewer:annotate` |
| placer une signature | `pdf-viewer:sign` |

Charge le SKILL.md de l'outil choisi avant de l'utiliser et suis ses règles.

## 2. L'ordre

1. **Rassembler** : lister les pièces (fichiers envoyés, Drive, dossier de l'ordinateur) et dire ce qui manque.
2. **Préparer** avec `pdf` : remplir, fusionner dans le bon ordre, nommer clairement (`2026-12_Dossier_Nom.pdf`). Toujours travailler sur une copie, jamais sur l'original.
3. **Vérifier** : ouvrir le résultat et regarder chaque page (nombre de pages, ordre, champs remplis, rien de coupé).
4. **Annoter / signer** avec `pdf-viewer`, seulement si c'est demandé.
5. **Livrer** : envoyer le fichier final et dire en une ligne ce qui a été fait.

## 3. Règles

- **Données personnelles** : n'écrire dans un formulaire que ce que l'utilisateur a donné lui-même. Ne jamais inventer une date, un numéro ou une adresse ; laisser le champ vide et le signaler.
- **Numéros sensibles** (IBAN, carte, numéro d'identité, numéro fiscal ou de sécurité sociale) : ne pas les saisir ; indiquer le champ à remplir lui-même.
- **Signature** : seulement sur demande explicite, avec sa propre signature, après lui avoir montré le document final. Une signature engage : rappeler en une phrase de relire avant.
- **Envoi** : ne jamais envoyer le dossier à un tiers (e-mail, portail) sans son accord explicite.
- `pdf-viewer` a besoin de son ordinateur allumé avec l'application Claude ouverte ; sinon, faire tout ce que le skill `pdf` permet et dire ce qui reste à faire sur l'ordinateur.
- Document juridique ou financier : informatif seulement, pas un avis ; renvoyer à un professionnel pour une décision.


## Journal obligatoire — chaque utilisation est documentée (règle du 06.12.2026)

Williams veut que **tout ce que fait ce skill soit documenté et enregistré** dans son dépôt GitHub
`Williamszika/Etude-et-revision-exercice-et-Examen`, dossier `skills/administratif/`.

À **chaque** utilisation, sans qu'on le demande :
1. Ajouter une entrée dans `skills/administratif/journal/AAAA-MM.md` (un fichier par mois, le plus récent en haut) :
   jour, date, heure (Europe/Berlin), qui a demandé, la demande, ce qui a été fait, fichiers ou liens produits, ce qui reste ouvert.
2. Ajouter une ligne dans le tableau de `skills/administratif/HISTORIQUE.md`.
3. Si le skill est amélioré, noter le changement dans `skills/administratif/CHANGELOG.md` et y copier le nouveau `SKILL.md`.
4. Commit + push en fin d'échange, message en français.

Rien d'inventé : une heure inconnue s'écrit « heure inconnue ». Jamais de clé, de mot de passe ou de jeton dans le dépôt.
Si le dépôt n'est pas accessible dans la session, le dire à la fin de la réponse et donner l'entrée prête à coller.
