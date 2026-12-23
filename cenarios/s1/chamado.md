# O job só morre no fim do mês

**De:** Bianca, de Dados & BI

> O job que conta **eventos por cliente** roda o mês todo sem problema, mas lá
> pelo fim do mês ele **estoura a memória de um executor** e morre. Sempre o
> mesmo executor. Desconfio de um cliente que cresceu demais. O número, quando
> termina, está certo. O script é o `chamados/s1.py`. Faça o trabalho se
> distribuir, para o job não depender de um executor só.

**Está resolvido quando:** `saida/s1_por_cliente` traz os mesmos eventos por cliente e, no diário, **a maior task deixa de carregar o cliente pesado inteiro**: no stage do embaralhamento, nenhuma task sozinha lê (*shuffle read*) mais registros do que ele tem de eventos.

## Como resolver

1. Rode: `make rodar f=chamados/s1.py` e depois `make historico`. Olhe o stage do embaralhamento: há uma task muito maior que as outras?
2. Descubra qual chave concentra o trabalho e **decida** como dividi-la.
3. Corrija o `chamados/s1.py`, rode de novo e confira: `make conferir c=s1`

Pense no custo: dividir a chave pesada em N pedaços espalha o trabalho, mas cada pedaço vira uma linha a mais no embaralhamento. Escolha um N que derrube a maior task sem picar os dados à toa.
