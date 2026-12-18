# A junção nova deixou tudo lento

**De:** Rafael, do time de BI

> Peguei o seu job de **eventos por UF** e, como a dimensão de clientes mudou de
> lugar, refiz a junção. O número continua certo, mas o job que rodava rápido
> agora **embaralha o clickstream inteiro** e demora um tempão. O script é o
> `chamados/p1.py`. Descubra por que a junção ficou cara e deixe-a leve de novo,
> sem mudar o resultado.

**Está resolvido quando:** `saida/p1_por_uf` traz os mesmos eventos por UF e a junção **não embaralha mais os milhões de eventos** (o diário do Spark mostra isso).

## Como resolver

1. Rode: `make rodar f=chamados/p1.py` e depois `make historico` para ver os stages.
2. Olhe o stage mais pesado: quantos registros ele embaralha?
3. Corrija o `chamados/p1.py`, rode de novo e confira: `make conferir c=p1`

A dimensão `dados/dim/pessoas.csv` é pequena (uns 20 mil clientes). A tabela de eventos é gigante. Pergunte-se qual dos dois lados vale a pena mandar inteiro para cada executor.
