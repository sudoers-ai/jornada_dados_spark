# -*- coding: utf-8 -*-
"""Etapa 4 - Transformações e janelas.

Para cada cliente e dia, calcule soma_eventos_7d: a soma de eventos nos
7 últimos dias do cliente (uma função de janela). Grave em /app/saida/features
as colunas id_pessoa, dia, eventos, soma_eventos_7d.

Rode com:  make job j=features        Confira: make conferir e=4
"""
from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("features").getOrCreate()

ESQUEMA = """
    id_evento BIGINT, id_pessoa BIGINT, ts TIMESTAMP, id_sessao STRING, tipo_evento STRING,
    id_produto INT, categoria STRING, dispositivo STRING, device_id STRING, geohash STRING, duracao_ms BIGINT
"""
eventos = spark.read.csv("/app/dados/bruto/eventos", header=True, schema=ESQUEMA)

# TODO: 1) atividade = eventos por (id_pessoa, dia)
#       2) janela = Window.partitionBy("id_pessoa").orderBy("dia").rowsBetween(-6, 0)
#       3) soma_eventos_7d = F.sum("eventos").over(janela)
#       4) grave em /app/saida/features

spark.stop()
