# -*- coding: utf-8 -*-
"""Chamado p3: atividade diária, mas lendo o CSV duas vezes.

    make rodar f=chamados/p3.py     e depois   make conferir c=p3
"""
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("chamado_p3").getOrCreate()

ESQUEMA = """
    id_evento BIGINT, id_pessoa BIGINT, ts TIMESTAMP, id_sessao STRING, tipo_evento STRING,
    id_produto INT, categoria STRING, dispositivo STRING, device_id STRING, geohash STRING, duracao_ms BIGINT
"""
eventos = spark.read.csv("/app/dados/bruto/eventos", header=True, schema=ESQUEMA)

atividade = eventos.groupBy("id_pessoa", F.to_date("ts").alias("dia")).agg(
    F.count("*").alias("eventos"),
    F.sum((F.col("tipo_evento") == "compra").cast("int")).alias("compras"),
)

# PROBLEMA: 'atividade' é usada duas vezes sem ser guardada. Cada ação refaz a
# linhagem inteira, relendo o CSV de eventos do zero.
print("clientes-dia:", atividade.count())
atividade.coalesce(1).write.mode("overwrite").parquet("/app/saida/p3_atividade")
spark.stop()
