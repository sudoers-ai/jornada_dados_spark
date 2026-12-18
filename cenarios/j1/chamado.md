# O job noturno grava mil arquivos pequenos

**De:** Mariana, da Plataforma de Dados

> O seu job que conta eventos por dia roda e dá o número certo, mas gravou
> **centenas de arquivos minúsculos** em `saida/j1_por_dia`. O time de
> armazenamento reclamou: o data lake fica lento quando um job despeja milhares
> de arquivos pequenos. O script é o `chamados/j1.py`. Faça a mesma conta
> gravar poucos arquivos.

**Está resolvido quando:** `saida/j1_por_dia` tem o mesmo resultado (uma linha por dia, a soma de eventos certa) e poucos arquivos Parquet.

## Como resolver

1. Rode e veja os arquivos: `make rodar f=chamados/j1.py` e depois `ls saida/j1_por_dia`
2. Corrija o `chamados/j1.py` e rode de novo.
3. Confira: `make conferir c=j1`

Não mude a conta: o número tem que continuar o mesmo. Mude só como a saída é gravada.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Engenharia de Dados  Domine o Armazenamento Distribuído!](https://www.youtube.com/shorts/Mih933R15Qc) — corte rápido
<!-- videos:fim -->
