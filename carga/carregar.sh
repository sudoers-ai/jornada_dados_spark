#!/usr/bin/env bash
# Gera os dados da Liga Sudoers (determinístico, semente 42) em dados/bruto/.
# É chamado pelo "make subir" e pelo "make carregar". args=--limpar refaz do zero.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 carga/gerar_eventos.py "$@"
