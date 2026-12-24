# RICE produit — v0.1.0, à Reach et Impact substitués

*Généré par `scripts/rice-produit.py`. Ne pas éditer à la main.*

> **Deux facteurs sur quatre sont des substituts.** KoproGo n'a aucun
> utilisateur : la v0.1.0 n'est pas sortie. `Reach` est donc le nombre
> de chantiers qu'une issue débloque, et `Impact` son palier légal.
> Ce ne sont pas Reach et Impact au sens de RICE, et les appeler ainsi
> sans le dire reviendrait à habiller de l'intuition en arithmétique.
>
> À la bêta fermée, les signaux RACE existeront et ce script devra
> être **réécrit**, pas ajusté.

**Confiance** : 75 passe(s) réellement mesurée(s) au 
registre CSI. Tant que ce nombre est bas, le classement vaut comme
**ordre**, pas comme mesure.

**Portée** : les 148 issues planifiées au Gantt. Les constats sans
issue, les chapeaux et les issues « à fermer ? » n'y figurent pas.

**L'ADR 0049 tient** : tout reste dans la 0.1.0. Un score bas dit
« en dernier », jamais « hors release ».

## Là où RICE contredit MoSCoW

Ces lignes ne tranchent rien : elles demandent un arbitrage. Un
classement qui confirmerait MoSCoW partout n'apprendrait rien.

**Classées `Could`, et pourtant dans les quinze premières** —
elles débloquent beaucoup, ou portent un article :

- **#805** (rang 4, score 0.28) — débloque 8 chantiers, palier 3 : cite Art. 3.89
- **#585** (rang 10, score 0.13) — débloque 6 chantiers, palier 2 : touche « acp »

**Classées `Must`, et dans la moitié basse** — à vérifier : un
`Must` qui ne débloque rien et ne porte aucun article est
peut-être un `Should` qui s'ignore :

- **#1004** (rang 82, score 0.028) — cite art. 3.88
- **#1008** (rang 83, score 0.028) — étiquette legal-compliance, sans article cité
- **#1010** (rang 84, score 0.028) — étiquette legal-compliance, sans article cité
- **#581** (rang 85, score 0.021) — touche « acp »
- **#841** (rang 92, score 0.021) — touche « périmètre »
- **#976** (rang 96, score 0.021) — touche « identité »
- **#1071** (rang 98, score 0.021) — touche « acp »
- **#864** (rang 111, score 0.019) — touche « identité »
- … et 18 autres

## Le classement

