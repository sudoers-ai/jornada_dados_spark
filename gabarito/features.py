# -*- coding: utf-8 -*-
"""GABARITO da etapa 4 - Transformações e janelas.

As features do antifraude: para cada cliente e dia, a soma dos eventos nos
7 últimos dias dele (uma função de janela). O total de eventos não muda.
"""
from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("features").getOrCreate()

ESQUEMA = """
    id_evento BIGINT, id_pessoa BIGINT, ts TIMESTAMP, id_sessao STRING, tipo_evento STRING,
    id_produto INT, categoria STRING, dispositivo STRING, device_id STRING, geohash STRING, duracao_ms BIGINT
"""
eventos = spark.read.csv("/app/dados/bruto/eventos", header=True, schema=ESQUEMA)

atividade = eventos.groupBy("id_pessoa", F.to_date("ts").alias("dia")).agg(
    F.count("*").alias("eventos"),
)

janela = Window.partitionBy("id_pessoa").orderBy("dia").rowsBetween(-6, 0)
features = atividade.withColumn("soma_eventos_7d", F.sum("eventos").over(janela))

features.select("id_pessoa", "dia", "eventos", "soma_eventos_7d") \
    .write.mode("overwrite").parquet("/app/saida/features")
spark.stop()
