# -*- coding: utf-8 -*-
"""s1: data skew na contagem por cliente. O defeito está no chamados/s1.py
(repartir pela chave pesada). Prova: SAÍDA (resultado) e DIÁRIO (a maior task)."""
import os
import shutil

import liga.comum as cm
from liga.cenarios import Recusa
from liga.conferir import ref

SAIDA = os.path.join(cm.RAIZ, "saida", "s1_por_cliente")


def abrir():
    if not os.path.isfile(cm.MANIFESTO):
        raise Recusa("os dados não estão gerados. Rode no terminal: make carregar")
    shutil.rmtree(SAIDA, ignore_errors=True)


def desfazer():
    shutil.rmtree(SAIDA, ignore_errors=True)


def conferir(aberto_em):
    r = []
    if not cm.existe_saida("s1_por_cliente"):
        return [(False, "ainda não existe saida/s1_por_cliente: rode o script (make rodar f=chamados/s1.py)")]
    t = cm.ler_saida("s1_por_cliente")
    if "eventos" not in cm.colunas(t):
        return [(False, "a saída precisa das colunas id_pessoa, eventos")]
    linha = {row["id_pessoa"]: row["eventos"] for row in t.to_pylist()}
    pid, pev = ref()["parceiro_id"], ref()["parceiro_eventos"]
    if cm.soma(t, "eventos") == ref()["eventos"] and linha.get(pid) == pev:
        r.append((True, "o resultado continua certo: %s eventos no total, o parceiro (%d) com %s"
                  % (cm.milhar(ref()["eventos"]), pid, cm.milhar(pev))))
    else:
        r.append((False, "o resultado mudou (%s eventos no total, parceiro=%s): divida a chave, não mude a conta"
                  % (cm.milhar(cm.soma(t, "eventos")), cm.milhar(linha.get(pid) or 0))))
    caminho = cm.ultimo_app("chamado_s1")
    if not caminho:
        r.append((False, "o diário não registra o job 'chamado_s1': rode o script com o cluster no ar"))
        return r
    shuffles = [shf for _sid, _dur, _ent, shf in cm.tasks_do_app(caminho) if shf]
    if not shuffles:
        r.append((False, "o diário não tem tasks com embaralhamento: o job rodou mesmo?"))
        return r
    maior = max(shuffles)
    # Com skew, uma task carrega o parceiro inteiro (e mais); com salting, nenhuma
    # task sozinha chega perto do volume do parceiro.
    limite = ref()["parceiro_eventos"]
    if maior <= limite:
        r.append((True, "a maior task deixou de destoar: carrega %s registros (a chave pesada se dividiu)"
                  % cm.milhar(maior)))
    else:
        r.append((False, "a maior task ainda carrega %s registros sozinha (o parceiro todo numa partição só): "
                  "distribua a chave com uma pitada de sal (salting) e junte depois" % cm.milhar(maior)))
    return r
