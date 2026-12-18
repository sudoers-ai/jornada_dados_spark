# O job lê o arquivo duas vezes

**De:** Camila, de produto

> O job que monta a **atividade diária por cliente** (uma linha por cliente e
> dia) está lendo o CSV de eventos **duas vezes**: uma para me dar o total de
> linhas no log, outra para gravar a tabela. Em disco é o mesmo dado lido duas
> vezes, e dá para evitar. O resultado está certo. O script é o `chamados/p3.py`.

**Está resolvido quando:** `saida/p3_atividade` continua certo e o job **lê o CSV uma vez só** (o diário mostra os registros lidos).

## Como resolver

1. Rode: `make rodar f=chamados/p3.py` e depois `make historico` para ver os registros lidos.
2. O job usa o mesmo resultado em dois lugares (o `count` e o `write`). Sem guardar o resultado, o Spark refaz a conta do zero em cada um.
3. Corrija o `chamados/p3.py`, rode de novo e confira: `make conferir c=p3`

O Spark é preguiçoso: cada ação refaz toda a linhagem, inclusive reler o CSV. Guardar o resultado intermediário resolve.
