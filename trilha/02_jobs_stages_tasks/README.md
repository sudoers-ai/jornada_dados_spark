# Etapa 2 — Jobs, stages e tasks

> ⬅️ [Anterior](../01_o_job_que_nao_cabe/README.md) · Próxima: [3. Ler e escrever](../03_ler_e_escrever/README.md)

O seu job da etapa 1 virou, por baixo, uma sequência de **jobs**, **stages** e
**tasks**. Entender isso é o que te deixa ler um job lento depois.

- **Job:** cada ação (como `write` ou `count`) dispara um job.
- **Stage:** um job se divide em stages, separados por embaralhamentos (shuffle).
- **Task:** cada stage roda em várias tasks, uma por partição, em paralelo nos executores.

## O que você vai fazer

Abra a interface do Spark e leia a execução do job da etapa 1.

```bash
make historico        # sobe o History Server
```

Abra o endereço que ele mostrar, entre no job `atividade_diaria` e olhe o
**primeiro stage** — o que **lê o CSV**. Quantas **tasks** ele teve?

Essa é uma etapa de leitura: a sua prova é uma resposta que só você grava.
Repare: são 180 arquivos de dia, mas o número de tasks **não** é 180. O Spark junta
arquivos pequenos na mesma task, até ~128 MB cada, para não gastar uma task (e uma
abertura de arquivo) por arquivo minúsculo. Escreva o número de tasks em `respostas/02_tasks.txt` (só o número) e salve.

## ✅ A prova

```bash
make conferir e=2
```

A conferência compara a sua resposta com o que o Spark realmente fez, lendo o número
de tasks do primeiro stage no diário do seu job. Se o seu número bate, você leu o
diário certo.

## 🧠 Sua vez

A leitura teve bem menos tasks que os 180 arquivos. **Por quê?** E se os 180
arquivos fossem um só, muito grande — quantas tasks a leitura teria? Escreva a sua
hipótese.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Como Spark Processa Dados  Particionamento é Essencial!](https://www.youtube.com/shorts/0MiaV2wY-gg) — corte rápido
<!-- videos:fim -->

## Travou?

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=2` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.
