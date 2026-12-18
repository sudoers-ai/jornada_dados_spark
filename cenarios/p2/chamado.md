# A consulta de agosto varre o histórico inteiro

**De:** Letícia, da plataforma de dados

> Já temos os eventos em Parquet, particionados por dia (`dados/parquet/eventos`).
> Pedi só o resumo de **agosto**, mas o job lê os **seis meses** de histórico e
> demora o mesmo que varrer tudo. O número de agosto está certo; o que incomoda é
> ler o que não precisa. O script é o `chamados/p2.py`. Faça a consulta ler só
> agosto.

**Está resolvido quando:** `saida/p2_agosto` traz o total de eventos de agosto e o job **lê bem menos** que o histórico inteiro (o diário mostra os registros lidos).

## Como resolver

1. Rode: `make rodar f=chamados/p2.py` e depois `make historico` para ver os registros lidos.
2. Veja quanto o job leu: foi o mês todo ou os seis meses?
3. Corrija o `chamados/p2.py`, rode de novo e confira: `make conferir c=p2`

A pasta é particionada por `dia`. O Spark só consegue **pular** as partições que não interessam se você filtrar pela coluna que define a partição.
