# uso: bash subir.sh TICKET archivo...   (sube al staging de jugamos.us y compara la huella)
T="$1"; shift; for f in "$@"; do
r=$(curl -sS -X POST --data-binary @"$f" -H "Content-Type: text/plain; charset=utf-8" "https://jugamos.us/wp-json/claude/v1/staging?ticket=$T&name=$f"); s=$(sha256sum "$f"|cut -d' ' -f1); case "$r" in *$s*) echo "ok $f";; *) echo "MAL $f ${r:0:200}";; esac; done
