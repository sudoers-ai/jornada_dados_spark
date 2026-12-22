# Etapa 3 — Ler e escrever

> ⬅️ [Anterior](../02_jobs_stages_tasks/README.md) · Próxima: [4. Transformações e janelas](../04_transformacoes_e_janelas/README.md)

Ler CSV de novo a cada job é caro: o Spark lê tudo, linha por linha, e adivinha os
tipos. **Parquet** é colunar e já traz o esquema: a mesma consulta lê menos bytes.
E, se o dado for **particionado por dia**, uma consulta de um dia só lê a pasta
daquele dia.

## O que você vai fazer

Em `jobs/para_parquet.py`, leia o CSV **com um esquema explícito** e grave em
Parquet, **particionado por dia**, em `dados/parquet/eventos`.

```bash
make job j=para_parquet
```

Dicas: `.withColumn("dia", F.to_date("ts"))` e
`.write.partitionBy("dia").parquet(...)`.

## ✅ A prova

```bash
make conferir e=3
```

A conferência vê que há uma partição `dia=...` por dia, que o total de linhas é o
mesmo do CSV e que `ts` ficou como **timestamp** (e não texto).

## 🧠 Sua vez

Compare, na interface do Spark, uma contagem feita no CSV e a mesma feita no
Parquet particionado, filtrando **um** dia. Qual leu menos bytes? Anote os dois
números e a diferença.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Engenharia de Dados  Domine o Armazenamento Distribuído!](https://www.youtube.com/shorts/Mih933R15Qc) — corte rápido
- [Aula 05 - Ingestão Processamento](https://www.youtube.com/watch?v=Zf_tqpZoC0w)
- [Aula 06 -  Zona Raw](https://www.youtube.com/watch?v=vztJ0ni4oY8)
- [Aula 11 - Delta parquet](https://www.youtube.com/watch?v=oZlhQDpP2o0)
- [Aula 12 - Formatos de Arquivos (Hudi, Delta, Iceberg)](https://www.youtube.com/watch?v=uqm6x2mjJuA)
<!-- videos:fim -->

## Travou?

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=3` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.
