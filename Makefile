# ==========================================================================
# Liga Sudoers - Processamento distribuído com Spark - atalhos
#
#   make ajuda      lista tudo
#
# Todo `make` corresponde a comandos `docker` (veja docs/comandos.md).
#
# Dois atalhos acompanham a trilha inteira:
#   make status          onde eu parei?  (os servicos e o resumo de cada etapa)
#   make conferir e=N    fiz certo?      (uma etapa, item por item)
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash
DC    := docker compose
NO_JUPYTER := $(DC) exec -T jupyter
PY    := $(NO_JUPYTER) python3

# as pecas comuns da familia (imagens + momento): instalar, atualizar,
# restaurar-momento, conferir-momento, liga-momento-instalado. Esta disciplina
# nao tem banco: o momento (a base canonica) vem num volume pela imagem
# liga-dados; o cluster le dele para GERAR o clickstream. Por isso o "banco"
# aponta o servico liga-dados e o momento e lido/conferido pelo momento_loader.
LIGA_SERVICO_BANCO := liga-dados
LIGA_VOLUME_BANCO  := momento
LIGA_CMD_MOMENTO   := $(DC) exec -T jupyter sh -c 'ls /momento 2>/dev/null | head -1'
LIGA_CMD_CONFERIR  := $(DC) exec -T jupyter python3 -c "from gerador.momento_loader import diretorio_do_momento; import sys; sys.exit(0 if diretorio_do_momento() else 1)"
include liga.mk

# os containers rodam com o seu usuario (os arquivos salvos ficam seus)
export UID := $(shell id -u)
export GID := $(shell id -g)

# o Spark precisa que o UID dos containers exista em /etc/passwd (no runner e
# 1001, fora da imagem). Com UID 1000 vale ferramentas/.passwd (versionado);
# com outro UID o scripts/passwd.sh gera ferramentas/.passwd.local. O erro dele
# aparece na tela (nao e engolido); sem resposta, o compose cai no padrao.
export PASSWD_ARQ := $(shell RUNUID=$(UID) RUNGID=$(GID) bash scripts/passwd.sh)
$(shell [ -f .env ] || cp .env.example .env 2>/dev/null)
-include .env
export PORTA_MASTER PORTA_JUPYTER PORTA_UI PORTA_HISTORICO

.PHONY: ajuda verificar instalar subir carregar status derruba limpar logs consertar diagnostico \
        enderecos job antes historico conferir progresso refazer testar-trilha testar-docs \
        cenario dica cenarios rodar testar-cenarios testar-sem-solucao testar-com-solucao

ajuda:  ## mostra esta ajuda
	@echo ""
	@echo "  Liga Sudoers - Processamento distribuído com Spark"
	@echo "  ---------------------------------------------------------------"
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-16s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "  Etapas do make conferir e=N: 0 ambiente, 1 o job que não cabe, 2 jobs, stages e tasks,"
	@echo "  3 ler e escrever, 4 transformações e janelas, 5 junções, 6 partições, cache e AQE,"
	@echo "  7 o cliente que trava o job, 8 a análise de gargalo"
	@echo "  Chamados do dia a dia (depois da trilha): make cenarios"
	@echo ""

# ---------------------------------------------------------------- ambiente
verificar:   ## confere Docker, portas e memoria ANTES de subir
	@bash scripts/verificar.sh

subir: .liga.lock liga-aviso ## sobe o cluster Spark e o JupyterLab, e gera os dados na primeira vez
	$(DC) up -d
	@echo "aguardando os containers ficarem prontos..."
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh
	@$(MAKE) --no-print-directory enderecos
	@echo "  Primeira vez? Continue em trilha/01_o_job_que_nao_cabe/README.md"
	@echo "  Voltando?     make status mostra onde você parou"
	@echo ""

carregar:    ## gera os dados (args=--limpar apaga e gera de novo)
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh $(args)

status:      ## onde eu parei? os servicos e o que ja foi feito em cada etapa
	@bash scripts/status.sh

enderecos:   ## mostra os enderecos para abrir no navegador
	@echo ""
	@echo "  JupyterLab        http://localhost:$${PORTA_JUPYTER:-9321}"
	@echo "  Spark (master)    http://localhost:$${PORTA_MASTER:-9320}"
	@echo "  Spark UI do job   http://localhost:$${PORTA_UI:-9322}   (só enquanto um job roda)"
	@echo ""

derruba:     ## para os containers (MANTEM os dados e o seu trabalho)
	$(DC) down

limpar:      ## para tudo e APAGA os dados, as saídas e o diário (os seus jobs continuam)
	@SIM=$(SIM) bash scripts/limpar.sh

logs:        ## segue os logs de um servico (make logs s=jupyter)
	$(DC) logs -f $(s)

consertar:   ## recria os containers (NAO apaga os dados)
	$(DC) up -d --force-recreate
	@bash scripts/esperar.sh

diagnostico: ## junta tudo que o instrutor precisa para te ajudar
	@bash scripts/diagnostico.sh

# --------------------------------------------------------------- trabalho
job:         ## roda um job seu no cluster (make job j=atividade_diaria)
	@test -n "$(j)" || (echo "uso: make job j=<nome do arquivo em jobs/, sem .py>" && exit 1)
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) spark-submit jobs/$(j).py $(args)

antes:       ## roda o job antigo em pandas, na máquina de 1 GB (make antes dias=7)
	@$(DC) run --rm antes python3 antes/atividade_diaria.py $(dias) || { c=$$?; [ $$c -eq 137 ] && echo "  Killed: o job estourou a memória da máquina de 1 GB. É isto que o Spark resolve."; exit $$c; }

