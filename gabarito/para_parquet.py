# -*- coding: utf-8 -*-
"""GABARITO da etapa 3 - Ler e escrever.

De CSV para Parquet, com esquema explícito e particionado por dia. A mesma
consulta passa a ler menos bytes: o Parquet é colunar e as partições podem
ser podadas.
"""
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("para_parquet").getOrCreate()

ESQUEMA = """
    id_evento BIGINT, id_pessoa BIGINT, ts TIMESTAMP, id_sessao STRING, tipo_evento STRING,
    id_produto INT, categoria STRING, dispositivo STRING, device_id STRING, geohash STRING, duracao_ms BIGINT
"""
eventos = spark.read.csv("/app/dados/bruto/eventos", header=True, schema=ESQUEMA)

eventos.withColumn("dia", F.to_date("ts")) \
    .write.mode("overwrite").partitionBy("dia").parquet("/app/dados/parquet/eventos")
spark.stop()