| # | Score | Cap. | MoSCoW | Reach* | Impact* | Conf. | Effort | Pourquoi ce palier |
|---|---:|---|---|---:|---:|---:|---:|---|
| #1068 | **0.467** | C1.7 | Must | 14 | 3 | 0.6 | 57.8 | cite art. 3.89 |
| #432 | **0.353** | C9.3 | Should | 33 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #1053 | **0.353** | C9.3 | Should | 33 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #805 | **0.28** | C8.1 | Could | 8 | 3 | 0.6 | 57.8 | cite Art. 3.89 |
| #1069 | **0.259** | C1.7 | Must | 13 | 2 | 0.6 | 64.8 | touche « migration » |
| #1070 | **0.222** | C1.7 | Must | 11 | 2 | 0.6 | 64.8 | touche « acp » |
| #1072 | **0.204** | C1.7 | Must | 10 | 2 | 0.6 | 64.8 | touche « acp » |
| #802 | **0.185** | C5.2 | Must | 9 | 2 | 0.6 | 64.8 | touche « périmètre » |
| #942 | **0.185** | C7.1 | Must | 5 | 2 | 0.6 | 39.0 | touche « acp » |
| #585 | **0.13** | C3.3 | Could | 6 | 2 | 0.6 | 64.8 | touche « acp » |
| #940 | **0.125** | C7.4 | Must | 5 | 2 | 0.6 | 57.8 | touche « identité » |
| #797 | **0.093** | C5.1 | Should | 9 | 1 | 0.6 | 64.8 | aucun article, aucun marqueur d'irréversibilité |
| #1048 | **0.093** | C7.4 | Must | 8 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #938 | **0.092** | C7.4 | Must | 5 | 1 | 0.6 | 39.0 | aucun article, aucun marqueur d'irréversibilité |
| #983 | **0.092** | C7.1 | Must | 5 | 1 | 0.6 | 39.0 | aucun article, aucun marqueur d'irréversibilité |
| #1093 | **0.092** | C7.4 | Must | 5 | 1 | 0.6 | 39.0 | aucun article, aucun marqueur d'irréversibilité |
| #1141 | **0.092** | C7.4 | Must | 5 | 1 | 0.6 | 39.0 | aucun article, aucun marqueur d'irréversibilité |
| #1142 | **0.092** | C7.4 | Must | 5 | 1 | 0.6 | 39.0 | aucun article, aucun marqueur d'irréversibilité |
| #576 | **0.083** | C1.1 | Must | 2 | 3 | 0.6 | 64.8 | cite Art. 3.87 |
| #579 | **0.083** | C1.2 | Should | 2 | 3 | 0.6 | 64.8 | étiquette legal-compliance, sans article cité |
| #1039 | **0.083** | C7.4 | Must | 7 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #587 | **0.062** | C3.2 | Could | 2 | 2 | 0.6 | 57.8 | touche « acp » |
| #880 | **0.062** | C7.1 | Must | 5 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #966 | **0.062** | C7.1 | Must | 5 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #1088 | **0.062** | C7.4 | Must | 5 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #1140 | **0.062** | C7.4 | Must | 5 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #1144 | **0.062** | C7.4 | Must | 5 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #1149 | **0.062** | C7.4 | Must | 5 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #806 | **0.056** | C8.1 | Could | 1 | 3 | 0.6 | 64.8 | cite Art. 3.89 |
| #810 | **0.056** | C8.2 | Could | 1 | 3 | 0.6 | 64.8 | cite Art. 3.87 |
| #835 | **0.056** | C4.4 | Should | 2 | 2 | 0.6 | 64.8 | touche « périmètre » |
| #999 | **0.056** | C7.3 | Must | 5 | 1 | 0.6 | 64.8 | aucun article, aucun marqueur d'irréversibilité |
| #1082 | **0.056** | C4.7 | Must | 2 | 2 | 0.6 | 64.8 | touche « acp » |
| #1019 | **0.046** | C1.4 | Could | 0 | 3 | 0.6 | 39.0 | cite art. 3.90 |
| #1085 | **0.046** | C1.8 | Must | 0 | 3 | 0.6 | 39.0 | étiquette legal-compliance, sans article cité |
| #586 | **0.042** | C3.3 | Could | 1 | 2 | 0.6 | 57.8 | touche « acp » |
| #808 | **0.042** | C8.1 | Could | 1 | 2 | 0.6 | 57.8 | touche « périmètre » |
| #809 | **0.042** | C8.1 | Could | 1 | 2 | 0.6 | 57.8 | touche « acp » |
| #811 | **0.042** | C8.2 | Could | 1 | 2 | 0.6 | 57.8 | touche « acp » |
| #812 | **0.042** | C8.2 | Could | 1 | 2 | 0.6 | 57.8 | touche « acp » |
| #1081 | **0.042** | C4.7 | Must | 1 | 2 | 0.6 | 57.8 | touche « schéma » |
| #694 | **0.037** | C4.2 | Must | 1 | 2 | 0.6 | 64.8 | touche « scoping » |
| #762 | **0.037** | C4.5 | Should | 1 | 2 | 0.6 | 64.8 | touche « acp » |
| #798 | **0.037** | C4.2 | Must | 1 | 2 | 0.6 | 64.8 | touche « périmètre » |
| #1075 | **0.037** | C4.6 | Must | 1 | 2 | 0.6 | 64.8 | touche « acp » |
| #1076 | **0.037** | C4.6 | Must | 1 | 2 | 0.6 | 64.8 | touche « identité » |
| #1077 | **0.037** | C4.6 | Must | 1 | 2 | 0.6 | 64.8 | touche « migration » |
| #1078 | **0.037** | C4.6 | Must | 1 | 2 | 0.6 | 64.8 | touche « acp » |
| #1079 | **0.037** | C4.6 | Must | 1 | 2 | 0.6 | 64.8 | touche « acp » |
| #582 | **0.031** | C1.4 | Could | 0 | 3 | 0.6 | 57.8 | cite Art. 3.87 |
| #589 | **0.031** | C3.2 | Could | 0 | 2 | 0.6 | 39.0 | touche « acp » |
| #595 | **0.031** | C8.4 | Could | 0 | 2 | 0.6 | 39.0 | touche « acp » |
| #822 | **0.031** | C5.3 | Could | 0 | 3 | 0.6 | 57.8 | cite Art. 3.89 |
| #846 | **0.031** | C1.3 | Must | 0 | 3 | 0.6 | 57.8 | cite Art. 3.87 |
| #854 | **0.031** | C8.4 | Could | 0 | 3 | 0.6 | 57.8 | cite Art. 3.89 |
| #856 | **0.031** | C10.1 | Must | 0 | 2 | 0.6 | 39.0 | touche « acp » |
| #868 | **0.031** | C4.2 | Must | 0 | 2 | 0.6 | 39.0 | touche « migration » |
| #962 | **0.031** | C4.1 | Must | 0 | 2 | 0.6 | 39.0 | touche « périmètre » |
| #970 | **0.031** | C8.4 | Could | 0 | 2 | 0.6 | 39.0 | touche « périmètre » |
| #971 | **0.031** | C5.1 | Should | 0 | 2 | 0.6 | 39.0 | touche « périmètre » |
| #972 | **0.031** | C4.1 | Must | 0 | 2 | 0.6 | 39.0 | touche « rgpd » |
| #975 | **0.031** | C5.1 | Should | 0 | 3 | 0.6 | 57.8 | cite Art. 3.90 |
| #980 | **0.031** | C1.4 | Could | 0 | 3 | 0.6 | 57.8 | cite Art. 3.90 |
| #1006 | **0.031** | C1.1 | Must | 0 | 3 | 0.6 | 57.8 | cite art. 3.87 |
| #1011 | **0.031** | C2.4 | Must | 0 | 3 | 0.6 | 57.8 | étiquette legal-compliance, sans article cité |
| #1054 | **0.031** | C1.8 | Must | 0 | 3 | 0.6 | 57.8 | cite art. 3.78 |
| #1063 | **0.031** | C4.8 | Must | 0 | 2 | 0.6 | 39.0 | touche « périmètre » |
| #1074 | **0.031** | C1.7 | Must | 0 | 3 | 0.6 | 57.8 | cite art. 3.89 |
| #1084 | **0.031** | C1.1 | Must | 0 | 3 | 0.6 | 57.8 | cite art. 3.87 |
| #1086 | **0.031** | C1.8 | Must | 0 | 3 | 0.6 | 57.8 | cite Art. 3.87 |
| #555 | **0.028** | C4.5 | Should | 0 | 3 | 0.6 | 64.8 | cite Art. 3.87 |
| #556 | **0.028** | C5.3 | Could | 0 | 3 | 0.6 | 64.8 | cite Art. 3.84 |
| #577 | **0.028** | C1.1 | Must | 0 | 3 | 0.6 | 64.8 | cite Art. 3.87 |
| #578 | **0.028** | C1.2 | Should | 0 | 3 | 0.6 | 64.8 | étiquette legal-compliance, sans article cité |
| #583 | **0.028** | C1.4 | Could | 0 | 3 | 0.6 | 64.8 | cite Art. 3.88 |
| #635 | **0.028** | C2.3 | Could | 0 | 3 | 0.6 | 64.8 | cite Art. 3.86 |
| #820 | **0.028** | C5.3 | Could | 0 | 3 | 0.6 | 64.8 | cite Art. 3.90 |
| #824 | **0.028** | C5.3 | Could | 0 | 3 | 0.6 | 64.8 | cite Art. 3.87 |
| #826 | **0.028** | C5.3 | Could | 0 | 3 | 0.6 | 64.8 | cite Art. 3.87 |
| #855 | **0.028** | C1.5 | Should | 0 | 3 | 0.6 | 64.8 | cite Art. 3.94 |
| #1002 | **0.028** | C4.4 | Should | 0 | 3 | 0.6 | 64.8 | cite art. 3.89 |
| #1004 | **0.028** | C1.1 | Must | 0 | 3 | 0.6 | 64.8 | cite art. 3.88 |
| #1008 | **0.028** | C2.5 | Must | 0 | 3 | 0.6 | 64.8 | étiquette legal-compliance, sans article cité |
| #1010 | **0.028** | C2.5 | Must | 0 | 3 | 0.6 | 64.8 | étiquette legal-compliance, sans article cité |
| #581 | **0.021** | C1.1 | Must | 0 | 2 | 0.6 | 57.8 | touche « acp » |
| #588 | **0.021** | C3.2 | Could | 0 | 2 | 0.6 | 57.8 | touche « acp » |
| #590 | **0.021** | C3.3 | Could | 0 | 2 | 0.6 | 57.8 | touche « acp » |
| #592 | **0.021** | C6.1 | Should | 0 | 2 | 0.6 | 57.8 | touche « acp » |
| #817 | **0.021** | C8.2 | Could | 1 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #821 | **0.021** | C5.3 | Could | 0 | 2 | 0.6 | 57.8 | touche « acp » |
| #827 | **0.021** | C5.3 | Could | 0 | 2 | 0.6 | 57.8 | touche « périmètre » |
| #841 | **0.021** | C4.2 | Must | 0 | 2 | 0.6 | 57.8 | touche « périmètre » |
| #875 | **0.021** | C7.2 | Should | 0 | 2 | 0.6 | 57.8 | touche « périmètre » |
| #973 | **0.021** | C9.1 | Should | 0 | 2 | 0.6 | 57.8 | touche « périmètre » |
| #974 | **0.021** | C8.1 | Could | 0 | 2 | 0.6 | 57.8 | touche « périmètre » |
| #976 | **0.021** | C4.1 | Must | 0 | 2 | 0.6 | 57.8 | touche « identité » |
| #1022 | **0.021** | C5.1 | Should | 0 | 2 | 0.6 | 57.8 | touche « acp » |
| #1071 | **0.021** | C1.7 | Must | 0 | 2 | 0.6 | 57.8 | touche « acp » |
| #1083 | **0.021** | C8.4 | Could | 0 | 2 | 0.6 | 57.8 | touche « acp » |
| #1087 | **0.021** | C8.4 | Could | 0 | 2 | 0.6 | 57.8 | touche « acp » |
| #354 | **0.019** | C9.2 | Could | 1 | 1 | 0.6 | 64.8 | aucun article, aucun marqueur d'irréversibilité |
| #425 | **0.019** | C9.4 | Could | 0 | 2 | 0.6 | 64.8 | touche « migration » |
| #427 | **0.019** | C7.2 | Should | 0 | 2 | 0.6 | 64.8 | touche « périmètre » |
| #429 | **0.019** | C9.4 | Could | 0 | 2 | 0.6 | 64.8 | touche « migration » |
| #591 | **0.019** | C3.3 | Could | 0 | 2 | 0.6 | 64.8 | touche « acp » |
| #779 | **0.019** | C3.1 | Should | 0 | 2 | 0.6 | 64.8 | touche « périmètre » |
| #818 | **0.019** | C5.3 | Could | 0 | 2 | 0.6 | 64.8 | touche « périmètre » |
| #823 | **0.019** | C5.3 | Could | 0 | 2 | 0.6 | 64.8 | touche « périmètre » |
| #825 | **0.019** | C5.3 | Could | 0 | 2 | 0.6 | 64.8 | touche « périmètre » |
| #834 | **0.019** | C5.1 | Should | 0 | 2 | 0.6 | 64.8 | touche « acp » |
| #864 | **0.019** | C4.1 | Must | 0 | 2 | 0.6 | 64.8 | touche « identité » |
| #1027 | **0.019** | C4.2 | Must | 0 | 2 | 0.6 | 64.8 | touche « scoping » |
| #1073 | **0.019** | C1.7 | Must | 0 | 2 | 0.6 | 64.8 | touche « acp » |
| #1080 | **0.019** | C4.7 | Must | 0 | 2 | 0.6 | 64.8 | touche « migration » |
| #913 | **0.015** | C7.2 | Should | 0 | 1 | 0.6 | 39.0 | aucun article, aucun marqueur d'irréversibilité |
| #963 | **0.015** | C8.4 | Could | 0 | 1 | 0.6 | 39.0 | aucun article, aucun marqueur d'irréversibilité |
| #967 | **0.015** | C9.2 | Could | 0 | 1 | 0.6 | 39.0 | aucun article, aucun marqueur d'irréversibilité |
| #1013 | **0.015** | C2.5 | Must | 0 | 1 | 0.6 | 39.0 | aucun article, aucun marqueur d'irréversibilité |
| #1014 | **0.015** | C5.1 | Should | 0 | 1 | 0.6 | 39.0 | aucun article, aucun marqueur d'irréversibilité |
| #1015 | **0.015** | C1.1 | Must | 0 | 1 | 0.6 | 39.0 | aucun article, aucun marqueur d'irréversibilité |
| #1017 | **0.015** | C1.6 | Should | 0 | 1 | 0.6 | 39.0 | aucun article, aucun marqueur d'irréversibilité |
| #1020 | **0.015** | C5.1 | Should | 0 | 1 | 0.6 | 39.0 | aucun article, aucun marqueur d'irréversibilité |
| #1023 | **0.015** | C5.1 | Should | 0 | 1 | 0.6 | 39.0 | aucun article, aucun marqueur d'irréversibilité |
| #1024 | **0.015** | C4.2 | Must | 0 | 1 | 0.6 | 39.0 | aucun article, aucun marqueur d'irréversibilité |
| #1025 | **0.015** | C5.1 | Should | 0 | 1 | 0.6 | 39.0 | aucun article, aucun marqueur d'irréversibilité |
| #1026 | **0.015** | C5.1 | Should | 0 | 1 | 0.6 | 39.0 | aucun article, aucun marqueur d'irréversibilité |
| #1030 | **0.015** | C8.4 | Could | 0 | 1 | 0.6 | 39.0 | aucun article, aucun marqueur d'irréversibilité |
| #453 | **0.01** | C9.1 | Should | 0 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #731 | **0.01** | C9.1 | Should | 0 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #968 | **0.01** | C5.1 | Should | 0 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #969 | **0.01** | C4.2 | Must | 0 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #977 | **0.01** | C1.6 | Should | 0 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #1000 | **0.01** | C9.5 | Must | 0 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #1003 | **0.01** | C2.5 | Must | 0 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #1005 | **0.01** | C1.1 | Must | 0 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #1007 | **0.01** | C2.4 | Must | 0 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #1012 | **0.01** | C2.5 | Must | 0 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #1016 | **0.01** | C2.5 | Must | 0 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #1018 | **0.01** | C2.5 | Must | 0 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #1021 | **0.01** | C4.2 | Must | 0 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #1042 | **0.01** | C4.1 | Must | 0 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #1049 | **0.01** | C8.4 | Could | 0 | 1 | 0.6 | 57.8 | aucun article, aucun marqueur d'irréversibilité |
| #355 | **0.009** | C9.2 | Could | 0 | 1 | 0.6 | 64.8 | aucun article, aucun marqueur d'irréversibilité |
| #515 | **0.009** | C9.1 | Should | 0 | 1 | 0.6 | 64.8 | aucun article, aucun marqueur d'irréversibilité |
| #813 | **0.009** | C8.3 | Could | 0 | 1 | 0.6 | 64.8 | aucun article, aucun marqueur d'irréversibilité |
| #1001 | **0.009** | C4.2 | Must | 0 | 1 | 0.6 | 64.8 | aucun article, aucun marqueur d'irréversibilité |
| #1009 | **0.009** | C2.5 | Must | 0 | 1 | 0.6 | 64.8 | aucun article, aucun marqueur d'irréversibilité |
| #1143 | **0.009** | C9.1 | Should | 0 | 1 | 0.6 | 64.8 | aucun article, aucun marqueur d'irréversibilité |

`Reach*` = chantiers débloqués, transitivement. `Impact*` = palier :
**3** invariant légal — un article du Code civil · 
**2** irréversibilité du modèle de données · 
**1** mécanisme de mise en œuvre · 

---

*Dérivé du Manifeste Maury (CC BY-SA 4.0). Skill `adoption` de la
Méthode Foyer, à Reach et Impact substitués faute d'usage réel.*
