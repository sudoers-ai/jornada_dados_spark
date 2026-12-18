# -*- coding: utf-8 -*-
"""p3: o job relê o CSV porque não guarda o resultado intermediário. O defeito
está no chamados/p3.py. Prova: SAÍDA e DIÁRIO."""
import os
import shutil

import liga.comum as cm
from liga.cenarios import Recusa
from liga.conferir import ref

SAIDA = os.path.join(cm.RAIZ, "saida", "p3_atividade")


def abrir():
    if not os.path.isfile(cm.MANIFESTO):
        raise Recusa("os dados não estão gerados. Rode no terminal: make carregar")
    shutil.rmtree(SAIDA, ignore_errors=True)


def desfazer():
    shutil.rmtree(SAIDA, ignore_errors=True)


def conferir(aberto_em):
    r = []
    if not cm.existe_saida("p3_atividade"):
        return [(False, "ainda não existe saida/p3_atividade: rode o script (make rodar f=chamados/p3.py)")]
    t = cm.ler_saida("p3_atividade")
    faltam = [c for c in ("id_pessoa", "dia", "eventos", "compras") if c not in cm.colunas(t)]
    if faltam:
        r.append((False, "a saída precisa das colunas id_pessoa, dia, eventos, compras (faltam: %s)"
                  % ", ".join(faltam)))
        return r
    if (cm.linhas(t) == ref()["linhas_atividade"]
            and cm.soma(t, "eventos") == ref()["eventos"]
            and cm.soma(t, "compras") == ref()["compras"]):
        r.append((True, "o resultado continua certo: %s linhas, %s eventos, %s compras"
                  % (cm.milhar(ref()["linhas_atividade"]), cm.milhar(ref()["eventos"]), cm.milhar(ref()["compras"]))))
    else:
        r.append((False, "o resultado mudou (%s linhas, %s eventos): resolva só COMO o job lê, não a conta"
                  % (cm.milhar(cm.linhas(t)), cm.milhar(cm.soma(t, "eventos")))))
    caminho = cm.ultimo_app("chamado_p3")
    if not caminho:
        r.append((False, "o diário não registra o job 'chamado_p3': rode o script com o cluster no ar"))
        return r
    lidos = sum(ent for _n, ent, _s in cm.stages_resumo(caminho).values())
    limite = ref()["eventos"] * 3 // 2
    if lidos <= limite:
        r.append((True, "o job leu o CSV uma vez só: %s registros" % cm.milhar(lidos)))
    else:
        r.append((False, "o job leu %s registros (o CSV foi lido mais de uma vez): guarde o resultado "
                  "intermediário (cache/persist) antes de usá-lo duas vezes" % cm.milhar(lidos)))
    return r
