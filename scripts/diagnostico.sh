#!/usr/bin/env bash
# make diagnostico - junta o que o instrutor precisa para te ajudar.
set -uo pipefail
cd "$(dirname "$0")/.."
echo "===== docker compose ps ====="; docker compose ps 2>&1 || true
echo; echo "===== versões ====="; docker --version 2>&1; docker compose version 2>&1
echo; echo "===== .env ====="; [ -f .env ] && cat .env || echo "(sem .env)"
echo; echo "===== dados gerados ====="; ls -la dados/bruto 2>/dev/null | head; [ -f dados/bruto/manifesto.json ] && echo "manifesto OK" || echo "(sem manifesto)"
echo; echo "===== saídas ====="; ls -la saida 2>/dev/null | head -20
echo; echo "===== últimas linhas dos logs ====="
for c in jornada_dados_spark_master jornada_dados_spark_worker1 jornada_dados_spark_worker2 jornada_dados_spark_jupyter; do
  echo "--- $c ---"; docker logs --tail 15 "$c" 2>&1 || true
done
