# -*- coding: utf-8 -*-
"""p1: a junção virou sort-merge e embaralha os eventos. O defeito está no
chamados/p1.py (desligou o broadcast). A prova lê a SAÍDA e o DIÁRIO."""
import os
import shutil

import liga.comum as cm
from liga.cenarios import Recusa
from liga.conferir import ref

SAIDA = os.path.join(cm.RAIZ, "saida", "p1_por_uf")
DIM = os.path.join(cm.RAIZ, "dados", "dim", "pessoas.csv")


def abrir():
    if not os.path.isfile(cm.MANIFESTO):
        raise Recusa("os dados não estão gerados. Rode no terminal: make carregar")
    if not os.path.isfile(DIM):
        raise Recusa("falta a dimensão dados/dim/pessoas.csv. Rode: make carregar")
    shutil.rmtree(SAIDA, ignore_errors=True)


def desfazer():
    shutil.rmtree(SAIDA, ignore_errors=True)


def conferir(aberto_em):
    r = []
    if not cm.existe_saida("p1_por_uf"):
        return [(False, "ainda não existe saida/p1_por_uf: rode o script (make rodar f=chamados/p1.py)")]
    t = cm.ler_saida("p1_por_uf")
    achado = {row["uf"]: row["eventos"] for row in t.to_pylist()}
    esperado = ref()["por_uf"]
    if achado == esperado and cm.soma(t, "eventos") == ref()["eventos"]:
        r.append((True, "o resultado continua certo: "
                  + ", ".join("%s=%s" % (k, cm.milhar(v)) for k, v in sorted(esperado.items()))))
    else:
        r.append((False, "o resultado mudou (deu %s): mexa só na ESTRATÉGIA da junção, não na conta" % achado))
    caminho = cm.ultimo_app("chamado_p1")
    if not caminho:
        r.append((False, "o diário não registra o job 'chamado_p1': rode o script com o cluster no ar"))
        return r
    maior = max((s for _, _, s in cm.stages_resumo(caminho).values()), default=0)
    limite = ref()["eventos"] // 4
    if maior <= limite:
        r.append((True, "a junção não embaralha mais os eventos (maior shuffle: %s registros)" % cm.milhar(maior)))
    else:
        r.append((False, "a junção ainda embaralha %s registros: a dimensão é pequena, mande-a por "
                  "broadcast (F.broadcast) em vez de embaralhar os eventos" % cm.milhar(maior)))
    return r
