# 2026-12-24 : revue de sécurité de la conception

- **Rôle** : architecte sécurité (Foyer, phase A)
- **Autorisé par** : mission confiée par la session de coordination ; choix techniques délégués par le PO

## Fait

- Lu : modèle, PRD, contrat, matrice, architecture, ADR 0064 à 0071, stories des epics 0 et 1.
- Rédigé : [sécurité](../conception/securite.md). Actifs, acteurs, abus par parcours, flux permis, défaut à planter
  pour chaque exigence, sources.
- Architecture : segmentation au § 9, table des menaces au § 10. SEC-019 à SEC-028 ajoutées. Quinze anciennes précisées
  dans la table, aucune retirée.

## Trouvé en route

- Une personne n'appartient à aucune ACP : ni la clé composée, ni la politique de lignes d'ACP ne la protègent.
- Des coordonnées préparées par un syndic pouvaient devenir celles d'une personne déjà inscrite.
- La liste des titres disait au syndic si son délégué avait déjà un compte.
- Le contrat ne borne presque aucun texte, liste ou nombre, et décrit un second moyen de s'identifier, jamais expliqué.
- Une clé détruite revient si la sauvegarde des clés est restaurée.

## Prouvé, et pas prouvé

- `bash harness/ci.sh` : rouge pour les quatre écarts de stories d'avant, et pour les dix exigences neuves sans story.
  Le reste est vert, liens compris. Les identifiants de la table et de la page concordent.
- Aucune parade n'est prouvée : il n'y a pas de code. Les tests `@security` sont décrits, pas écrits.
- L'application du RGPD à la lecture de son propre vote reste à confirmer par le juriste.

## Pas fait

- Ni contrat, ni PRD, ni matrice, ni story modifiés : les demandes sont listées dans sécurité, § 6.
- Trois questions attendent le PO : sécurité, § 7.
- Aucun essai contre un système en ligne. `legacy` n'a pas été ouverte.

## Seconde passe du même jour : après la validation croisée

Départ : `1163c4a0`. Mission confiée par la session de coordination. Choix pris par délégation du PO.

### Fait

- [Sécurité](../conception/securite.md), § 5 : coordonnées à inscrire, titulaires d'un même lot et vente, commande du
  serveur, taille des réponses, séance sans syndic. Chaque point dit ce que le test montre et le défaut à remettre.
- Trois chiffres fixés pour SEC-017, et la story qui construit `mesure` : 3.5.
- § 7, question D : aucun second facteur exigé de qui tient la séance sans syndic.
- Table de la menace à la story, avec les exigences que des stories doivent encore citer.
- Aucune exigence ajoutée : les 28 numéros suffisent.

### Prouvé, et pas prouvé

- Aucune parade n'est prouvée : il n'y a pas de code.
- Le seuil d'un million d'octets vient d'une estimation à la main. Le débit et le quota sont des hypothèses. Rien n'a été
  mesuré.
- La table des stories a été tirée des fichiers de stories par un script, au départ de cette passe.

### Pas fait

- Aucun autre document modifié : les demandes aux autres personas sont dans la remise.
- `legacy` n'a pas été ouverte.

## Troisième passe, le 2026-12-25 : courriel à confirmer et accès fermé

Départ : `32e15b1e`. Mission confiée par la session de coordination. Choix pris par délégation du PO.

### Fait

- [Sécurité](../conception/securite.md), § 5 : courriel à confirmer, fermeture d'un accès, relance de la première
  administratrice. Textes des annonces `courriel_modifie` et `acces_ferme`, tests et défauts à remettre.
- Traces hors ACP : motif libre accepté, garde de cinq ans proposée.
- § 6 : la ligne SEC-017 est à jour, le contrat porte le 429 et le refus de quota.
- Table de la menace à la story : 78 stories, avec ce que 1.3, 1.13 et 6.14 doivent encore citer.
- Aucune exigence ajoutée.

### Prouvé, et pas prouvé

- Aucune parade n'est prouvée : il n'y a pas de code.
- La table des stories a été tirée des fichiers par un script. La colonne « À ajouter » est un jugement.
- La durée de garde des traces est à confirmer par un juriste.

### Pas fait

- Aucun autre document modifié : les demandes aux autres personas sont dans la remise.
- `legacy` n'a pas été ouverte.

## Quatrième passe, le 2026-12-25 : constat, confirmation et délai

Départ : `0f327cdb`. Mission confiée par la session de coordination. Choix pris par délégation du PO.

### Fait

- Relecture de ce qui a changé depuis `7f00d815`, et du § 5 de [sécurité](../conception/securite.md) écrit par l'Architecte.
- § 5 : deux parties neuves, « Constater et confirmer » et « Titulaires et acte de base corrigé », avec leurs tests et leurs défauts à
  remettre. Nom corrigé : la pièce est exigée. SEC-009 et SEC-014 complétées.
- § 4 : la commande du serveur et le stockage. § 6 : quatre lignes.
- [Architecture](../conception/architecture.md), § 10 : ligne SEC-014.
- Aucune exigence ajoutée : les 28 numéros suffisent.

### Prouvé, et pas prouvé

- Aucune parade n'est prouvée : il n'y a pas de code.
- La table de la menace à la story n'a pas été recomptée : les stories ne sont pas encore reprises.

### Pas fait

- Aucun autre document modifié : les demandes aux autres personas sont dans la remise.
- `legacy` n'a pas été ouverte.
