# -*- coding: utf-8 -*-
"""Etapa 6 - Partições, cache e AQE.

Eventos e compras por mês, em /app/saida/resumo_mensal (colunas mes, eventos,
compras). Junte a saída (coalesce) para não gravar arquivos minúsculos.

Rode com:  make job j=resumo_mensal    Confira: make conferir e=6
"""
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("resumo_mensal").getOrCreate()

ESQUEMA = """
    id_evento BIGINT, id_pessoa BIGINT, ts TIMESTAMP, id_sessao STRING, tipo_evento STRING,
    id_produto INT, categoria STRING, dispositivo STRING, device_id STRING, geohash STRING, duracao_ms BIGINT
"""
eventos = spark.read.csv("/app/dados/bruto/eventos", header=True, schema=ESQUEMA)

# TODO: mes = F.date_format(F.to_date("ts"), "yyyy-MM"); agrupe por mes;
#       coalesce antes de gravar em /app/saida/resumo_mensal

spark.stop()
