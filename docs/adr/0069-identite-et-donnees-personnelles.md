# ADR 0069 : identité propre, second facteur, une clé par personne

- **Status**: Accepted, signé par @gilmry le 2026-12-24. Amendé le même jour, voir en fin de page
- **Date**: 2026-12-24
- **Irréversible** : le format chiffré et la séparation des clés, dès la première donnée réelle
- **Track**: Security / Legal-compliance
- **Related**: #1046, FR-002, FR-003, FR-045, [Sluis](https://github.com/gilmry/sluis) ADR-018 et
  ADR-019, `kit-actix` ADR-002

## Contexte

Une personne est inscrite une fois pour toutes ses ACP. Le PRD exige un second facteur pour
l'administratrice et le syndic, des fiches chiffrées par personne, et un droit à l'effacement.
Le kit a les comptes, les sessions et le chiffrement par personne. Il n'a pas le second facteur.

## Décision

### Se connecter

1. **KoproGo tient ses comptes.** Mot de passe haché par Argon2id, douze caractères au moins,
   essais ralentis. Aucun fournisseur d'identité externe en 0.1.0.
2. **Session en base**, dans un cookie `HttpOnly`, `Secure`, `SameSite=Strict`. Seule son empreinte
   est gardée. Se déconnecter ou changer de mot de passe la révoque aussitôt.
3. **Second facteur par code à six chiffres** (TOTP, RFC 6238) et codes de secours à usage unique.
   Un code ne sert qu'une fois.
4. **Il est exigé par le titre, pas par le compte.** Bruno se connecte sans code pour lire sa part.
   Pour agir comme syndic, le service d'accès refuse tant que la session n'a pas ce facteur.
   Même règle pour une délégation de validation et pour l'administratrice.
5. **La première administratrice** est créée par une commande sur le serveur, jamais par une route.
   Il n'y a aucun compte ni mot de passe par défaut.

### Protéger et effacer

6. **Une clé par personne** pour sa fiche (nom, adresse, courriel, téléphone) et son secret de second
   facteur. **Une clé par ACP** pour ses pièces. Les clés, enveloppées, sont dans une base à
   part. La clé maîtresse reste dans le coffre géré par Sluis.
7. **Retrouver par courriel** passe par une empreinte à clé, jamais par le courriel en clair.
8. **Effacer, c'est détruire la clé.** C'est refusé tant qu'un titre est en cours. Les actes gardent
   l'identifiant et restent valables. Les sauvegardes deviennent illisibles pour cette fiche.
9. **Les journaux ne portent que des identifiants.** Un test y cherche les noms des données d'essai.

## Alternatives écartées

- **Un fournisseur d'identité (Keycloak).** Un service de plus à exploiter, plus lourd que
  l'application. Le kit garde cette porte ouverte.
- **Clés d'accès (passkeys).** Plus sûres contre l'hameçonnage, mais à éprouver avec des syndics
  bénévoles. À étudier ensuite.
- **Code par courriel.** Il ne protège plus rien si la boîte est prise.

## Conséquences

- Téléphone et codes de secours perdus : l'administratrice vérifie la personne hors du produit,
  puis la commande du serveur retire le second facteur. L'ACP en est prévenue.
- Coffre indisponible : les noms ne s'affichent plus, les chiffres et les dates oui.
- **Limites** : le serveur voit en clair ce qu'il affiche. Un PV signé et numérisé contient des noms
  qu'on ne peut pas effacer un par un : la question est chez le juriste (modèle, § 13, point 4).

## Amendement du 2026-12-24

Le texte signé reste tel quel au-dessus. Ces précisions sont décidées **par délégation du PO**.

1. **La clé de l'ACP** protège aussi les comptes bancaires, les noms cités sans compte (A5) et les coordonnées qui
   attendent une confirmation. Une personne pas encore inscrite n'a pas de clé à elle.
2. **Ces coordonnées en attente vivent hors de l'acte**, comme une fiche. L'acte, immuable, n'en garde que la
   référence. À la confirmation, la fiche de la personne est créée et elles sont effacées.

**Limite** : un nom cité sans compte partage la clé de toute l'ACP. On ne peut pas l'effacer en détruisant une clé.
Des coordonnées jamais confirmées n'ont pas encore de durée de garde : à fixer par l'architecte sécurité.
