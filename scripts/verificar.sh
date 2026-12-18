#!/usr/bin/env bash
# make verificar - confere Docker, portas e memoria ANTES de subir.
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh
ok=1

echo
if docker info >/dev/null 2>&1; then
  echo -e "  ${V}✅${F} Docker respondendo"
else
  echo -e "  ${R}❌${F} Docker não respondeu. Abra o Docker Desktop (ou inicie o serviço) e tente de novo."; ok=0
fi
if docker compose version >/dev/null 2>&1; then
  echo -e "  ${V}✅${F} Docker Compose v2"
else
  echo -e "  ${R}❌${F} falta o Docker Compose v2 (docs/windows.md)"; ok=0
fi

# portas: cada uma precisa estar livre (ou já ser deste projeto)
for par in "PORTA_MASTER:${PORTA_MASTER:-9320}" "PORTA_JUPYTER:${PORTA_JUPYTER:-9321}" "PORTA_UI:${PORTA_UI:-9322}"; do
  nome=${par%%:*}; porta=${par##*:}
  if ss -ltn 2>/dev/null | grep -q ":${porta} "; then
    echo -e "  ${A}⚠️${F}  porta ${porta} ocupada. Troque ${N}${nome}${F} no arquivo .env e rode de novo."; ok=0
  else
    echo -e "  ${V}✅${F} porta ${porta} livre (${nome})"
  fi
done

# memoria: o cluster cabe em 8 GB, mas precisa de folga
livre=$(free -g 2>/dev/null | awk 'NR==2{print $7}')
if [ -n "$livre" ] && [ "$livre" -ge 4 ]; then
  echo -e "  ${V}✅${F} ${livre} GB de memória livre"
elif [ -n "$livre" ]; then
  echo -e "  ${A}⚠️${F}  só ${livre} GB de memória livre. Feche programas pesados: o cluster usa cerca de 4 GB."
fi

echo
if [ "$ok" = 1 ]; then
  echo -e "  ${V}Tudo certo.${F} Suba o ambiente com ${N}make subir${F}."
else
  echo -e "  ${A}Resolva os itens acima e rode ${N}make verificar${F} de novo.${F}"
fi
echo
