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


def so_reprova():
    """Prova publica: sem nenhum job feito, cada etapa (1 a %d) tem de REPROVAR.
    Nao roda Spark - so confere o estado vazio. Nao imprime numero nem saida.""" % ULTIMA
    erros = []
    for n in range(1, ULTIMA + 1):
        _, pend = examinar(n)
        if pend:
            print("  %s✅%s etapa %d reprova sem nada feito" % (V, F, n))
        else:
            erros.append("etapa %d: passou sem nada feito" % n)
            print("  %s❌%s etapa %d passou sem nada feito" % (R, F, n))
    print()
    if erros:
        print("%s❌ %d etapa(s) nao reprovaram vazias.%s" % (R, len(erros), F))
        return 1
    print("%s✅ As %d etapas reprovam sem nada feito.%s" % (V, ULTIMA, F))
    return 0


def main():
    if "--so-reprova" in sys.argv:
        return so_reprova()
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
