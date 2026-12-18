# -*- coding: utf-8 -*-
"""Chamado s3: resumo por mês, mas com um distinct() que embaralha tudo.

    make rodar f=chamados/s3.py     e depois   make conferir c=s3
"""
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("chamado_s3").getOrCreate()

ESQUEMA = """
    id_evento BIGINT, id_pessoa BIGINT, ts TIMESTAMP, id_sessao STRING, tipo_evento STRING,
    id_produto INT, categoria STRING, dispositivo STRING, device_id STRING, geohash STRING, duracao_ms BIGINT
"""
eventos = spark.read.csv("/app/dados/bruto/eventos", header=True, schema=ESQUEMA)

# PROBLEMA: um distinct() "por garantia" embaralha os 4,28 milhões de eventos
# pela linha inteira, à toa: cada evento já é único (id_evento).
resumo = eventos.distinct().groupBy(F.date_format(F.to_date("ts"), "yyyy-MM").alias("mes")).agg(
    F.count("*").alias("eventos"),
    F.sum((F.col("tipo_evento") == "compra").cast("int")).alias("compras"),
)

resumo.coalesce(1).write.mode("overwrite").parquet("/app/saida/s3_por_mes")
spark.stop()
