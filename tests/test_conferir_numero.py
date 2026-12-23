#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Na etapa 2 o aluno so digita o numero: quando erra, a conferencia diz que nao
bateu e nao mostra o valor esperado. Sem cluster: o diario e um duble."""
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import conferir                                     # noqa: E402

cm = conferir.cm
cm.apps_do_diario = lambda: ["um app"]
cm.ultimo_app = lambda nome: "diario"
cm.tasks_da_leitura = lambda caminho: 12
cm.arquivos_bruto = lambda: []


def conferir_com(resposta):
    conferir.resposta = lambda nome: resposta
    rel = conferir.Rel()
    conferir.etapa2(rel)
    return rel


assert not conferir_com("12").pend, "o numero certo foi reprovado"
rel = conferir_com("30")
texto = "\n".join(rel.linhas)
assert len(rel.pend) == 1, rel.pend
assert "30" in texto, "falta o que o aluno digitou:\n" + texto
assert "12" not in texto.replace("\033[91m", "").replace("\033[0m", ""), \
    "a mensagem de erro mostra o esperado:\n" + texto
print("OK etapa 2: numero errado reprova sem mostrar o esperado")
