# O resumo mensal embaralha milhões de linhas à toa

**De:** Camila, de produto

> O resumo de **eventos e compras por mês** demora muito mais do que deveria
> para seis linhas de saída. Olhando o diário, ele embaralha o clickstream
> inteiro num passo que não entendo. O número está certo. O script é o
> `chamados/s3.py`. Veja o que ele embaralha sem precisar e deixe o resumo
> leve.

**Está resolvido quando:** `saida/s3_por_mes` continua certo e o job **não embaralha mais os milhões de eventos** (o diário mostra o maior shuffle bem menor).

## Como resolver

1. Rode: `make rodar f=chamados/s3.py` e depois `make historico`. Qual stage embaralha milhões de registros?
2. Pergunte-se: o resumo por mês precisa mesmo daquele passo?
3. Corrija o `chamados/s3.py`, rode de novo e confira: `make conferir c=s3`

Deduplicar custa um embaralhamento do conjunto inteiro. **Decida se vale:** meça quantos registros aquele passo move e confira se há duplicata de verdade para remover.
