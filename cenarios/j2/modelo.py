# -*- coding: utf-8 -*-
"""Chamado j2: eventos por UF, juntando uma dimensão com ids repetidos.

    make rodar f=chamados/j2.py     e depois   make conferir c=j2
"""
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("chamado_j2").getOrCreate()

ESQUEMA = """
    id_evento BIGINT, id_pessoa BIGINT, ts TIMESTAMP, id_sessao STRING, tipo_evento STRING,
    id_produto INT, categoria STRING, dispositivo STRING, device_id STRING, geohash STRING, duracao_ms BIGINT
"""
eventos = spark.read.csv("/app/dados/bruto/eventos", header=True, schema=ESQUEMA)
pessoas = spark.read.csv("/app/dados/chamados/j2_pessoas.csv", header=True,
                         schema="id_pessoa BIGINT, uf STRING")

# PROBLEMA: a dimensão tem ids repetidos, e o join dobra os eventos desses clientes.
por_uf = eventos.join(F.broadcast(pessoas), "id_pessoa").groupBy("uf").agg(F.count("*").alias("eventos"))

por_uf.coalesce(1).write.mode("overwrite").parquet("/app/saida/j2_por_uf")
spark.stop()
