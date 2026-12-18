# -*- coding: utf-8 -*-
"""Chamado s1: eventos por cliente, mas com uma chave que concentra o trabalho.

    make rodar f=chamados/s1.py     e depois   make conferir c=s1
"""
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("chamado_s1").getOrCreate()

ESQUEMA = """
    id_evento BIGINT, id_pessoa BIGINT, ts TIMESTAMP, id_sessao STRING, tipo_evento STRING,
    id_produto INT, categoria STRING, dispositivo STRING, device_id STRING, geohash STRING, duracao_ms BIGINT
"""
eventos = spark.read.csv("/app/dados/bruto/eventos", header=True, schema=ESQUEMA)

# PROBLEMA: repartir pela chave joga TODAS as linhas de um cliente na mesma
# partição. O parceiro, que gera eventos demais, cai sozinho numa task gigante
# (data skew): é a task que estoura a memória no fim do mês.
por_cliente = eventos.repartition("id_pessoa").groupBy("id_pessoa").agg(F.count("*").alias("eventos"))
por_cliente.write.mode("overwrite").parquet("/app/saida/s1_por_cliente")
spark.stop()
