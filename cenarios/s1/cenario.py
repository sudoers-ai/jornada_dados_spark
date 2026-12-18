# -*- coding: utf-8 -*-
"""s1: data skew na contagem por cliente. O defeito está no chamados/s1.py
(repartir pela chave pesada). Prova: SAÍDA (resultado) e DIÁRIO (a maior task)."""
import os
import shutil
import statistics

import liga.comum as cm
from liga.cenarios import Recusa
from liga.conferir import ref

SAIDA = os.path.join(cm.RAIZ, "saida", "s1_por_cliente")
RAZAO_MAX = 8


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
    por_stage = {}
    for sid, _dur, _ent, shf in cm.tasks_do_app(caminho):
        por_stage.setdefault(sid, []).append(shf)
    if not por_stage:
        r.append((False, "o diário não tem tasks com embaralhamento: o job rodou mesmo?"))
        return r
    sid = max(por_stage, key=lambda s: sum(por_stage[s]))
    vals = sorted(v for v in por_stage[sid] if v > 0)
    if len(vals) < 2 or vals[-1] == 0:
        r.append((True, "nenhuma task destoa no embaralhamento"))
        return r
    razao = vals[-1] / (statistics.median(vals) or 1)
    if razao <= RAZAO_MAX:
        r.append((True, "a maior task deixou de destoar: lê %.1fx a mediana (era muito mais)" % razao))
    else:
        r.append((False, "a maior task ainda lê %.1fx a mediana (%s registros): a chave pesada caiu numa task só. "
                  "Distribua-a com uma pitada de sal (salting) e junte depois" % (razao, cm.milhar(vals[-1]))))
    return r
