# previa.sh vivoNN pasta prefixo "t t t" "t t t" ... : uma folha de quadros por lista, todas ao mesmo tempo; mostra os erros de desenho
A=$(dirname "$(readlink -f "$0")"); M=$1; mkdir -p "$2"; P=$(readlink -f "$2"); X=$3; shift 3; i=0; E=()
for L in "$@"; do i=$((i+1)); E+=("$P/$X$i.err"); python3 "$A/q1.py" $M "$P/$X$i.jpg" 230 $L 2>"$P/$X$i.err" >/dev/null & done; wait
grep -hE "Error|$M.py|cen[0-9]+.py" "${E[@]}" | sort | uniq -c | head -14
