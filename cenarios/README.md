# 🚨 Os chamados do dia a dia: como são feitos

> ⬅️ [README principal](../README.md)

Para quem mantém o repositório. O aluno usa só os comandos do README.

## Um chamado é uma pasta

| Arquivo | O que é |
|---|---|
| `chamado.md` | o pedido: `# Título`, `**De:** quem pediu`, o que é "resolvido" e o passo a passo |
| `dica1.md` a `dica3.md` | onde olhar, o que está errado, como resolver |
| `modelo.py` | o job com o defeito. O `make cenario` copia para `chamados/<c>.py` |
| `cenario.py` | `abrir()`, `desfazer()` e `conferir(aberto_em)`. O `conferir` devolve `[(ok, texto)]`: o que precisa estar certo. `Recusa("...")` quando falta um pré-requisito |

O motor fica em [`liga/cenarios.py`](../liga/cenarios.py); o estado do aluno, em
`.cenarios.json` e na pasta `chamados/`, os dois fora do git.

## As regras

* **Nenhum atalho resolve.** O defeito fica numa peça nova (o job do chamado, ou
  um arquivo que o cenário cria), que nem o `make gabarito` nem o `make carregar` consertam.
* **Só vale com o chamado aberto:** sem o `make cenario`, o `make conferir c=` reprova.
* **A conferência lê a SAÍDA do seu job** (Parquet, com pyarrow), não o código.
* **O repositório não sabe de moedas.** O relógio, o preço das dicas e as moedas são da Jornada.
* **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.

## Os três Júnior

| | O chamado | O que há por trás | Resolvido quando |
|---|---|---|---|
| 🟢 j1 | O job grava mil arquivos pequenos | `.repartition(400)` antes de gravar | a conta é a mesma e a saída tem poucos arquivos |
| 🟢 j2 | O total dobrou depois da junção | a dimensão tem ids repetidos (join explosion) | o total fecha e cada UF bate |
| 🟢 j3 | O relatório conta tudo, não só compras | `count("*")` no lugar de contar só `tipo_evento == 'compra'` | o total de compras bate |

## Os três Pleno (diagnóstico)

O Pleno recebe um job que **dá o número certo, mas custa caro**, e precisa achar a
causa no diário do Spark (`make historico`) antes de corrigir.

| | O chamado | O que há por trás | Resolvido quando |
|---|---|---|---|
| 🟡 p1 | A junção nova deixou tudo lento | o broadcast foi desligado; a junção virou sort-merge e embaralha os eventos | o resultado por UF bate e a junção não embaralha mais os milhões de eventos |
| 🟡 p2 | A consulta de agosto varre o histórico inteiro | o filtro é por `to_date(ts)`, não pela coluna de partição `dia` (sem poda) | o total de agosto bate e o job lê bem menos que o histórico |
| 🟡 p3 | O job lê o arquivo duas vezes | o resultado intermediário é usado em duas ações sem `cache`/`persist` | o resultado bate e o CSV é lido uma vez só |

> O p2 precisa do Parquet particionado da etapa 3 (`make gabarito e=3`).

## Os três Sênior (decisão e trade-off)

O Sênior decide entre caminhos e justifica com um número do diário.

| | O chamado | O que há por trás | Resolvido quando |
|---|---|---|---|
| 🔴 s1 | O job só morre no fim do mês | data skew: `repartition` pela chave joga o parceiro numa task só | o resultado bate e nenhuma task sozinha carrega o parceiro inteiro (salting) |
| 🔴 s2 | Juntaram tudo num arquivo e o job ficou lento | `coalesce(1)` antes do cálculo mata o paralelismo | o resultado bate, a saída tem poucos arquivos e a leitura volta a se dividir em tasks |
| 🔴 s3 | O resumo mensal embaralha milhões de linhas à toa | um `distinct()` desnecessário embaralha o conjunto inteiro | o resultado bate e o maior embaralhamento cai para algumas dezenas de registros |

## Testar

```bash
make testar-cenarios            # abre, roda o script quebrado, reprova, pede as 3 dicas e desfaz
make testar-cenarios s=PASTA    # e aplica PASTA/j1.py (passa) e PASTA/j1.erradaN.py (reprova)
```

O teste guarda e devolve o estado do aluno, e falha se algo fora dos chamados
mudar em `saida/` ou `dados/`.
