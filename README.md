# ⚡ Liga Sudoers — Processamento distribuído com Spark

> 🗺️ **Na Jornada, este curso é «O trabalho que não cabe na máquina».** Você reescreve o job em Spark, num cluster, e aprende a ler, medir e consertar o processamento distribuído.
> Veja onde ele fica no [Mapa da Jornada](https://sudoers-ai.github.io/#/mapa/jornada_dados_spark) e [como a Jornada funciona](https://sudoers-ai.github.io/#/como).

> Parte da **Jornada de Dados**. Em
> [`jornada_dados_ml`](https://github.com/sudoers-ai/jornada_dados_ml) o antifraude
> vira um modelo. Aqui o assunto é **antes disso**: a Liga cresceu, e o job noturno
> que prepara os dados do antifraude não cabe mais na memória de uma máquina.
>
> Este repositório é **autocontido**: não depende de nenhum outro. Você só precisa
> de Docker e `make`.

Você é engenheiro(a) de dados na Liga Sudoers. O job que resume o clickstream
morre por memória todo fim de mês. Você vai reescrevê-lo em **Spark**, rodando num
**cluster** (um master e dois workers), e aprender a ler, medir e consertar jobs
distribuídos.

---

## 🎯 O que você vai aprender

| Conceito | A pergunta que ele responde |
|---|---|
| **Processamento distribuído** | "Por que cabe no Spark o que não cabe no pandas?" |
| **Jobs, stages e tasks** | "O que o Spark fez, por baixo, quando rodei meu job?" |
| **Parquet e partições** | "Como ler menos bytes da próxima vez?" |
| **Funções de janela** | "Como calcular o comportamento recente de cada cliente?" |
| **Junções** (broadcast × sort-merge) | "Como juntar sem um embaralhamento caro?" |
| **Shuffle, cache e AQE** | "O que o Spark ajusta sozinho, e o que é comigo?" |
| **Data skew** | "Por que uma task trava enquanto as outras terminam?" |
| **Diagnóstico de gargalo** | "Onde o tempo vai, e qual hipótese é a certa?" |

---

## 🧭 Como a disciplina funciona

```
 CSV por dia (dados/bruto)
        │
        ▼  spark-submit no cluster (1 master, 2 workers de 1 GB)
 ┌──────────────── os seus jobs (jobs/) ────────────────┐
 │ atividade → parquet → features → junções → skew      │
 └──────────────────────────┬────────────────────────────┘
        gravam em saida/     │     e deixam o diário em diario/
                             ▼
             make conferir e=N  (lê a saída e o diário)
```

1. **Cada etapa é um job** que você escreve em `jobs/`, guiado pelo roteiro em `trilha/`.
2. **Você roda no cluster** com `make job j=<nome>`.
3. **Toda etapa termina com uma prova.** Os dados e a semente são fixos: o
   repositório sabe o número certo e aponta a causa quando o seu é diferente.
4. **Um placar mostra o avanço**: `make progresso`.
5. 🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «FAQ» do curso, rode `make conferir e=N` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

---

## ✅ Pré-requisitos

* [ ] **Docker** e **Docker Compose v2**
* [ ] **`make`**
* [ ] ~5 GB de RAM livres e ~6 GB de disco (as ferramentas da Jornada ocupam ~2,3 GB)
* [ ] Um navegador

> Você não instala Spark, Java nem Python: tudo roda em containers.

### 🪟 Estou no Windows (a maioria da turma)

Siga primeiro o guia **[Preparando o Windows](./docs/windows.md)**. **Todos os
comandos são digitados no terminal do Ubuntu (WSL)**, nunca no PowerShell.

### 🐧 Estou no Linux ou no Mac

| Sistema | Como instalar o `make` |
|---|---|
| Ubuntu / Debian | `sudo apt update && sudo apt install make` |
| Fedora | `sudo dnf install make` |
| Mac | `xcode-select --install` |

---

## Instalar

Você vai precisar do Docker aberto. Só isso.

1. `make instalar` — baixa as ferramentas prontas da Jornada (só na primeira
   vez; depois fica guardado no seu computador).
2. `make subir` — liga tudo e deixa o ambiente pronto com os dados da Liga.

Pronto. Comece pela primeira pasta da trilha.

Dica: se um dia aparecer "há versão nova", é porque a Jornada melhorou as
ferramentas. Enquanto você estiver no meio de um desafio, nada muda. Quando
quiser atualizar, feche os desafios abertos e rode `make atualizar`.

---

## ▶️ Começando

Digite uma linha de cada vez:

```bash
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/jornada_dados_spark.git
cd jornada_dados_spark
make verificar      # Docker, portas e memória
make instalar       # baixa as ferramentas da Jornada (só na 1ª vez)
make subir          # sobe o cluster e gera os dados (alguns minutos na 1ª vez)
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

Já baixou em outra pasta e ainda não clicou em **Instalar**? No terminal, crie a pasta com `mkdir -p ~/jornada`, mova o curso com `mv ~/jornada_dados_spark ~/jornada/` (se você baixou em outro lugar, troque `~/jornada_dados_spark` por ele) e recarregue a página. Se já clicou, peça ajuda na Recepção da Liga antes de mover.

No fim, `make subir` mostra os endereços:

| Serviço | Endereço | O que é |
|---|---|---|
| **JupyterLab** | http://localhost:9321 | onde você edita e roda os jobs |
| **Spark (master)** | http://localhost:9320 | o cluster: workers e aplicações |
| **Spark UI do job** | http://localhost:9322 | a execução ao vivo (só enquanto um job roda) |

Veja onde você parou:

```bash
make status
make progresso
```

---

## 🗺️ A trilha

Leia o **roteiro**, escreva o **job**, rode e confira. Siga na ordem.

| # | Etapa (roteiro) | Job | A prova |
|---|---|---|---|
| 1 | [O job que não cabe](./trilha/01_o_job_que_nao_cabe/README.md) | `atividade_diaria` | `make conferir e=1` |
| 2 | [Jobs, stages e tasks](./trilha/02_jobs_stages_tasks/README.md) | — (leitura) | `make conferir e=2` |
| 3 | [Ler e escrever](./trilha/03_ler_e_escrever/README.md) | `para_parquet` | `make conferir e=3` |
| 4 | [Transformações e janelas](./trilha/04_transformacoes_e_janelas/README.md) | `features` | `make conferir e=4` |
| 5 | [Junções](./trilha/05_juncoes/README.md) | `por_uf` | `make conferir e=5` |
| 6 | [Partições, cache e AQE](./trilha/06_particoes_cache_aqe/README.md) | `resumo_mensal` | `make conferir e=6` |
| 7 | [O cliente que trava o job](./trilha/07_cliente_que_trava/README.md) | `por_cliente` | `make conferir e=7` |
| 8 | [A análise de gargalo](./trilha/08_analise_de_gargalo/README.md) | — (diagnóstico) | `make conferir e=8` |

Tempo estimado: de 8 a 12 horas. O ambiente guarda o seu progresso entre as aulas.

---

## 🧭 Onde eu parei? Fiz certo?

```bash
make status          # os serviços e o placar
make conferir e=4    # a etapa 4, item por item
make conferir        # todas
```

| O que você fez | `make derruba` | `make limpar` |
|---|---|---|
| Os seus jobs em `jobs/` | ficam | ficam |
| Os dados e as saídas | ficam | **apagados** (o gerador refaz) |

---

## 🚨 Chamados do dia a dia

Depois da trilha, vem o trabalho de verdade: alguém da empresa abre um chamado, e
o problema aparece **no seu ambiente**. São 9 chamados em três níveis: 🟢 Júnior
(`j1` a `j3`), 🟡 Pleno (`p1` a `p3`) e 🔴 Sênior (`s1` a `s3`). O Júnior corrige
um defeito; o Pleno diagnostica um job lento; o Sênior decide entre caminhos e
justifica com um número do diário do Spark.

| Comando | O que faz |
|---|---|
| `make cenarios` | lista os chamados |
| `make cenario c=j1` | abre o chamado `j1`: cria o problema e mostra o pedido |
| `make rodar f=chamados/j1.py` | roda o seu job do chamado no cluster |
| `make dica c=j1` | a próxima dica (são 3) |
| `make conferir c=j1` | resolveu? sem estragar o resto? |
| `make cenario c=0` | desfaz os chamados abertos |

> Quem é da Liga Sudoers abre os chamados pela **Jornada**, na tela **Meu
> trabalho**, onde cada chamado tem relógio e vale 🪙 tokens de conhecimento.

Para quem mantém o repositório: [como os chamados são feitos](./cenarios/README.md).

---

## 🗂️ Estrutura do projeto

```text
trilha/     o roteiro passo a passo de cada etapa
jobs/       os seus jobs em PySpark (você edita aqui)
liga/       o código da disciplina (conferência, trilha, chamados)
gerador/    o universo da Liga Sudoers (mesmo gerador e semente dos outros repositórios)
carga/      gera o clickstream em dados/bruto
antes/      o job antigo, em pandas (o problema da etapa 1)
respostas/  as suas respostas das etapas de leitura (2 e 8)
cenarios/   os chamados do dia a dia       docs/  material de apoio
```

---

<!-- videos:inicio apoio -->
## 🎬 Cortes de apoio

Cortes rápidos sobre processamento distribuído.

**Processamento distribuído em 1 minuto**

- [Processamento Distribuído  A Nova Locomotiva da Humanidade](https://www.youtube.com/shorts/o0Tqy5DgRT0)
- [Processamento de Dados  A Revolução Inesperada!](https://www.youtube.com/shorts/0UpuMBhJvbg)
- [Web 2 0 e Processamento Distribuído  A Nova Era da Informação](https://www.youtube.com/shorts/BHZKU7glXS4)
<!-- videos:fim apoio -->

<!-- videos:inicio aprofundar -->
## Para aprofundar

A base da disciplina são os cursos [Montando Data Lake / Big Data para Engenheiro de Dados](https://www.youtube.com/playlist?list=PLD3-a_5KsN3k7ZFM6GK-Ju7lf4grBcLtI) e [do Transacional ao Big Data](https://www.youtube.com/playlist?list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT). Aulas mais longas, para quem quer ir além da trilha.

**Data lake e big data**

- [Curso Data Lake para engenheiro de Dados](https://www.youtube.com/watch?v=mqGvqTOYmkI)
- [Zonas Data Lake](https://www.youtube.com/watch?v=LepiBOeFaIk)
- [Aula 17 -  Data Lake vs  DW vs Lake House](https://www.youtube.com/watch?v=fypYvwFgwNQ)

**Processamento massivo paralelo**

- [Um pouco sobre processamento massivo paralelo](https://medium.com/@aquino.vale/um-pouco-sobre-processamento-massivo-paralelo-5111ea82dfce) — artigo
<!-- videos:fim aprofundar -->

Deixe seu like e comentário nos vídeos do YouTube: isso ajuda e incentiva o trabalho.

---

## 📚 Material de apoio

* [📊 Os dados](./docs/dados.md)
* [📖 Glossário](./docs/glossario.md)
* [🪟 Preparando o Windows](./docs/windows.md)
* [✅ Checklist do aluno](./docs/checklist.md)
* [❓ FAQ](./docs/faq.md)
* [⌨️ Comandos](./docs/comandos.md)
* [👩‍💻 Perfis](./docs/perfis.md)
* [🔗 Integração com os outros repositórios](./integracao/README.md) — **opcional**

---

## 📜 Licença

Este projeto está licenciado sob a **Licença SUDOERS**.

---

# ➡️ Comece em [trilha/01_o_job_que_nao_cabe/README.md](./trilha/01_o_job_que_nao_cabe/README.md)
