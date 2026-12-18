# Etapa 1 — O job que não cabe

> ⬅️ [README principal](../../README.md) · Próxima: [2. Jobs, stages e tasks](../02_jobs_stages_tasks/README.md)

O job noturno do antifraude lê o clickstream da Liga Sudoers e resume, para cada
cliente e dia, quantos eventos, sessões, aparelhos, quanto tempo e quantas compras.
Ele sempre rodou numa máquina só, em **pandas**. A Liga cresceu, e o job passou a
morrer por falta de memória: os dados não cabem mais na RAM de uma máquina.

Spark resolve isso dividindo o trabalho entre **vários executores**: cada um lê um
pedaço, e o driver junta os resultados. A conta é a mesma; o que muda é que ela
não precisa caber inteira na memória.

## Veja o problema

```bash
make antes dias=7      # o job antigo, em pandas, numa máquina de 2 GB: 7 dias
make antes             # os 180 dias: ele morre por memória (Killed / OOM)
```

## O que você vai fazer

Escreva, em PySpark, a mesma conta, no arquivo `jobs/atividade_diaria.py`:
uma linha por **cliente e dia**, com as colunas `eventos`, `sessoes`,
`aparelhos`, `duracao_ms` e `compras`. Grave em `saida/atividade_diaria`.

```bash
make job j=atividade_diaria
```

Dicas: `spark.read.csv(..., schema=ESQUEMA)`, depois
`.groupBy("id_pessoa", F.to_date("ts").alias("dia")).agg(...)` e
`.write.mode("overwrite").parquet(...)`.

## ✅ A prova

```bash
make conferir e=1
```

A conferência lê a sua saída e confere os totais contra o número certo (os dados
são determinísticos). Ela também vê, no diário do Spark, que o job rodou mesmo no
cluster.

## 🧠 Sua vez

O Spark leu os mesmos dados que mataram o pandas, com os mesmos ~2 GB somados nos
executores, e terminou. **Por que coube?** Escreva, com suas palavras, a diferença
entre "carregar tudo na memória" e "processar em pedaços (partições)".

## 📺 Aulas

A base é o curso [Montando Data Lake / Big Data para Engenheiro de Dados](https://www.youtube.com/playlist?list=PLD3-a_5KsN3k7ZFM6GK-Ju7lf4grBcLtI):

- [01 - O dia a dia do engenheiro de dados](https://www.youtube.com/watch?v=_gsOhpSoBwQ&list=PLD3-a_5KsN3k7ZFM6GK-Ju7lf4grBcLtI)
- [03 - Ecossistema Hadoop (de onde vem o processamento distribuído)](https://www.youtube.com/watch?v=POWd8nSVXt0&list=PLD3-a_5KsN3k7ZFM6GK-Ju7lf4grBcLtI)
- [02 - Data Lake](https://www.youtube.com/watch?v=QnKoXtrKfgs&list=PLD3-a_5KsN3k7ZFM6GK-Ju7lf4grBcLtI)

## Travou?

`make gabarito e=1` roda o job pronto. Leia-o, entenda e siga.
