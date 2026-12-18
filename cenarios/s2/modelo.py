# -*- coding: utf-8 -*-
"""Chamado s2: eventos por dia, mas com o cálculo espremido numa task só.

    make rodar f=chamados/s2.py     e depois   make conferir c=s2
"""
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("chamado_s2").getOrCreate()

ESQUEMA = """
    id_evento BIGINT, id_pessoa BIGINT, ts TIMESTAMP, id_sessao STRING, tipo_evento STRING,
    id_produto INT, categoria STRING, dispositivo STRING, device_id STRING, geohash STRING, duracao_ms BIGINT
"""
eventos = spark.read.csv("/app/dados/bruto/eventos", header=True, schema=ESQUEMA)

# PROBLEMA: coalesce(1) ANTES do cálculo colapsa a leitura numa partição só.
# O arquivo de saída fica único, mas o job inteiro roda numa CPU só.
por_dia = eventos.coalesce(1).groupBy(F.to_date("ts").alias("dia")).agg(F.count("*").alias("eventos"))
por_dia.write.mode("overwrite").parquet("/app/saida/s2_por_dia")
spark.stop()
