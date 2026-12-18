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
* **O repositório não sabe de tokens.** O relógio, o preço das dicas e os tokens de conhecimento são da Jornada.
* **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.

## Os três Júnior

| | O chamado | De |
|---|---|---|
| 🟢 j1 | O job noturno grava mil arquivos pequenos | Letícia, da plataforma de dados |
| 🟢 j2 | O total de eventos dobrou depois da junção | Rafael, do time de BI |
| 🟢 j3 | O relatório de compras está contando tudo | Camila, de produto |

## Os três Pleno (diagnóstico)

O Pleno recebe um job que **dá o número certo, mas custa caro**, e precisa achar a
causa no diário do Spark (`make historico`) antes de corrigir.

| | O chamado | De |
|---|---|---|
| 🟡 p1 | A junção nova deixou tudo lento | Rafael, do time de BI |
| 🟡 p2 | A consulta de agosto varre o histórico inteiro | Letícia, da plataforma de dados |
| 🟡 p3 | O job lê o arquivo duas vezes | Camila, de produto |

> O p2 precisa do Parquet particionado da etapa 3 (`make gabarito e=3`).

## Os três Sênior (decisão e trade-off)

O Sênior decide entre caminhos e justifica com um número do diário.

| | O chamado | De |
|---|---|---|
| 🔴 s1 | O job só morre no fim do mês | Rafael, do time de BI |
| 🔴 s2 | Juntaram tudo num arquivo e o job ficou lento | Letícia, da plataforma de dados |
| 🔴 s3 | O resumo mensal embaralha milhões de linhas à toa | Camila, de produto |

## Testar

```bash
make testar-cenarios            # abre, roda o script quebrado, reprova, pede as 3 dicas e desfaz
make testar-cenarios s=PASTA    # e aplica PASTA/j1.py (passa) e PASTA/j1.erradaN.py (reprova)
```

O teste guarda e devolve o estado do aluno, e falha se algo fora dos chamados
mudar em `saida/` ou `dados/`.
