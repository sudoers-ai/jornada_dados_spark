# -*- coding: utf-8 -*-
"""Chamado p1: eventos por UF, mas a junção virou sort-merge e embaralha tudo.

    make rodar f=chamados/p1.py     e depois   make conferir c=p1
"""
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = (SparkSession.builder.appName("chamado_p1")
         # PROBLEMA: alguém desligou o broadcast automático. Sem ele, a junção
         # vira sort-merge e embaralha os milhões de eventos pela chave.
         .config("spark.sql.autoBroadcastJoinThreshold", -1)
         .getOrCreate())

ESQUEMA = """
    id_evento BIGINT, id_pessoa BIGINT, ts TIMESTAMP, id_sessao STRING, tipo_evento STRING,
    id_produto INT, categoria STRING, dispositivo STRING, device_id STRING, geohash STRING, duracao_ms BIGINT
"""
eventos = spark.read.csv("/app/dados/bruto/eventos", header=True, schema=ESQUEMA)
pessoas = spark.read.csv("/app/dados/dim/pessoas.csv", header=True,
                         schema="id_pessoa BIGINT, uf STRING")

por_uf = eventos.join(pessoas, "id_pessoa").groupBy("uf").agg(F.count("*").alias("eventos"))
por_uf.coalesce(1).write.mode("overwrite").parquet("/app/saida/p1_por_uf")
spark.stop()
