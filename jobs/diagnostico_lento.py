# -*- coding: utf-8 -*-
"""Etapa 8 - um job DOENTE, de propósito.

Ele conta quantos clientes distintos existem - mas força um embaralhamento
caro antes, ordenando o conjunto inteiro. Rode, abra o diário e descubra onde
o tempo vai. Compare com uma versão sua que NÃO ordena.

    make job j=diagnostico_lento
    make historico        # e olhe os stages: qual deles domina o tempo?
"""
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("diagnostico_lento").getOrCreate()

ESQUEMA = """
    id_evento BIGINT, id_pessoa BIGINT, ts TIMESTAMP, id_sessao STRING, tipo_evento STRING,
    id_produto INT, categoria STRING, dispositivo STRING, device_id STRING, geohash STRING, duracao_ms BIGINT
"""
eventos = spark.read.csv("/app/dados/bruto/eventos", header=True, schema=ESQUEMA)

# O embaralhamento desnecessário: ordenar o conjunto inteiro só para contar.
clientes = eventos.orderBy("id_pessoa").select("id_pessoa").distinct().count()
print("clientes distintos:", clientes)

spark.stop()
