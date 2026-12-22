# Etapa 5 — Junções

> ⬅️ [Anterior](../04_transformacoes_e_janelas/README.md) · Próxima: [6. Partições, cache e AQE](../06_particoes_cache_aqe/README.md)

Juntar duas tabelas grandes custa um **shuffle**: o Spark embaralha as duas pela
chave. Mas quando um dos lados é **pequeno** (uma dimensão), dá para mandá-lo
inteiro para cada executor — o **broadcast join** —, e o shuffle some.

## O que você vai fazer

A UF de cada cliente está na dimensão pequena `dados/dim/pessoas.csv`. Em
`jobs/por_uf.py`, junte-a aos eventos e conte **eventos por UF**. Grave em
`saida/por_uf` as colunas `uf`, `eventos`.

```bash
make job j=por_uf
```

Dica: `eventos.join(F.broadcast(pessoas), "id_pessoa")`.

## ✅ A prova

```bash
make conferir e=5
```

Os eventos por UF batem com o número certo, e a soma fecha com o total de eventos.
Na interface do Spark, veja que o broadcast evitou um shuffle.

## 🧠 Sua vez

A dimensão tem 20 mil linhas e os eventos, milhões. Por que mandar a dimensão
inteira para cada executor sai **mais barato** que embaralhar os eventos? E até que
tamanho da dimensão isso compensa?

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Curso de SQL Básico 19 - Fazendo Join's](https://www.youtube.com/watch?v=HuS5hTzjzTI)
<!-- videos:fim -->

## Travou?

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=5` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.
