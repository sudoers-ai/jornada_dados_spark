# -*- coding: utf-8 -*-
"""GABARITO da etapa 6 - Partições, cache e AQE.

O resumo do mês: eventos e compras por mês. A saída é juntada (coalesce) num
único arquivo, para não espalhar centenas de arquivos minúsculos. O AQE já
ajusta o número de partições do shuffle sozinho.
"""
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("resumo_mensal").getOrCreate()

ESQUEMA = """
    id_evento BIGINT, id_pessoa BIGINT, ts TIMESTAMP, id_sessao STRING, tipo_evento STRING,
    id_produto INT, categoria STRING, dispositivo STRING, device_id STRING, geohash STRING, duracao_ms BIGINT
"""
eventos = spark.read.csv("/app/dados/bruto/eventos", header=True, schema=ESQUEMA)

resumo = eventos.withColumn("mes", F.date_format(F.to_date("ts"), "yyyy-MM")).groupBy("mes").agg(
    F.count("*").alias("eventos"),
    F.sum((F.col("tipo_evento") == "compra").cast("int")).alias("compras"),
)

resumo.coalesce(1).write.mode("overwrite").parquet("/app/saida/resumo_mensal")
spark.stop()
