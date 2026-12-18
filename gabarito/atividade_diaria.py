# -*- coding: utf-8 -*-
"""GABARITO da etapa 1 - O job que não cabe.

O job noturno do antifraude, agora em Spark: a mesma conta do
antes/atividade_diaria.py, dividida entre os executores do cluster.
Uma linha por cliente e dia.
"""
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("atividade_diaria").getOrCreate()

ESQUEMA = """
    id_evento BIGINT, id_pessoa BIGINT, ts TIMESTAMP, id_sessao STRING, tipo_evento STRING,
    id_produto INT, categoria STRING, dispositivo STRING, device_id STRING, geohash STRING, duracao_ms BIGINT
"""
eventos = spark.read.csv("/app/dados/bruto/eventos", header=True, schema=ESQUEMA)

atividade = eventos.groupBy("id_pessoa", F.to_date("ts").alias("dia")).agg(
    F.count("*").alias("eventos"),
    F.countDistinct("id_sessao").alias("sessoes"),
    F.countDistinct("device_id").alias("aparelhos"),
    F.sum("duracao_ms").alias("duracao_ms"),
    F.sum((F.col("tipo_evento") == "compra").cast("int")).alias("compras"),
)

atividade.write.mode("overwrite").parquet("/app/saida/atividade_diaria")
spark.stop()
