# -*- coding: utf-8 -*-
"""
Roda a trilha inteira pelo GABARITO, em ordem, e confere cada etapa.
Ferramenta de quem mantém o repositório (precisa do cluster no ar):

    make testar-trilha

Para cada etapa: roda o job pronto (ou grava a resposta) e confere. Falha se
alguma etapa não fica verde.
"""
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import gabarito                        # noqa: E402
from liga.comum import R, V, F                   # noqa: E402
from liga.conferir import examinar               # noqa: E402
from liga.etapas import ULTIMA                    # noqa: E402


def main():
    erros = []
    for n in range(1, ULTIMA + 1):
        print("\n=== etapa %d ===" % n)
        if gabarito.gabarito(n) != 0:
            erros.append("etapa %d: o gabarito não rodou" % n)
            continue
        linhas, pend = examinar(n)
        print("\n".join(linhas))
        if pend:
            erros.append("etapa %d: %s" % (n, pend[0]))
    print()
    if erros:
        for e in erros:
            print("%s❌%s %s" % (R, F, e))
        print("%s❌ %d etapa(s) falharam.%s" % (R, len(erros), F))
        return 1
    print("%s✅ Trilha inteira verde pelo gabarito (%d etapas).%s" % (V, ULTIMA, F))
    return 0


if __name__ == "__main__":
    sys.exit(main())
