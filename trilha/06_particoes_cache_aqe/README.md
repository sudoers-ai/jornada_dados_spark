# Etapa 6 — Partições, cache e AQE

> ⬅️ [Anterior](../05_juncoes/README.md) · Próxima: [7. O cliente que trava o job](../07_cliente_que_trava/README.md)

Depois de um shuffle, o Spark cria muitas partições. Se você gravar assim, saem
**centenas de arquivos minúsculos** — ruim para o data lake. O **AQE** (Adaptive
Query Execution) já junta partições pequenas sozinho; e, na gravação, você junta o
resultado com `coalesce` para não espalhar arquivos.

## O que você vai fazer

Em `jobs/resumo_mensal.py`, calcule **eventos e compras por mês** e grave em
`saida/resumo_mensal` (colunas `mes`, `eventos`, `compras`), **sem arquivos
minúsculos**.

```bash
make job j=resumo_mensal
```

Dicas: `F.date_format(F.to_date("ts"), "yyyy-MM")` e `.coalesce(1)` antes do
`.write`.

## ✅ A prova

```bash
make conferir e=6
```

Os eventos por mês batem, as compras também, e a saída tem **poucos** arquivos
Parquet (sem espalhar um por partição).

## 🧠 Sua vez

O resumo tem 6 linhas (6 meses). Quantos arquivos faria sentido gravar? E para uma
tabela de 50 milhões de linhas, um arquivo só ainda seria boa ideia? Explique.

## 📺 Aulas

Catalyst, Tungsten e AQE não têm um vídeo próprio no canal. Siga pelo roteiro e
pela [documentação do AQE](https://spark.apache.org/docs/latest/sql-performance-tuning.html#adaptive-query-execution).

## Travou?

`make gabarito e=6` roda o job pronto.
