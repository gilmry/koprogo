# ADR 0068 : le contrat d'API est écrit d'abord, le code le rejoint

- **Status**: Accepted, signé par @gilmry le 2026-12-24
- **Date**: 2026-12-24
- **Irréversible** : une rupture de `/api/v1`, dès qu'un tiers s'en sert
- **Track**: Software
- **Related**: #1046, [PRD](../conception/prd.md) § 9 bis, [contrat](../../openapi/koprogo.openapi.json)

## Contexte

Foyer exige que le contrat soit tenu par des machines avant tout découpage en stories. Le fichier
existe : 80 points d'API, le plafond fixé par le brief.

## Décision

1. **Le fichier fait foi.** Il s'écrit à la main et ne se régénère jamais depuis le code.
2. **Quatre contrôles**, posés avec le squelette et rouges au premier écart :

   | Contrôle | Ce qu'il voit |
   |---|---|
   | `utoipa` sur chaque route et chaque type, comparé au fichier | une route ou un champ en trop, en moins, ou d'une autre forme |
   | Schemathesis contre le vrai serveur | un code ou un corps non prévu, toute erreur 5xx |
   | client TypeScript généré, puis comparé | un écran écrit contre un ancien contrat |
   | `deny_unknown_fields` partout | un champ inconnu accepté en silence |

3. **Le contrat avance avec le code** : chaque route qui n'existe pas encore est listée comme « à
   venir ». La liste ne peut que rétrécir, et doit être vide à la release.
4. **Aucun identifiant d'ACP, aucune majorité, aucune part dans un corps** de demande. Ils viennent
   du chemin, du titre ou du calcul.

### Quatre trous corrigés

Accord de @gilmry le 2026-12-24. Le contrat garde ses 80 points d'API.

| Manque | Correction |
|---|---|
| Rien ne donnait le secret du second facteur, ni les codes de secours | `POST /moi/second-facteur` sans code donne le secret, une seule fois. Avec le code, il active et donne huit codes de secours, une seule fois |
| Aucun chemin pour un mot de passe oublié ou un lien expiré | `POST /activation` avec un courriel seul envoie un nouveau lien. La réponse est la même, que le courriel soit inscrit ou non |
| L'administratrice n'a pas de titre, et le contrat en exigeait un partout dans une ACP | `Titre-Id` est facultatif sur les 29 routes que la [matrice des rôles](../conception/matrice-des-roles.md) lui ouvre. Un contrôle compare les deux fichiers |
| Inscrire une ACP demandait une pièce, qui ne se dépose que dans une ACP | `POST /acps` reçoit le fichier. L'ACP et sa première pièce naissent ensemble |

Deux protections vont avec les deux premiers :

- un nouveau mot de passe ferme les sessions ouvertes et ne lève pas le second facteur ;
- un second facteur actif ne se remplace que depuis une session qui l'a passé. Sinon, une
  boîte de courriel volée suffirait à en poser un autre.

**Limite** : tant qu'une personne n'a pas activé son second facteur, sa boîte de courriel est sa seule
protection. Un syndic l'active donc avant son premier acte.

## Alternatives écartées

- **Générer le fichier depuis le code.** Il décrirait ce qu'on a fait, pas ce qu'on a décidé.
- **Contrat sans `utoipa`, avec des contrôles écrits chez nous.** C'est le choix de Kongruenz. Le
  kit a déjà l'autre, et le PRD validé le nomme.

## Conséquences

- Ajouter un point d'API demande d'en retirer un, ou de revoir le périmètre avec le PO.
- Changer le contrat se fait dans la même PR que le code, avec sa raison.
