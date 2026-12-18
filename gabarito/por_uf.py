# -*- coding: utf-8 -*-
"""GABARITO da etapa 5 - Junções.

Quantos eventos por UF. A UF está numa dimensão pequena (dados/dim/pessoas.csv):
é o caso de um broadcast join, que evita o shuffle da tabela grande.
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

por_uf = eventos.join(F.broadcast(pessoas), "id_pessoa") \
    .groupBy("uf").agg(F.count("*").alias("eventos"))

por_uf.write.mode("overwrite").parquet("/app/saida/por_uf")
spark.stop()
