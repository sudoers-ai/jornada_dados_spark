# O total de eventos dobrou depois da junção

**De:** Rafael, do time de BI

> Precisei dos eventos por UF e juntei a dimensão de clientes que me passaram
> (`dados/chamados/j2_pessoas.csv`). O número de eventos **ficou maior que o
> total real** — alguns estados vieram com o dobro. O script é o
> `chamados/j2.py`. O total por UF tem que fechar com o total de eventos.

**Está resolvido quando:** `saida/j2_por_uf` soma exatamente o total de eventos, e cada UF bate.

## Como resolver

1. Rode: `make rodar f=chamados/j2.py` e confira o total.
2. Corrija o `chamados/j2.py` e rode de novo.
3. Confira: `make conferir c=j2`

A tabela grande (eventos) está certa. O problema está na dimensão e em como ela é juntada.
