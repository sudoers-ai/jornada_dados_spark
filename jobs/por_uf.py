# -*- coding: utf-8 -*-
"""Etapa 5 - Junções.

Quantos eventos por UF. A UF está na dimensão pequena dados/dim/pessoas.csv.
Junte-a aos eventos (pense em broadcast) e some por UF. Grave em
/app/saida/por_uf as colunas uf, eventos.

Rode com:  make job j=por_uf          Confira: make conferir e=5
"""
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("por_uf").getOrCreate()

ESQUEMA = """
    id_evento BIGINT, id_pessoa BIGINT, ts TIMESTAMP, id_sessao STRING, tipo_evento STRING,
    id_produto INT, categoria STRING, dispositivo STRING, device_id STRING, geohash STRING, duracao_ms BIGINT
"""
eventos = spark.read.csv("/app/dados/bruto/eventos", header=True, schema=ESQUEMA)
pessoas = spark.read.csv("/app/dados/dim/pessoas.csv", header=True,
                         schema="id_pessoa BIGINT, uf STRING")

# TODO: junte eventos com pessoas (broadcast) e some por uf; grave em /app/saida/por_uf

spark.stop()
