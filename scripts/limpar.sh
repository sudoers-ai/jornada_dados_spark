#!/usr/bin/env bash
# make limpar - para os containers DESTE projeto e APAGA os dados gerados.
set -uo pipefail
cd "$(dirname "$0")/.."
V="\033[92m"; R="\033[91m"; N="\033[1m"; F="\033[0m"

echo
echo -e "${N}Vai ser APAGADO (sem volta):${F}"
echo "  containers  do cluster Spark (master, workers, jupyter)"
echo "  pasta       dados/   (os CSV gerados; o gerador refaz, é determinístico)"
echo "  pasta       saida/   e diario/   (as saídas e o diário dos jobs)"
echo
echo "  Os seus jobs em jobs/ e as suas respostas continuam na pasta."
echo "  Só quer encerrar? Use make derruba: ele mantém os dados."
echo

if [ "${SIM:-}" != "1" ]; then
  read -r -p "  Para confirmar, digite APAGAR: " resposta
  [ "$resposta" != "APAGAR" ] && { echo "  Nada foi apagado."; echo; exit 0; }
fi
docker compose --profile antes --profile historico down 2>/dev/null
rm -rf dados saida diario spark-warehouse
echo; echo -e "  ${V}✅${F} ambiente apagado. Para recomeçar: make subir"; echo
