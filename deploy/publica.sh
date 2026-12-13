#!/usr/bin/env bash
# Publica la web del curs (build/web) en el servidor, en una versió nova amb data i commit,
# i canvia l'enllaç «current» a eixa versió. Les versions anteriors es conserven per a tornar arrere.
#
# Ús:
#   CURS_SSH=usuari@servidor CURS_DIR=/ruta/del/curs [CURS_PORT=22] deploy/publica.sh
#   deploy/publica.sh --rollback    torna a la versió anterior
#
# El servidor web ha de servir CURS_DIR/current/ en /curs/ (vegeu deploy/README.md).
set -euo pipefail
cd "$(dirname "$0")/.."

: "${CURS_SSH:?Falta CURS_SSH (usuari@servidor)}"
: "${CURS_DIR:?Falta CURS_DIR (directori del curs en el servidor)}"
PORT="${CURS_PORT:-22}"
SSH=(ssh -p "$PORT" -o ConnectTimeout=15 "$CURS_SSH")
CONSERVA=5

if [[ "${1:-}" == "--rollback" ]]; then
  "${SSH[@]}" "set -e; cd '$CURS_DIR/releases'; act=\$(basename \"\$(readlink -f '$CURS_DIR/current')\");
    ant=\$(ls -1 | sort | grep -B1 -x \"\$act\" | head -1);
    [ -n \"\$ant\" ] && [ \"\$ant\" != \"\$act\" ] || { echo 'No hi ha cap versió anterior'; exit 1; };
    ln -sfn \"releases/\$ant\" '$CURS_DIR/current.tmp' && mv -Tf '$CURS_DIR/current.tmp' '$CURS_DIR/current'; echo \"Ara: \$ant\""
  exit 0
fi

if [[ -n "$(git status --porcelain -- contenido imatges web build.py)" ]]; then
  echo "Hi ha canvis sense confirmar en contenido/, imatges/, web/ o build.py: fes commit abans de publicar." >&2
  exit 1
fi

python3 build.py
VER="$(date +%Y%m%d-%H%M%S)-$(git rev-parse --short HEAD)"
echo "Publicant la versió $VER…"
"${SSH[@]}" "mkdir -p '$CURS_DIR/releases/$VER'"
rsync -rlt --chmod=Du=rwx,Dgo=rx,Fu=rw,Fgo=r --exclude='.*' -e "ssh -p $PORT" build/web/ "$CURS_SSH:$CURS_DIR/releases/$VER/"
"${SSH[@]}" "set -e; cd '$CURS_DIR'; test -f 'releases/$VER/index.html';
  ln -sfn 'releases/$VER' current.tmp && mv -Tf current.tmp current;
  ls -1d releases/*/ | sort | head -n -$CONSERVA | xargs -r rm -rf; echo \"current -> \$(readlink current)\""

URL="${CURS_URL:-https://eduhoot.edutictac.es/curs/}"
for p in "" va/index.html es/m1.html imatges/m0-portada.png; do
  printf '%s %s\n' "$(curl -s -o /dev/null -w '%{http_code}' "$URL$p")" "$URL$p"
done
