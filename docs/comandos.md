# ⌨️ Comandos

> ⬅️ [README principal](../README.md)

Todo `make` é um atalho para comandos `docker`. A lista completa: `make ajuda`.

## Ambiente

| Comando | O que faz |
|---|---|
| `make verificar` | confere Docker, portas e memória antes de subir |
| `make subir` | sobe o cluster e o JupyterLab, e gera os dados na primeira vez |
| `make carregar` | gera os dados (`args=--limpar` refaz do zero) |
| `make status` | onde eu parei? os serviços e cada etapa |
| `make enderecos` | os endereços para abrir no navegador |
| `make derruba` | para os containers (mantém os dados) |
| `make limpar` | para tudo e apaga os dados gerados |
| `make logs s=jupyter` | segue os logs de um serviço |
| `make consertar` | recria os containers sem apagar os dados |
| `make diagnostico` | junta tudo para pedir ajuda |

## Trabalho

| Comando | O que faz |
|---|---|
| `make job j=atividade_diaria` | roda um job seu no cluster |
| `make antes dias=7` | roda o job antigo em pandas (etapa 1) |
| `make historico` | sobe o Spark History Server (a UI dos jobs que já acabaram) |

## Provas

| Comando | O que faz |
|---|---|
| `make conferir e=4` | confere uma etapa, item por item |
| `make conferir` | confere todas |
| `make progresso` | o seu placar na trilha |
| `make gabarito e=4` | roda por você o job pronto da etapa |
| `make refazer e=4` | apaga a sua saída da etapa para refazer |

## Chamados do dia a dia

| Comando | O que faz |
|---|---|
| `make cenarios` | lista os chamados |
| `make cenario c=j1` | abre um chamado (`c=0` desfaz) |
| `make rodar f=chamados/j1.py` | roda o seu job do chamado |
| `make dica c=j1` | a próxima dica |
| `make conferir c=j1` | resolveu? sem estragar o resto? |
