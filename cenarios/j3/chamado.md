# O relatório de compras está contando tudo

**De:** Camila, de produto

> Pedi quantas **compras** houve por categoria, e o número veio gigante — bem
> maior que o total de compras do mês. Parece que o relatório está contando
> todo tipo de evento, não só as compras. O script é o `chamados/j3.py`.

**Está resolvido quando:** `saida/j3_compras_categoria` soma exatamente o total de compras (e não o total de eventos).

## Como resolver

1. Rode: `make rodar f=chamados/j3.py` e some a coluna compras.
2. Corrija o `chamados/j3.py` e rode de novo.
3. Confira: `make conferir c=j3`

Lembre: nem todo evento é uma compra. O tipo do evento está na coluna `tipo_evento`.
