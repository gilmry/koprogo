#!/usr/bin/env bash
# Gate `migrations` : une migration dotée d'un retour revient vraiment.
#
# Usage : bash harness/migrations.sh [dossier]     (défaut : backend/migrations)
#
# Dans un PostgreSQL jetable, chaque montante est jouée dans l'ordre. Si elle a
# sa `.down.sql`, on descend, on remonte, et on compare le schéma à chaque fois.
# Relever un schéma prend du temps : le travail est réparti sur plusieurs bases,
# qui jouent toutes les montantes et éprouvent chacune sa part des retours.
# La base est vide : ce gate prouve le schéma, pas ce que deviennent les lignes.
# Les montantes sans retour sont listées par `garde_versions_de_migration.rs`.
source "$(dirname "${BASH_SOURCE[0]}")/commun.sh"
cd "$RACINE"

jouer() { # dossier de migrations
  tar -C "$1" -cf - . | docker run --rm -i --memory 700m --network none \
    --tmpfs /var/lib/postgresql/data -e POSTGRES_HOST_AUTH_METHOD=trust -e PGUSER=postgres \
    -e LOTS="$(nproc)"     --entrypoint sh "$IMAGE_POSTGRES" -c '
      mkdir /m && cd /m && tar -xf - || exit 1
      docker-entrypoint.sh postgres -c fsync=off -c synchronous_commit=off \
        -c full_page_writes=off >/tmp/postgres.log 2>&1 &
      # Le serveur de préparation n écoute pas en TCP : cette attente vise le bon.
      n=0
      until pg_isready -h 127.0.0.1 -q; do
        n=$((n + 1)); [ $n -gt 300 ] && { cat /tmp/postgres.log; exit 1; }
        sleep 0.2
      done

      sql() { PGOPTIONS="-c client_min_messages=error" psql -h 127.0.0.1 -qX1 -v ON_ERROR_STOP=1 -f "$1" 2>&1 >/dev/null; }
      # Trié et sans virgule finale : une colonne recréée passe en dernier,
      # et cela ne change rien au schéma. Les commentaires non plus.
      schema() {
        pg_dump -h 127.0.0.1 -s --no-owner --no-comments >"$T/brut" || exit 1
        sed "s/--.*//; s/[[:space:]]*,\{0,1\}[[:space:]]*$//; /^$/d; /^.\(un\)\{0,1\}restrict/d" "$T/brut" | sort
      }
      echec() { echo "KO $1"; ko=$((ko + 1)); }

      lot() { # numéro du lot
        export PGDATABASE="lot$1"
        T="/tmp/lot$1"
        mkdir "$T" && psql -h 127.0.0.1 -qX -d postgres -c "CREATE DATABASE lot$1" || exit 1
        ko=0 vues=0
        for montante in $(ls | grep "\.sql$" | grep -v "\.down\.sql$" | sort); do
          retour="${montante%.sql}.down.sql"
          sien=non
          if [ -e "$retour" ]; then
            [ $((vues % LOTS)) -eq "$1" ] && sien=oui
            vues=$((vues + 1))
          fi
          [ $sien = oui ] && schema >"$T/avant"
          sql "$montante" || { echec "$montante ne monte pas"; exit 1; }
          [ $sien = oui ] || continue
          schema >"$T/monte"
          # Après un retour raté, la suite ne prouverait plus rien.
          sql "$retour" || { echec "$retour ne descend pas"; exit 1; }
          schema >"$T/descendu"
          if ! diff "$T/avant" "$T/descendu"; then echec "$retour ne rend pas le schéma d avant"; fi
          sql "$montante" || { echec "$montante ne remonte pas après son retour"; exit 1; }
          schema >"$T/remonte"
          if ! diff "$T/monte" "$T/remonte"; then echec "$montante ne redonne pas le même schéma"; fi
          echo "$montante" >>"$T/eprouvees"
        done
        [ $ko -eq 0 ]
      }

      n=0
      while [ $n -lt "$LOTS" ]; do
        (lot $n) >"/tmp/sortie$n" 2>&1 &
        eval "tache$n=$!"
        n=$((n + 1))
      done
      code=0 n=0
      while [ $n -lt "$LOTS" ]; do
        eval "wait \$tache$n" || code=1
        cat "/tmp/sortie$n"
        n=$((n + 1))
      done
      attendues="$(ls | grep -c "\.down\.sql$")"
      vues="$(cat /tmp/lot*/eprouvees 2>/dev/null | sort -u | wc -l)"
      total="$(ls | grep "\.sql$" | grep -vc "\.down\.sql$")"
      echo "$vues retours éprouvés sur $attendues, $((total - attendues)) migrations sans retour."
      # Un lot muet ou un retour orphelin ne doit pas passer pour un vert.
      [ $code -eq 0 ] && [ "$total" -gt 0 ] && [ "$vues" -eq "$attendues" ]'
}

# Le gate doit d'abord refuser trois fautes connues, sinon son vert ne vaut rien.
leurres="$(mktemp -d)"
trap 'rm -rf "$leurres"' EXIT
leurre() { # nom, montante, retour, texte attendu
  local sortie
  mkdir "$leurres/$1"
  echo "CREATE TABLE a (id int); CREATE INDEX i ON a(id);" >"$leurres/$1/1_a.sql"
  echo "$2" >"$leurres/$1/2_b.sql"
  echo "$3" >"$leurres/$1/2_b.down.sql"
  if sortie="$(jouer "$leurres/$1")" || ! grep -qF "$4" <<<"$sortie"; then
    echo "$sortie" >&2
    rouge "la faute « $1 » n'est plus vue."
  fi
}

if [[ $# -eq 0 ]]; then
  attendre=()
  leurre "index oublié" "DROP INDEX i;" "SELECT 1;" "ne rend pas le schéma" &
  attendre+=($!)
  leurre "retour en erreur" "DROP INDEX i;" "DROP TABLE absente;" "ne descend pas" &
  attendre+=($!)
  leurre "montante non rejouable" "CREATE TYPE t AS ENUM ('x'); ALTER TABLE a ADD c t;" \
    "ALTER TABLE a DROP c;" "ne remonte pas" &
  attendre+=($!)
  for tache in "${attendre[@]}"; do wait "$tache"; done
fi

jouer "${1:-backend/migrations}" || rouge "une migration ne revient pas en arrière (ci-dessus)."
