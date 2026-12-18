# -*- coding: utf-8 -*-
"""j1: o job grava mil arquivos pequenos. O defeito está no chamados/j1.py."""
import os
import shutil

import liga.comum as cm
from liga.cenarios import Recusa
from liga.conferir import ref

SAIDA = os.path.join(cm.RAIZ, "saida", "j1_por_dia")


def abrir():
    if not os.path.isfile(cm.MANIFESTO):
        raise Recusa("os dados não estão gerados. Rode no terminal: make carregar")
    shutil.rmtree(SAIDA, ignore_errors=True)


def desfazer():
    shutil.rmtree(SAIDA, ignore_errors=True)


def conferir(aberto_em):
    r = []
    if not cm.existe_saida("j1_por_dia"):
        return [(False, "ainda não existe saida/j1_por_dia: rode o script (make rodar f=chamados/j1.py)")]
    t = cm.ler_saida("j1_por_dia")
    if cm.linhas(t) == ref()["dias"] and cm.soma(t, "eventos") == ref()["eventos"]:
        r.append((True, "a conta continua certa: %d dias, %s eventos" % (ref()["dias"], cm.milhar(ref()["eventos"]))))
    else:
        r.append((False, "a conta mudou (%d linhas, %s eventos): mexa só em COMO gravar, não na agregação"
                  % (cm.linhas(t), cm.milhar(cm.soma(t, "eventos")))))
    n = len(cm.arquivos_parquet("j1_por_dia"))
    if n <= 4:
        r.append((True, "a saída tem %d arquivo(s) Parquet: resolvido" % n))
    else:
        r.append((False, "a saída ainda tem %d arquivos Parquet: junte as partições antes de gravar (coalesce)" % n))
    return r
