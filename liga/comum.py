# -*- coding: utf-8 -*-
"""
Funções comuns da disciplina: cores, leitura das SAÍDAS dos seus jobs
(Parquet, com pyarrow) e leitura do DIÁRIO do Spark (o event log).

Nada aqui sobe uma SparkSession: a conferência só LÊ o que os seus jobs
gravaram. Os jobs é que rodam no cluster (make job / make gabarito).
"""
import glob
import json
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# cores do terminal
V = "\033[92m"; A = "\033[93m"; R = "\033[91m"; C = "\033[90m"; N = "\033[1m"; F = "\033[0m"

SAIDA = os.path.join(RAIZ, "saida")
DIARIO = os.path.join(RAIZ, "diario")
BRUTO = os.path.join(RAIZ, "dados", "bruto", "eventos")
MANIFESTO = os.path.join(RAIZ, "dados", "bruto", "manifesto.json")


def milhar(n):
    return "{:,}".format(int(n)).replace(",", ".")


def manifesto():
    with open(MANIFESTO, encoding="utf-8") as fh:
        return json.load(fh)


def arquivos_bruto():
    return sorted(glob.glob(os.path.join(BRUTO, "*.csv")))


# -------------------------------------------------------------- Parquet (saída)
def existe_saida(nome):
    caminho = os.path.join(SAIDA, nome)
    return os.path.isdir(caminho) and bool(glob.glob(os.path.join(caminho, "**", "*.parquet"), recursive=True))


def ler_saida(nome):
    """A saída de um job (uma pasta com part-*.parquet) como uma tabela pyarrow."""
    import pyarrow.dataset as ds
    caminho = os.path.join(SAIDA, nome)
    return ds.dataset(caminho, format="parquet").to_table()


def ler_particionado(caminho_rel):
    """Lê uma pasta particionada (dia=.../part-*.parquet) com a coluna da partição."""
    import pyarrow.dataset as ds
    caminho = os.path.join(RAIZ, caminho_rel)
    return ds.dataset(caminho, format="parquet", partitioning="hive").to_table()


def particoes(caminho_rel):
    """As subpastas dia=... de uma pasta particionada."""
    caminho = os.path.join(RAIZ, caminho_rel)
    return sorted(d for d in glob.glob(os.path.join(caminho, "dia=*")) if os.path.isdir(d))


def arquivos_parquet(nome):
    caminho = os.path.join(SAIDA, nome)
    return sorted(glob.glob(os.path.join(caminho, "**", "*.parquet"), recursive=True))


def soma(tabela, coluna):
    import pyarrow.compute as pc
    return pc.sum(tabela.column(coluna)).as_py() or 0


def linhas(tabela):
    return tabela.num_rows


def colunas(tabela):
    return list(tabela.column_names)


# -------------------------------------------------------------- Diário (event log)
def apps_do_diario():
    """Os jobs que já rodaram, lidos do diário (os que terminaram)."""
    achados = []
    for caminho in glob.glob(os.path.join(DIARIO, "*")):
        if caminho.endswith(".inprogress"):
            continue
        nome = app_nome(caminho)
        if nome:
            achados.append((caminho, nome))
    return achados


def _eventos_do_arquivo(caminho):
    with open(caminho, encoding="utf-8", errors="ignore") as fh:
        for linha in fh:
            linha = linha.strip()
            if linha:
                try:
                    yield json.loads(linha)
                except ValueError:
                    continue


def app_nome(caminho):
    """O nome (appName) de um diário, ou None se não for um diário de app encerrado."""
    nome, encerrou = None, False
    for ev in _eventos_do_arquivo(caminho):
        t = ev.get("Event")
        if t == "SparkListenerApplicationStart":
            nome = ev.get("App Name")
        elif t == "SparkListenerApplicationEnd":
            encerrou = True
    return nome if encerrou else None


def ultimo_app(nome):
    """O diário mais recente do job com aquele appName."""
    melhor, melhor_mtime = None, -1
    for caminho, app in apps_do_diario():
        if app == nome and os.path.getmtime(caminho) > melhor_mtime:
            melhor, melhor_mtime = caminho, os.path.getmtime(caminho)
    return melhor


def tasks_do_app(caminho):
    """Lista de (stage_id, duracao_ms, registros_lidos, registros_shuffle) por task.

    Conta como a Spark UI: só as tasks que terminaram com sucesso, uma por
    partição de cada stage. Tentativas que falharam ou foram mortas, execuções
    especulativas e o mesmo stage rodado de novo não somam (vale a última com
    sucesso de cada par stage + índice).
    """
    por_particao = {}
    for ev in _eventos_do_arquivo(caminho):
        if ev.get("Event") != "SparkListenerTaskEnd":
            continue
        info = ev.get("Task Info", {})
        if info.get("Failed") or info.get("Killed"):
            continue
        m = ev.get("Task Metrics", {}) or {}
        shuffle = (m.get("Shuffle Read Metrics", {}) or {}).get("Total Records Read", 0)
        entrada = (m.get("Input Metrics", {}) or {}).get("Records Read", 0)
        chave = (ev.get("Stage ID"), info.get("Index", info.get("Task ID")))
        por_particao[chave] = (ev.get("Stage ID"), info.get("Duration", 0), entrada, shuffle)
    return list(por_particao.values())


def stages_do_app(caminho):
    """stage_id -> nº de tasks, lido do diário."""
    por_stage = {}
    for sid, _, _, _ in tasks_do_app(caminho):
        por_stage[sid] = por_stage.get(sid, 0) + 1
    return por_stage


def tasks_da_leitura(caminho):
    """Nº de tasks do stage que lê o CSV (o de mais registros lidos), do diário.

    O Spark junta arquivos pequenos na mesma task, então o número NÃO é o de
    arquivos: é o que o aluno vê no primeiro stage do histórico.
    """
    lido = [(ent, n) for n, ent, _shf in stages_resumo(caminho).values() if ent]
    return max(lido)[1] if lido else None


def stages_resumo(caminho):
    """stage_id -> (n_tasks, total_registros_lidos, total_registros_shuffle), do diário.

    Serve às provas dos chamados do dia a dia: distingue um job que embaralha o
    conjunto inteiro de um que não embaralha, e um que lê o arquivo uma vez de
    um que lê várias.
    """
    agg = {}
    for sid, _dur, entrada, shuffle in tasks_do_app(caminho):
        n, ent, shf = agg.get(sid, (0, 0, 0))
        agg[sid] = (n + 1, ent + entrada, shf + shuffle)
    return agg
