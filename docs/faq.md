# ❓ FAQ

> ⬅️ [README principal](../README.md)

**O `make antes` morreu com "Killed". Está quebrado?**
Não — é o problema da disciplina. O job em pandas não cabe na memória. É para isso
que existe o Spark (etapa 1).

**Um serviço não fica verde no `make status`.**
Veja o motivo: `make logs s=master` (ou `worker1`, `worker2`, `jupyter`). Se
precisar, `make consertar`.

**Porta ocupada ao subir.**
Troque a porta no arquivo `.env` (o `make verificar` diz qual linha) e suba de novo.

**O `make conferir` diz "falta a saída".**
Você ainda não rodou o job da etapa (`make job j=...`), ou ele não gravou. Rode e
confira de novo.

**Meu número não bate com o esperado.**
Os dados são fixos: o número certo é sempre o mesmo. A mensagem do `❌` diz onde a
sua conta diferiu da do roteiro.

**Posso apagar e recomeçar?**
`make limpar` apaga os dados e as saídas (o gerador refaz, é determinístico). Os
seus jobs em `jobs/` continuam.

**A Spark UI (porta 9322) não abre.**
Ela só existe **enquanto um job roda**. Para ver jobs que já terminaram, use
`make historico`.
