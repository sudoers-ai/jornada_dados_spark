# Etapa 7 — O cliente que trava o job

> ⬅️ [Anterior](../06_particoes_cache_aqe/README.md) · Próxima: [8. A análise de gargalo](../08_analise_de_gargalo/README.md)

Um cliente da Liga não é gente: é um **parceiro** que varre o catálogo e gera
muito mais eventos que qualquer pessoa. Quando você agrupa por cliente, a chave
dele cai numa partição só, e **uma task fica gigante** enquanto as outras já
terminaram. Isso é **data skew** (assimetria de dados).

## O que você vai fazer

Em `jobs/por_cliente.py`, conte **eventos por cliente** e grave em
`saida/por_cliente` (colunas `id_pessoa`, `eventos`) — fazendo o job terminar
sem uma task destoar das outras.

```bash
make job j=por_cliente
```

Uma saída clássica é agregar em **dois passos**, com uma "pitada de sal"
(*salting*): primeiro por `(id_pessoa, sal)`, depois por `id_pessoa`. O resultado
é o mesmo; o trabalho da chave pesada se divide.

## ✅ A prova

```bash
make conferir e=7
```

A soma fecha com o total de eventos e o cliente pesado aparece com a contagem
certa. A conferência ainda mostra, do diário, o quanto a maior task leu em relação
à mediana — veja esse número cair quando você trata o skew.

## 🧠 Sua vez

Rode primeiro uma versão **sem** o sal e olhe, na interface, a duração das tasks do
stride pesado. Depois rode a sua versão. Anote o antes e o depois da maior task.

## Travou?

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=7` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.
