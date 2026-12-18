# -*- coding: utf-8 -*-
"""Etapa 7 - O cliente que trava o job.

Eventos por cliente, em /app/saida/por_cliente (colunas id_pessoa, eventos).
Um cliente tem eventos demais e trava uma task (data skew). Faça o job terminar
com o resultado certo (pense em agregar em dois passos, com "sal").

Rode com:  make job j=por_cliente      Confira: make conferir e=7
"""
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("por_cliente").getOrCreate()

ESQUEMA = """
    id_evento BIGINT, id_pessoa BIGINT, ts TIMESTAMP, id_sessao STRING, tipo_evento STRING,
    id_produto INT, categoria STRING, dispositivo STRING, device_id STRING, geohash STRING, duracao_ms BIGINT
"""
eventos = spark.read.csv("/app/dados/bruto/eventos", header=True, schema=ESQUEMA)

# TODO: conte os eventos por id_pessoa e grave em /app/saida/por_cliente.
#       Cuidado com o cliente que tem eventos demais (data skew).

spark.stop()
