# -*- coding: utf-8 -*-
"""
make refazer  e=N   apaga a sua saída da etapa N para refazer do zero.
"""
import os
import shutil
import sys

from liga.comum import F, V, RAIZ
from liga.etapas import DE_RESPOSTA, JOB


def refazer(n):
    job = JOB.get(n)
    alvos = []
    if job:
        alvos.append(os.path.join(RAIZ, "saida", job))
    if n == 3:
        alvos.append(os.path.join(RAIZ, "dados", "parquet", "eventos"))
    if n in DE_RESPOSTA:
        print("  A etapa %d é de resposta escrita: edite respostas/ e confira de novo." % n)
        return 0
    for alvo in alvos:
        shutil.rmtree(alvo, ignore_errors=True)
    print("  %s✅%s saída da etapa %d apagada. Refaça com: make job." % (V, F, n))
    return 0


def main(argv):
    if len(argv) == 1:
        return refazer(int(argv[0]))
    print("uso: python -m liga.refazer N")
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
