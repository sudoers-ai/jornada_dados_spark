# -*- coding: utf-8 -*-
"""j3: o relatório conta todo evento no lugar de só as compras.
O defeito está no chamados/j3.py."""
import os
import shutil

import liga.comum as cm
from liga.cenarios import Recusa
from liga.conferir import ref

SAIDA = os.path.join(cm.RAIZ, "saida", "j3_compras_categoria")


def abrir():
    if not os.path.isfile(cm.MANIFESTO):
        raise Recusa("os dados não estão gerados. Rode no terminal: make carregar")
    shutil.rmtree(SAIDA, ignore_errors=True)


def desfazer():
    shutil.rmtree(SAIDA, ignore_errors=True)


def conferir(aberto_em):
    if not cm.existe_saida("j3_compras_categoria"):
        return [(False, "ainda não existe saida/j3_compras_categoria: rode o script (make rodar f=chamados/j3.py)")]
    t = cm.ler_saida("j3_compras_categoria")
    if "compras" not in cm.colunas(t):
        return [(False, "a saída precisa de uma coluna chamada compras")]
    total = cm.soma(t, "compras")
    if total == ref()["compras"]:
        return [(True, "o total de compras fecha: %s (e não os %s eventos)"
                 % (cm.milhar(total), cm.milhar(ref()["eventos"])))]
    if total == ref()["eventos"]:
        return [(False, "você contou os %s eventos, não as compras: filtre tipo_evento == 'compra'"
                 % cm.milhar(total))]
    return [(False, "o total de compras deu %s e ainda não bate com o total de compras dos dados" % cm.milhar(total))]
