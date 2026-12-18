# -*- coding: utf-8 -*-
"""s2: coalesce(1) cedo demais mata o paralelismo. O defeito está no
chamados/s2.py. Prova: SAÍDA (resultado e poucos arquivos) e DIÁRIO (as tasks da leitura)."""
import os
import shutil

import liga.comum as cm
from liga.cenarios import Recusa
from liga.conferir import ref


def abrir():
    if not os.path.isfile(cm.MANIFESTO):
        raise Recusa("os dados não estão gerados. Rode no terminal: make carregar")
    shutil.rmtree(os.path.join(cm.RAIZ, "saida", "s2_por_dia"), ignore_errors=True)


def desfazer():
    shutil.rmtree(os.path.join(cm.RAIZ, "saida", "s2_por_dia"), ignore_errors=True)


def conferir(aberto_em):
    r = []
    if not cm.existe_saida("s2_por_dia"):
        return [(False, "ainda não existe saida/s2_por_dia: rode o script (make rodar f=chamados/s2.py)")]
    t = cm.ler_saida("s2_por_dia")
    if cm.linhas(t) == ref()["dias"] and cm.soma(t, "eventos") == ref()["eventos"]:
        r.append((True, "o resultado continua certo: %d dias, %s eventos" % (ref()["dias"], cm.milhar(ref()["eventos"]))))
    else:
        r.append((False, "o resultado mudou (%d linhas, %s eventos): mexa só em ONDE juntar as partições"
                  % (cm.linhas(t), cm.milhar(cm.soma(t, "eventos")))))
    n = len(cm.arquivos_parquet("s2_por_dia"))
    if n <= 4:
        r.append((True, "a saída tem %d arquivo(s): continua enxuta" % n))
    else:
        r.append((False, "a saída tem %d arquivos: junte as partições (coalesce) na hora de GRAVAR" % n))
    caminho = cm.ultimo_app("chamado_s2")
    if not caminho:
        r.append((False, "o diário não registra o job 'chamado_s2': rode o script com o cluster no ar"))
        return r
    stages = cm.stages_resumo(caminho)
    leitura = max(stages.values(), key=lambda v: v[1], default=(0, 0, 0))
    tasks_leitura = leitura[0]
    if tasks_leitura >= 2:
        r.append((True, "a leitura voltou a se dividir: %d tasks no stage mais pesado" % tasks_leitura))
    else:
        r.append((False, "o cálculo rodou em %d task (uma CPU só): não junte as partições ANTES do cálculo; "
                  "deixe o coalesce para a hora de gravar" % tasks_leitura))
    return r
