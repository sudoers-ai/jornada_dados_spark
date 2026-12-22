# -*- coding: utf-8 -*-
"""Etapa 1 - O job que não cabe.

Escreva, em Spark, a mesma conta do antes/atividade_diaria.py: uma linha por
cliente e dia, com as colunas eventos, sessoes, aparelhos, duracao_ms e compras.
Grave em /app/saida/atividade_diaria.

Rode com:  make job j=atividade_diaria
Confira:   make conferir e=1
Travou?    make gabarito e=1
"""
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("atividade_diaria").getOrCreate()

ESQUEMA = """
    id_evento BIGINT, id_pessoa BIGINT, ts TIMESTAMP, id_sessao STRING, tipo_evento STRING,
    id_produto INT, categoria STRING, dispositivo STRING, device_id STRING, geohash STRING, duracao_ms BIGINT
"""
eventos = spark.read.csv("/app/dados/bruto/eventos", header=True, schema=ESQUEMA)

# TODO: agrupe por cliente e dia (use F.to_date("ts")) e calcule as colunas.
#       Dica: .groupBy("id_pessoa", F.to_date("ts").alias("dia")).agg(...)
atividade = eventos  # <- troque isto pela sua agregação

# TODO: grave o resultado em Parquet, sobrescrevendo:
# atividade.write.mode("overwrite").parquet("/app/saida/atividade_diaria")

spark.stop()
