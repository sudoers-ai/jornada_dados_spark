# -*- coding: utf-8 -*-
"""Etapa 3 - Ler e escrever.

Leia o CSV com um esquema explícito e grave em Parquet, particionado por dia,
em /app/dados/parquet/eventos.

Rode com:  make job j=para_parquet      Confira: make conferir e=3
"""
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("para_parquet").getOrCreate()

ESQUEMA = """
    id_evento BIGINT, id_pessoa BIGINT, ts TIMESTAMP, id_sessao STRING, tipo_evento STRING,
    id_produto INT, categoria STRING, dispositivo STRING, device_id STRING, geohash STRING, duracao_ms BIGINT
"""
eventos = spark.read.csv("/app/dados/bruto/eventos", header=True, schema=ESQUEMA)

# TODO: crie a coluna dia = F.to_date("ts") e grave particionado por dia:
# eventos.withColumn("dia", F.to_date("ts")) \
#     .write.mode("overwrite").partitionBy("dia").parquet("/app/dados/parquet/eventos")

spark.stop()
