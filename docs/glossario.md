# 📖 Glossário

> ⬅️ [README principal](../README.md)

- **Driver** — o processo que coordena o job (aqui, o container `jupyter`).
- **Executor** — o processo que faz o trabalho, num worker. Cada worker oferece 2 núcleos e 1 GB.
- **Job** — tudo que roda por causa de uma ação (como `write` ou `count`).
- **Stage** — um pedaço do job entre dois embaralhamentos.
- **Task** — a menor unidade de trabalho; uma por partição, roda num executor.
- **Partição** — um pedaço dos dados. O paralelismo vem daí.
- **Shuffle** — o embaralhamento dos dados pela chave entre os executores. É caro.
- **Broadcast join** — mandar a tabela pequena inteira para cada executor, evitando o shuffle.
- **AQE** (Adaptive Query Execution) — o Spark ajusta o plano em tempo de execução (junta partições pequenas, trata skew).
- **Data skew** — uma chave com muito mais dados que as outras, que trava uma task.
- **Parquet** — formato de arquivo colunar, com esquema; lê menos bytes que o CSV.
- **Diário (event log)** — o registro do que cada job fez; é o que o `make historico` e o `make conferir` leem.
- **Avaliação preguiçosa** — o Spark só calcula quando chega uma ação; até lá, é só um plano.
