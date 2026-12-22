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

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Como Spark Processa Dados  Particionamento é Essencial!](https://www.youtube.com/shorts/0MiaV2wY-gg) — corte rápido
<!-- videos:fim -->

## Travou?

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=6` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.
