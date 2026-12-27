# 2026-12-24 : revue de sécurité de la conception

- **Rôle** : architecte sécurité (Foyer, phase A)
- **Autorisé par** : mission confiée par la session de coordination ; choix techniques délégués par le PO

## Fait

- Lu : modèle, PRD, contrat, matrice, architecture, ADR 0064 à 0071, stories des epics 0 et 1.
- Rédigé : [sécurité](../conception/securite.md). Actifs, acteurs, exigences par parcours, flux permis, défaut à planter
  pour chaque exigence, sources.
- Architecture : segmentation au § 9, table des menaces au § 10. SEC-019 à SEC-028 ajoutées. Quinze anciennes précisées
  dans la table, aucune retirée.

## Trouvé en route

- Une personne n'appartient à aucune ACP : `personnes` et `fiches` ont leur propre politique de lignes.
- Des coordonnées préparées avec un titre ne modifient jamais une fiche déjà inscrite.
- La liste des titres répond la même chose, que le délégué ait un compte ou non.
- Tout ce qui s'envoie est borné dans le contrat, et il n'y a qu'un seul moyen de s'identifier.
- La liste des clés détruites est rejouée après une restauration.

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

## Cinquième passe, le 2026-12-25 : règles neuves, flux et restauration

Départ : `f0406ed2`. Mission confiée par la session de coordination. Choix pris par délégation du PO.

### Fait

- [Sécurité](../conception/securite.md), § 5 : titre préparé, acte de base, numéro de lot, lot neuf, mandataire, fiche d'une
  administratrice, courriel d'un syndic, trois annonces, rejeu du journal, avec leurs tests et leurs défauts à remettre.
- § 4 : flux de la commande, du journal et de l'horloge ; accès nominatif et alertes, à garantir par Sluis. § 6 : treize routes.
- § 2, 3 et 8 : accès, exigences par parcours et limites utiles aux ACP.
- [Architecture](../conception/architecture.md), § 9 et 10, ADR 0065 et 0069, règle C1 du modèle : phrases raccourcies, règles
  inchangées.
- Aucune exigence ajoutée ni affaiblie : les 28 numéros suffisent.

### Prouvé, et pas prouvé

- Aucune parade n'est prouvée : il n'y a pas de code.
- L'écart d'horloge admis et le délai des alertes restent à fixer avec Sluis.

### Pas fait

- La table de la menace à la story n'est pas recomptée : les stories ne sont pas encore reprises.
- Le nombre de lectures à relire par le PO ne change pas : seize.
- `legacy` n'a pas été ouverte.

## Sixième passe, le 2026-12-25 : la pièce d'un acte de base

Départ : `4a5ae627`. Mission confiée par la session de coordination. Décidé par délégation du PO, à relire par le PO.

### Fait

- Une règle : un brouillon d'acte de base ne cite qu'une pièce déposée à cette fin (B2). Une lecture : qui est appelé à le valider lit
  cette pièce, le temps de l'attente, avec une trace (S1).
- Modèle, PRD, contrat, matrice, parcours 12, architecture § 4 et 9 bis, [sécurité](../conception/securite.md) § 5, ADR 0065, 0068 et
  0071. Dix-sept lectures à relire par le PO, 80 points d'API.
- Gate `conception` : un refus exigé sur deux routes, une phrase commune, deux contrôles des parcours. Tests écrits d'abord, vus rouges.
  Seize défauts remis un par un dans une copie : tous vus.

### Prouvé, et pas prouvé

- Aucune parade n'est prouvée : il n'y a pas de code.
- Le gate ne lit pas la nature d'une pièce dans un parcours.

### Pas fait

- Les stories et leur README, qui reviennent au Scrum Master.
- `legacy` n'a pas été ouverte.
