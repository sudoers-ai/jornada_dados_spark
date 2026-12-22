# Etapa 8 — A análise de gargalo

> ⬅️ [Anterior](../07_cliente_que_trava/README.md) · Fim da trilha: [os chamados do dia a dia](../../cenarios/README.md)

Agora você junta tudo: diante de um job lento, **meça** antes de mexer. A pior
coisa a fazer é sair trocando configuração no escuro — inclusive seguindo um
palpite de IA que parece certo e não é.

## O que você vai fazer

Rode o job doente e leia o diário:

```bash
make job j=diagnostico_lento
make historico
```

Levante hipóteses para o que o deixa lento — **leitura**, **shuffle**, **memória**
ou **junção** — e meça cada uma no diário. Uma delas foi sugerida por uma IA: não
confie, teste. Descubra a causa que, quando você corrige, o tempo cai.

Escreva a causa (uma palavra) em `respostas/08_causa.txt` e salve.

## ✅ A prova

```bash
make conferir e=8
```

A conferência confere a causa que você apontou. Só a certa passa.

## 🧠 Sua vez

Escreva, em duas linhas, como você **descartou** as hipóteses erradas: que número
do diário mostrou que elas não eram o gargalo?

## Travou?

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=8` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.
