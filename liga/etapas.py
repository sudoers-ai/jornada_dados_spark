# -*- coding: utf-8 -*-
"""A trilha: número da etapa, nome, pasta do roteiro e o job que a resolve.

Etapa 0 é o ambiente (não conta na nota). As etapas 1 a 8 contam.
As etapas 2 e 8 são de leitura/diagnóstico: a prova é uma RESPOSTA que só
você grava (em respostas/), e não um job que grava uma saída em Parquet.
"""

# (número, nome curto, pasta em trilha/, nome do job em jobs/ e gabarito/)
ETAPAS = [
    (0, "Ambiente",                   "",                            None),
    (1, "O job que não cabe",         "01_o_job_que_nao_cabe",       "atividade_diaria"),
    (2, "Jobs, stages e tasks",       "02_jobs_stages_tasks",        None),
    (3, "Ler e escrever",             "03_ler_e_escrever",           "para_parquet"),
    (4, "Transformações e janelas",   "04_transformacoes_e_janelas", "features"),
    (5, "Junções",                    "05_juncoes",                  "por_uf"),
    (6, "Partições, cache e AQE",     "06_particoes_cache_aqe",      "resumo_mensal"),
    (7, "O cliente que trava o job",  "07_cliente_que_trava",        "por_cliente"),
    (8, "A análise de gargalo",       "08_analise_de_gargalo",       None),
]

ULTIMA = max(n for n, _, _, _ in ETAPAS)
NOME = {n: nome for n, nome, _, _ in ETAPAS}
PASTA = {n: pasta for n, _, pasta, _ in ETAPAS}
JOB = {n: job for n, _, _, job in ETAPAS}
# etapas que produzem uma saída em Parquet (as de job), e as de resposta escrita
COM_JOB = [n for n in JOB if JOB[n]]
DE_RESPOSTA = [2, 8]


def roteiro(n):
    return "README.md" if n == 0 else "trilha/%s/README.md" % PASTA[n]
