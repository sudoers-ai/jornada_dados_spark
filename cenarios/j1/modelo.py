# -*- coding: utf-8 -*-
"""Chamado j1: eventos por dia, mas gravando arquivos demais.

    make rodar f=chamados/j1.py     e depois   make conferir c=j1
"""
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("chamado_j1").getOrCreate()

ESQUEMA = """
    id_evento BIGINT, id_pessoa BIGINT, ts TIMESTAMP, id_sessao STRING, tipo_evento STRING,
    id_produto INT, categoria STRING, dispositivo STRING, device_id STRING, geohash STRING, duracao_ms BIGINT
"""
eventos = spark.read.csv("/app/dados/bruto/eventos", header=True, schema=ESQUEMA)

por_dia = eventos.groupBy(F.to_date("ts").alias("dia")).agg(F.count("*").alias("eventos"))

# PROBLEMA: isto espalha a saída em centenas de arquivos minúsculos.
por_dia.repartition(400).write.mode("overwrite").parquet("/app/saida/j1_por_dia")

spark.stop()
