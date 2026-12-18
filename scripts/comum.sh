#!/usr/bin/env bash
# Cores e funcoes usadas pelo status.sh, conferir e cenario.
# Tudo aqui so LE o ambiente: nenhum container e criado, parado ou alterado.
V="\033[92m"; A="\033[93m"; R="\033[91m"; C="\033[90m"; N="\033[1m"; F="\033[0m"

[ -f .env ] && set -a && . ./.env && set +a
PORTA_JUPYTER="${PORTA_JUPYTER:-9321}"

# servico (o nome usado em "make logs s=NOME") e o container dele
SERVICOS="master worker1 worker2 jupyter"
container() { echo "jornada_dados_spark_$1"; }

# estado de um servico: healthy, starting, exited, ausente...
saude() {
  local e
  e=$(docker inspect -f '{{if .State.Health}}{{if eq .State.Status "running"}}{{.State.Health.Status}}{{else}}{{.State.Status}}{{end}}{{else}}{{.State.Status}}{{end}}' "$(container "$1")" 2>/dev/null | tr -d '[:space:]')
  echo "${e:-ausente}"
}

no_jupyter() { docker compose exec -T jupyter "$@"; }

# o ambiente esta no ar? Se nao, diz o que fazer e devolve 1.
exigir_no_ar() {
  local s criados=0 fora=""
  if ! docker info >/dev/null 2>&1; then
    echo; echo -e "  ${R}❌${F} O Docker não está respondendo. Ele está aberto? (make verificar)"; echo; return 1
  fi
  for s in $SERVICOS; do
    [ "$(saude "$s")" != ausente ] && criados=$((criados + 1))
  done
  if [ "$criados" = 0 ]; then
    echo; echo -e "  ${R}❌${F} Nenhum serviço no ar. Suba o ambiente com ${N}make subir${F} e confira de novo."; echo; return 1
  fi
  for s in $SERVICOS; do
    case "$(saude "$s")" in healthy|starting) ;; *) fora="$fora $s" ;; esac
  done
  if [ -n "$fora" ]; then
    echo; echo -e "  ${R}❌${F} Fora do ar:$fora. Rode ${N}make subir${F} (e veja o estado com: make status)"; echo; return 1
  fi
  bash scripts/esperar.sh || return 1
}
