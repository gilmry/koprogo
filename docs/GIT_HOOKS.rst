Hooks Git de KoproGo
====================

Deux hooks, versionnés dans ``harness/hooks/``. ``.git/hooks/`` n'en porte
qu'un renvoi : chaque arbre de travail joue ceux de sa branche.

Il faut bash, git et Docker. Aucune pile de développement n'a besoin de tourner.

Installer
---------

.. code-block:: bash

   make install-hooks

``make setup`` le fait aussi. La commande fonctionne depuis un worktree, et une
seule installation vaut pour tous les worktrees du dépôt.

Pre-commit
----------

Reformate les fichiers indexés avec ``rustfmt`` et ``prettier``.

* Seuls les fichiers que vous avez indexés entrent dans le commit. Un fichier
  non suivi, un lien ou une modification non indexée reste dehors.
* Un fichier indexé en partie (``git add -p``) est reformaté dans le commit. Le
  brouillon reste tel quel dans votre arbre.
* Un fichier que le formateur ne sait pas lire arrête le commit.

Le lint n'est pas joué ici, il l'est au push.

Pre-push
--------

Joue ``harness/ci.sh`` sur **le commit poussé**, extrait dans un arbre réservé
sous le dossier git. Les gates sont décrits dans ``AGENTS.md``.

* Vos modifications en cours et les autres branches n'y entrent pas.
* Un commit déjà présent sur le distant n'est pas rejoué, une suppression non
  plus.
* Un commit vérifié depuis moins d'un jour n'est pas rejoué : après une coupure,
  relancez simplement ``git push``. Un commit retouché ou rebasé l'est.
* Deux push en même temps se suivent : une seule compilation à la fois.

Vérifier avant de pousser :

.. code-block:: bash

   bash harness/verifier-commit.sh HEAD

Quand un hook est rouge
-----------------------

Le hook nomme le gate en cause et la commande qui le rejoue seul, par exemple
``bash harness/lint.sh``. Corrigez la cause, puis recommencez. Contourner un
hook est interdit dans ce dépôt.

Sur une petite machine, bornez la compilation : ``HARNESS_MEM=4g
HARNESS_JOBS=1 git push``.

Modifier un hook
----------------

Modifiez ``harness/hooks/``, puis jouez son témoin, qui fait de vrais commits et
de vrais push dans un dépôt jetable :

.. code-block:: bash

   bash harness/hooks/hooks.test.sh
