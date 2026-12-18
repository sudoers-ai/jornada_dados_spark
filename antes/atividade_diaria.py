# -*- coding: utf-8 -*-
"""
O job noturno do antifraude, como ele sempre foi: um processo, em pandas.

Para cada cliente e dia: quantos eventos, quantas sessoes, quantos aparelhos,
quanto tempo e quantas compras. O modelo de fraude usa essas colunas.

    make antes dias=7     so a primeira semana
    make antes            os 180 dias
"""
import glob
import os
import resource
import sys

import pandas as pd


def memoria():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024 / 1024


arquivos = sorted(glob.glob("dados/bruto/eventos/*.csv"))
if len(sys.argv) > 1:
    arquivos = arquivos[:int(sys.argv[1])]

partes = []
for i, arquivo in enumerate(arquivos, 1):
    partes.append(pd.read_csv(arquivo, parse_dates=["ts"]))
    if i % 15 == 0 or i == len(arquivos):
        print("  %3d dias lidos · até %s · %.2f GB de memória"
              % (i, os.path.basename(arquivo)[:10], memoria()), flush=True)

eventos = pd.concat(partes, ignore_index=True)
print("  %d eventos na memória · calculando..." % len(eventos), flush=True)
eventos["dia"] = eventos["ts"].dt.date
eventos["compra"] = eventos["tipo_evento"] == "compra"

atividade = eventos.groupby(["id_pessoa", "dia"], as_index=False).agg(
    eventos=("id_evento", "size"),
    sessoes=("id_sessao", "nunique"),
    aparelhos=("device_id", "nunique"),
    duracao_ms=("duracao_ms", "sum"),
    compras=("compra", "sum"),
)
os.makedirs("saida/antes", exist_ok=True)
atividade.to_parquet("saida/antes/atividade_diaria.parquet", index=False)
print("  ✅ %d linhas em saida/antes · %.2f GB de memória no pico" % (len(atividade), memoria()))
