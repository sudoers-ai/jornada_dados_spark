# -*- coding: utf-8 -*-
"""
Onde eu parei? Fiz certo?

    python -m liga.trilha status        -> make status / make progresso
    python -m liga.trilha conferir N    -> make conferir e=N   (N de 0 a 8)

Os dois olham o ESTADO (as saídas dos seus jobs, o diário e as suas respostas),
e nunca mexem no seu trabalho.
"""
import os
import sys

from liga.comum import A, C, F, N, R, V, MANIFESTO, RAIZ
from liga.conferir import conferiu, examinar
from liga.etapas import DE_RESPOSTA, NOME, ULTIMA, roteiro

PORTA_JUPYTER = os.getenv("PORTA_JUPYTER") or "9321"


def dados_prontos():
    return os.path.isfile(MANIFESTO)


# --------------------------------------------------------- make conferir e=N
def cmd_conferir(n):
    print()
    print("%sConferindo a etapa %d - %s%s  (%s)" % (N, n, NOME.get(n, "?"), F, roteiro(n)))
    print()
    if n == 0:
        return _conferir_ambiente()
    linhas, pend = examinar(n)
    print("\n".join(linhas))
    print()
    seguinte = roteiro(n + 1) if n < ULTIMA else "desafios: make cenarios"
    if pend:
        print("%s%d item(ns) a corrigir.%s O texto de cada ❌ diz como resolver. Roteiro: %s"
              % (R, len(pend), F, roteiro(n)))
        print()
        return 1
    print("%s✅ Etapa %d conferida.%s Roteiro seguinte: %s" % (V, n, F, seguinte))
    print()
    return 0


def _conferir_ambiente():
    if dados_prontos():
        print("  %s✅%s os dados da Liga Sudoers estão gerados (dados/bruto/)" % (V, F))
        print("  %s✅%s o cluster responde (você está rodando dentro dele)" % (V, F))
        print()
        print("%s✅ Etapa 0 conferida.%s Comece a etapa 1: %s" % (V, F, roteiro(1)))
        print()
        return 0
    print("  %s❌%s os dados ainda não foram gerados. Rode: make carregar" % (R, F))
    print()
    return 1


# ------------------------------------------------------------- make status
def _marca(feito):
    return "%s✅%s" % (V, F) if feito else "%s⬜%s" % (C, F)


def cmd_status():
    print()
    if not dados_prontos():
        print("  %s0 ambiente%s  %s os dados ainda não foram gerados" % (N, F, _marca(False)))
        print()
        print("  %s➡️  Rode make carregar e, depois, make status.%s" % (N, F))
        print()
        return 0
    print("  %s0 ambiente%s            %s dados gerados, cluster no ar" % (N, F, _marca(True)))

    feito = {}
    for n in range(1, ULTIMA + 1):
        feito[n] = conferiu(n)
        tipo = "resposta" if n in DE_RESPOSTA else "job"
        print("  %s%d %-22s%s %s %s" % (N, n, NOME[n][:22], F, _marca(feito[n]),
              C + "(" + tipo + ")" + F))
    print()
    proxima = next((n for n in range(1, ULTIMA + 1) if not feito[n]), None)
    if proxima is None:
        print("  %s🏁 Trilha concluída!%s Agora os chamados do dia a dia: make cenarios" % (V, F))
    else:
        print("  %s➡️  Continue na etapa %d - %s%s" % (N, proxima, NOME[proxima], F))
        print("     roteiro:  %s" % roteiro(proxima))
    print("  %sO detalhe de uma etapa, item por item: make conferir e=N   (de 0 a %d)%s" % (C, ULTIMA, F))
    print()
    return 0


def main():
    args = sys.argv[1:]
    if args[:1] == ["status"]:
        return cmd_status()
    if args[:1] == ["conferir"] and len(args) >= 2 and args[1].isdigit() and int(args[1]) <= ULTIMA:
        return cmd_conferir(int(args[1]))
    print("uso: python -m liga.trilha status | conferir N   (N de 0 a %d)" % ULTIMA)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
