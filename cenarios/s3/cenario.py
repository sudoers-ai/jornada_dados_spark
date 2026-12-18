# -*- coding: utf-8 -*-
"""s3: um distinct() embaralha o conjunto inteiro à toa. O defeito está no
chamados/s3.py. Prova: SAÍDA (resultado) e DIÁRIO (o maior shuffle)."""
import os
import shutil

import liga.comum as cm
from liga.cenarios import Recusa
from liga.conferir import ref


def abrir():
    if not os.path.isfile(cm.MANIFESTO):
        raise Recusa("os dados não estão gerados. Rode no terminal: make carregar")
    shutil.rmtree(os.path.join(cm.RAIZ, "saida", "s3_por_mes"), ignore_errors=True)


def desfazer():
    shutil.rmtree(os.path.join(cm.RAIZ, "saida", "s3_por_mes"), ignore_errors=True)


def conferir(aberto_em):
    r = []
    if not cm.existe_saida("s3_por_mes"):
        return [(False, "ainda não existe saida/s3_por_mes: rode o script (make rodar f=chamados/s3.py)")]
    t = cm.ler_saida("s3_por_mes")
    faltam = [c for c in ("mes", "eventos", "compras") if c not in cm.colunas(t)]
    if faltam:
        return [(False, "a saída precisa das colunas mes, eventos, compras (faltam: %s)" % ", ".join(faltam))]
    achado = {str(row["mes"])[:7]: row["eventos"] for row in t.to_pylist()}
    if (achado == ref()["por_mes"]
            and cm.soma(t, "eventos") == ref()["eventos"]
            and cm.soma(t, "compras") == ref()["compras"]):
        r.append((True, "o resultado continua certo: %d meses, %s compras"
                  % (len(ref()["por_mes"]), cm.milhar(ref()["compras"]))))
    else:
        r.append((False, "o resultado mudou (%s compras em %d meses): tire o passo que sobra, não a conta"
                  % (cm.milhar(cm.soma(t, "compras")), len(achado))))
    caminho = cm.ultimo_app("chamado_s3")
    if not caminho:
        r.append((False, "o diário não registra o job 'chamado_s3': rode o script com o cluster no ar"))
        return r
    maior = max((s for _n, _ent, s in cm.stages_resumo(caminho).values()), default=0)
    limite = ref()["eventos"] // 4
    if maior <= limite:
        r.append((True, "o maior embaralhamento caiu para %s registros" % cm.milhar(maior)))
    else:
        r.append((False, "o job ainda embaralha %s registros: os eventos já são únicos (id_evento), "
                  "o distinct() só custa um shuffle do conjunto inteiro" % cm.milhar(maior)))
    return r
