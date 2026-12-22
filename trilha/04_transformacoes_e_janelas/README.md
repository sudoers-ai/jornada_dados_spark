# Etapa 4 — Transformações e janelas

> ⬅️ [Anterior](../03_ler_e_escrever/README.md) · Próxima: [5. Junções](../05_juncoes/README.md)

O antifraude precisa de **features**: números que resumem o comportamento recente
de cada cliente. Uma delas é a soma dos eventos nos **7 últimos dias** de cada
cliente — uma **função de janela** (window function).

## O que você vai fazer

Em `jobs/features.py`, a partir dos eventos por cliente e dia, calcule
`soma_eventos_7d`: a soma de `eventos` nas 7 últimas linhas (dias) do cliente,
ordenadas por data. Grave em `saida/features` as colunas `id_pessoa`, `dia`,
`eventos`, `soma_eventos_7d`.

```bash
make job j=features
```

Dica:
```python
from pyspark.sql.window import Window
janela = Window.partitionBy("id_pessoa").orderBy("dia").rowsBetween(-6, 0)
F.sum("eventos").over(janela)
```

## ✅ A prova

```bash
make conferir e=4
```

A soma de `eventos` não pode mudar (a janela não cria nem apaga eventos), e a
soma da coluna `soma_eventos_7d` tem um valor certo e conhecido.

## 🧠 Sua vez

`rowsBetween(-6, 0)` conta **7 linhas**, não 7 dias de calendário. Se um cliente
ficar 3 dias sem nenhum evento, esses dias entram na janela? Por quê?

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Curso de SQL Básico 22 - Window Function](https://www.youtube.com/watch?v=Crspo97jZno)
- [Curso de SQL Básico 21 - Usando GROUP BY e HAVING](https://www.youtube.com/watch?v=OqJ2-qvVWQk)
<!-- videos:fim -->

## Travou?

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=4` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.
