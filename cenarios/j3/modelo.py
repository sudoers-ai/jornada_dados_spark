# -*- coding: utf-8 -*-
"""Chamado j3: compras por categoria, mas contando todo evento.

    make rodar f=chamados/j3.py     e depois   make conferir c=j3
"""
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("chamado_j3").getOrCreate()

ESQUEMA = """
    id_evento BIGINT, id_pessoa BIGINT, ts TIMESTAMP, id_sessao STRING, tipo_evento STRING,
    id_produto INT, categoria STRING, dispositivo STRING, device_id STRING, geohash STRING, duracao_ms BIGINT
"""
eventos = spark.read.csv("/app/dados/bruto/eventos", header=True, schema=ESQUEMA)

# PROBLEMA: isto conta TODO evento, não só as compras.
compras = eventos.groupBy("categoria").agg(F.count("*").alias("compras"))

compras.coalesce(1).write.mode("overwrite").parquet("/app/saida/j3_compras_categoria")
spark.stop()
