# ADR 0068 : le contrat d'API est écrit d'abord, le code le rejoint

- **Status**: Proposed, à signer par @gilmry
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

### Deux trous trouvés, à corriger dans le contrat

Ils tiennent dans les 80 points. Le contrat n'est pas modifié avant accord.

| Manque | Correction proposée |
|---|---|
| `POST /moi/second-facteur` demande un code, mais rien ne donne le secret à enregistrer dans l'application, ni les codes de secours | Sans code, la réponse donne le secret, une seule fois. Avec le code, elle active et donne les codes de secours, une seule fois |
| Aucun chemin pour un mot de passe oublié ou un lien d'activation expiré | `POST /activation` avec un courriel seul envoie un nouveau lien. La réponse est la même, que le courriel soit connu ou non |

Le nouveau mot de passe ne lève pas le second facteur.

## Alternatives écartées

- **Générer le fichier depuis le code.** Il décrirait ce qu'on a fait, pas ce qu'on a décidé.
- **Contrat sans `utoipa`, avec des contrôles écrits chez nous.** C'est le choix de Kongruenz. Le
  kit a déjà l'autre, et le PRD validé le nomme.

## Conséquences

- Ajouter un point d'API demande d'en retirer un, ou de revoir le périmètre avec le PO.
- Changer le contrat se fait dans la même PR que le code, avec sa raison.
