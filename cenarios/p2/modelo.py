# -*- coding: utf-8 -*-
"""Chamado p2: resumo de agosto, mas lendo o histórico inteiro.

    make rodar f=chamados/p2.py     e depois   make conferir c=p2
"""
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("chamado_p2").getOrCreate()

eventos = spark.read.parquet("/app/dados/parquet/eventos")

# PROBLEMA: filtra pela data derivada de ts, não pela coluna de partição 'dia'.
# O Spark não poda as partições e acaba lendo os seis meses.
agosto = eventos.filter(F.to_date("ts") >= F.lit("2026-08-01"))
resumo = agosto.groupBy(F.date_format(F.to_date("ts"), "yyyy-MM").alias("mes")).agg(
    F.count("*").alias("eventos"))

resumo.coalesce(1).write.mode("overwrite").parquet("/app/saida/p2_agosto")
spark.stop()
