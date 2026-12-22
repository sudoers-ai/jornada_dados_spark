# -*- coding: utf-8 -*-
"""p2: a consulta de agosto varre o histórico inteiro. O defeito está no
chamados/p2.py (filtra fora da coluna de partição). Prova: SAÍDA e DIÁRIO."""
import os
import shutil

import liga.comum as cm
from liga.cenarios import Recusa
from liga.conferir import ref, travou

SAIDA = os.path.join(cm.RAIZ, "saida", "p2_agosto")
PARQUET = os.path.join(cm.RAIZ, "dados", "parquet", "eventos")
MES = "2026-08"


def abrir():
    if not os.path.isdir(PARQUET):
        raise Recusa("falta o Parquet particionado (dados/parquet/eventos). "
                     "Faça a etapa 3 antes.\n" + "\n".join(travou(3)))
    shutil.rmtree(SAIDA, ignore_errors=True)


def desfazer():
    shutil.rmtree(SAIDA, ignore_errors=True)


def conferir(aberto_em):
    r = []
    if not cm.existe_saida("p2_agosto"):
        return [(False, "ainda não existe saida/p2_agosto: rode o script (make rodar f=chamados/p2.py)")]
    t = cm.ler_saida("p2_agosto")
    achado = {str(row["mes"])[:7]: row["eventos"] for row in t.to_pylist()}
    esperado = {MES: ref()["por_mes"][MES]}
    if achado == esperado:
        r.append((True, "o total de agosto está certo: %s eventos" % cm.milhar(esperado[MES])))
    else:
        r.append((False, "o resultado deveria ser só agosto (%s eventos), e deu %s"
                  % (cm.milhar(esperado[MES]), achado)))
    caminho = cm.ultimo_app("chamado_p2")
    if not caminho:
        r.append((False, "o diário não registra o job 'chamado_p2': rode o script com o cluster no ar"))
        return r
    lidos = sum(ent for _n, ent, _s in cm.stages_resumo(caminho).values())
    limite = ref()["eventos"] // 2
    if lidos <= limite:
        r.append((True, "o job leu só o que precisa: %s registros (não os %s do histórico)"
                  % (cm.milhar(lidos), cm.milhar(ref()["eventos"]))))
    else:
        r.append((False, "o job leu %s registros (quase o histórico inteiro): filtre pela coluna de "
                  "partição 'dia' para o Spark podar os meses que não interessam" % cm.milhar(lidos)))
    return r
