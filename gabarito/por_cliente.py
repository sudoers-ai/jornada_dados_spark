# -*- coding: utf-8 -*-
"""GABARITO da etapa 7 - O cliente que trava o job.

Eventos por cliente. Um cliente (o parceiro, id 4242) tem muito mais eventos
que os outros: numa agregação simples, a task daquela chave fica gigante
(data skew). A correção é agregar em dois passos, com uma "pitada de sal"
(salting): primeiro por (cliente, sal), depois por cliente. O resultado é o
mesmo, mas o trabalho da chave pesada se divide entre várias tasks.
"""
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("por_cliente").getOrCreate()

ESQUEMA = """
    id_evento BIGINT, id_pessoa BIGINT, ts TIMESTAMP, id_sessao STRING, tipo_evento STRING,
    id_produto INT, categoria STRING, dispositivo STRING, device_id STRING, geohash STRING, duracao_ms BIGINT
"""
N_SAL = 16
eventos = spark.read.csv("/app/dados/bruto/eventos", header=True, schema=ESQUEMA)

parcial = eventos.withColumn("sal", (F.rand(42) * N_SAL).cast("int")) \
    .groupBy("id_pessoa", "sal").agg(F.count("*").alias("n"))

por_cliente = parcial.groupBy("id_pessoa").agg(F.sum("n").alias("eventos"))

por_cliente.write.mode("overwrite").parquet("/app/saida/por_cliente")
spark.stop()
