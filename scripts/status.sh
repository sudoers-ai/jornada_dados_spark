#!/usr/bin/env bash
# make status - "onde eu parei?": os servicos e o resumo de cada etapa.
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh

if ! docker info >/dev/null 2>&1; then
  echo; echo -e "  ${R}❌${F} O Docker não está respondendo. Ele está aberto? (make verificar)"; echo; exit 1
fi

echo
prontos=0; criados=0; linha=""
for s in $SERVICOS; do
  case "$(saude "$s")" in
    healthy)  prontos=$((prontos + 1)); criados=$((criados + 1)); bola="${V}●${F}" ;;
    starting) criados=$((criados + 1)); bola="${A}●${F}" ;;
    ausente)  bola="${C}○${F}" ;;
    *)        criados=$((criados + 1)); bola="${R}●${F}" ;;
  esac
  linha="$linha${linha:+   }$bola $s"
done

if [ "$criados" = 0 ]; then
  echo -e "  ${N}serviços${F}  ${C}nenhum no ar${F}"
  echo; echo -e "  Suba o ambiente com ${N}make subir${F} (o seu trabalho fica guardado entre uma aula e outra)."; echo; exit 0
fi

echo -e "  ${N}serviços${F}  $prontos de 4 prontos"
echo -e "   $linha"
if [ "$prontos" -lt 4 ]; then
  echo -e "   ${C}● verde: pronto   ● amarelo: iniciando   ● vermelho: parado   ○ não criado${F}"
  echo -e "   ${C}Parado ou não criado? Rode make subir. O motivo: make logs s=NOME${F}"
  echo; exit 0
fi
echo

no_jupyter python3 -m liga.trilha status
