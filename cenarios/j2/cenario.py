# -*- coding: utf-8 -*-
"""j2: a junção dobra eventos. O defeito é uma dimensão com ids repetidos,
criada pelo cenário em dados/chamados/j2_pessoas.csv."""
import csv
import os
import shutil

import liga.comum as cm
from liga.cenarios import Recusa
from liga.conferir import ref

SAIDA = os.path.join(cm.RAIZ, "saida", "j2_por_uf")
DIM_BOA = os.path.join(cm.RAIZ, "dados", "dim", "pessoas.csv")
DIM_RUIM = os.path.join(cm.RAIZ, "dados", "chamados", "j2_pessoas.csv")


def abrir():
    if not os.path.isfile(DIM_BOA):
        raise Recusa("os dados não estão gerados. Rode no terminal: make carregar")
    os.makedirs(os.path.dirname(DIM_RUIM), exist_ok=True)
    # a dimensão "do BI": igual à boa, mas com os clientes do RJ repetidos
    with open(DIM_BOA, encoding="utf-8") as fh:
        linhas = list(csv.reader(fh))
    cabec, corpo = linhas[0], linhas[1:]
    with open(DIM_RUIM, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(cabec)
        for lin in corpo:
            w.writerow(lin)
            if len(lin) > 1 and lin[1] == "RJ":   # id repetido para o RJ
                w.writerow(lin)
    shutil.rmtree(SAIDA, ignore_errors=True)


def desfazer():
    shutil.rmtree(SAIDA, ignore_errors=True)
    try:
        os.remove(DIM_RUIM)
    except OSError:
        pass


def conferir(aberto_em):
    if not os.path.isfile(DIM_RUIM):
        raise Recusa("a dimensão do chamado sumiu: abra de novo (make cenario c=j2)")
    if not cm.existe_saida("j2_por_uf"):
        return [(False, "ainda não existe saida/j2_por_uf: rode o script (make rodar f=chamados/j2.py)")]
    t = cm.ler_saida("j2_por_uf")
    achado = {row["uf"]: row["eventos"] for row in t.to_pylist()}
    esperado = ref()["por_uf"]
    total = cm.soma(t, "eventos")
    r = []
    if total == ref()["eventos"]:
        r.append((True, "o total fecha com o de eventos: %s" % cm.milhar(total)))
    else:
        r.append((False, "o total deu %s, e o de eventos é %s: a junção ainda está dobrando linhas"
                  % (cm.milhar(total), cm.milhar(ref()["eventos"]))))
    if achado == esperado:
        r.append((True, "cada UF bate: " + ", ".join("%s=%s" % (k, cm.milhar(v)) for k, v in sorted(esperado.items()))))
    else:
        r.append((False, "as UFs ainda não batem (deu %s)" % achado))
    return r