historico:   ## sobe o Spark History Server (a UI dos jobs que já acabaram)
	@$(DC) --profile historico up -d historico
	@bash scripts/esperar.sh
	@echo "  Histórico dos jobs: http://localhost:$${PORTA_HISTORICO:-9323}"

# ---------------------------------------------------------------- provas
conferir:    ## fiz certo? uma etapa (e=3) ou um chamado (c=j1)
	@bash scripts/esperar.sh
	@if [ -n "$(c)" ]; then $(PY) -m liga.cenarios conferir "$(c)"; else $(PY) -m liga.trilha conferir $(e); fi

progresso:   ## o seu placar: o que já está pronto na trilha
	@bash scripts/esperar.sh
	@$(PY) -m liga.trilha status

refazer:     ## apaga a sua saída de uma etapa para refazer (make refazer e=4)
	@test -n "$(e)" || (echo "uso: make refazer e=<numero da etapa>" && exit 1)
	@$(PY) -m liga.refazer $(e)

# -------------------------------------------------------------- manutencao
testar-trilha: ## (manutencao) confere a trilha inteira (completa so via testar-com-solucao)
	@bash scripts/esperar.sh
	@$(PY) tests/testar_trilha.py $(args)

testar-docs: ## (manutencao) sentinela da familia + links, alvos make e arquivos citados + aviso do momento
	@python3 checar_familia.py
	@python3 tests/conferir_docs.py
	@python3 tests/test_conferir_numero.py
	@python3 tests/test_arquivos_do_aluno.py
	@python3 tests/test_aviso_gabarito.py
	@python3 tests/test_recusa.py
	@$(DC) run --rm --no-deps -T jupyter python3 tests/testar_aviso_momento.py
	@$(MAKE) --no-print-directory conferir-videos

# ---------------------------------------------------------- chamados do dia a dia
cenario:     ## abre um chamado do dia a dia (make cenario c=j1); c=0 desfaz os abertos
	@test -n "$(c)" || (echo "uso: make cenario c=j1   (c=0 desfaz os abertos; a lista: make cenarios)" && exit 1)
	@bash scripts/esperar.sh
	@$(PY) -m liga.cenarios abrir "$(c)"

dica:        ## a proxima dica de um chamado (make dica c=j1)
	@test -n "$(c)" || (echo "uso: make dica c=j1" && exit 1)
	@$(PY) -m liga.cenarios dica "$(c)"

cenarios:    ## os chamados do dia a dia: abertos, resolvidos e as dicas vistas
	@$(PY) -m liga.cenarios listar

rodar:       ## roda um job seu no cluster (make rodar f=chamados/j1.py)
	@test -n "$(f)" || (echo "uso: make rodar f=chamados/j1.py" && exit 1)
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) spark-submit $(f)

testar-cenarios: ## (manutencao) abre, reprova e desfaz cada chamado; s=PASTA testa tambem as solucoes
	@bash scripts/esperar.sh
	@rm -rf saida/solucoes; if [ -n "$(s)" ]; then mkdir -p saida && cp -r "$(s)" saida/solucoes; fi
	@$(NO_JUPYTER) python3 tests/testar_cenarios.py $(if $(s),--solucoes saida/solucoes); r=$$?; rm -rf saida/solucoes; exit $$r

# -------------------------------------------------------- provas (publico/privado)
# A etapa 3 (para_parquet) e pre-requisito do chamado p2 (le dados/parquet): sem a
# saida dela (prova publica) o p2 e pulado; a prova com solucao o testa.
testar-sem-solucao: ## (prova publica) etapas e chamados reprovam sem nada feito + docs
	@[ "$$CI" = "true" ] || [ "$$SIM" = "1" ] || { \
	  echo ""; \
	  echo "  Este teste apaga o seu trabalho:"; \
	  echo "  apaga as pastas dos seus chamados em saida/."; \
	  echo "  Para rodar mesmo assim: SIM=1 make testar-sem-solucao"; \
	  echo ""; exit 1; }
	@$(MAKE) --no-print-directory subir
	@bash scripts/esperar.sh
	@$(PY) tests/testar_trilha.py --so-reprova
	@$(NO_JUPYTER) python3 tests/testar_cenarios.py
	@$(MAKE) --no-print-directory testar-docs

testar-com-solucao: subir ## (prova privada) aplica as solucoes: aprovam, e as erradas reprovam (SOLUCOES=<pasta>)
	@test -n "$(SOLUCOES)" || (echo "uso: make testar-com-solucao SOLUCOES=<pasta das solucoes>" && exit 1)
	@test -d "$(SOLUCOES)" || { echo "  A pasta das solucoes nao existe: $(SOLUCOES)"; exit 1; }
	@bash scripts/esperar.sh
	@bash scripts/trilha_privada.sh "$(SOLUCOES)" $(PY) tests/testar_trilha.py
	@rm -rf saida/solucoes; mkdir -p saida && cp -r "$(SOLUCOES)" saida/solucoes
	@$(NO_JUPYTER) python3 tests/testar_cenarios.py --solucoes saida/solucoes; r=$$?; rm -rf saida/solucoes; exit $$r

# atalho antigo, ainda citado em arquivos que o aluno ja tem: so avisa. Fica por ultimo.
.PHONY: gabarito
gabarito:
	@echo "O gabarito não vem com o curso. Travou? Leia o Travou? do README."
