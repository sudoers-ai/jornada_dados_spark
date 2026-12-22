# -*- coding: utf-8 -*-
"""
A prova de cada etapa. Olha o ESTADO (as saídas dos seus jobs e o diário do
Spark), e não o que você digitou.

    make conferir e=4        uma etapa
    make conferir            todas

Os dados e a semente são fixos, então o repositório sabe o número certo de
cada etapa (liga/referencia.json). Se o seu número é outro, o seu job não faz
o que o roteiro pede — e a mensagem dá a pista.
"""
import json
import os
import sys

import liga.comum as cm
from liga.comum import A, C, F, N, R, V, RAIZ
from liga.etapas import DE_RESPOSTA, ETAPAS, JOB, NOME, ULTIMA, roteiro

RESPOSTAS = os.path.join(RAIZ, "respostas")
_REF = None


def ref():
    global _REF
    if _REF is None:
        with open(os.path.join(RAIZ, "liga", "referencia.json"), encoding="utf-8") as fh:
            _REF = json.load(fh)
    return _REF


def resposta(nome):
    """A 1ª linha não-vazia e não-comentário de respostas/<nome>, ou None."""
    caminho = os.path.join(RESPOSTAS, nome)
    try:
        with open(caminho, encoding="utf-8") as fh:
            for linha in fh:
                linha = linha.strip()
                if linha and not linha.startswith("#"):
                    return linha
    except OSError:
        return None
    return None


class Rel:
    def __init__(self):
        self.linhas, self.pend = [], []

    def ok(self, texto):
        self.linhas.append("  %s✅%s %s" % (V, F, texto))

    def erro(self, texto, *detalhes):
        self.pend.append(texto)
        self.linhas.append("  %s❌%s %s" % (R, F, texto))
        for d in detalhes:
            self.linhas.append("       %s" % d)

    def info(self, texto):
        self.linhas.append("  %sℹ️  %s%s" % (C, texto, F))


def travou(etapa):
    """As linhas para quem travou numa etapa, no lugar onde se oferecia a resposta."""
    return ("🧭 Travou? Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve.",
            "Leia o «Se deu errado» da etapa, rode make conferir e=%d para ver o que falta e peça ajuda na Recepção da Liga (o grupo em que você entra pelo link que o Cogno te envia" % etapa,
            "no privado ao entrar na Liga): cole essa saída e marque o Oráculo.",
            "Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.")


def _precisa_saida(rel, nome, etapa):
    if not cm.existe_saida(nome):
        rel.erro("falta a saída saida/%s" % nome,
                 "rode o job desta etapa: make job j=%s" % nome,
                 *travou(etapa))
        return None
    return cm.ler_saida(nome)


def _confere_colunas(rel, t, nome, esperadas):
    faltam = [c for c in esperadas if c not in cm.colunas(t)]
    if faltam:
        rel.erro("saida/%s: faltam as colunas %s" % (nome, ", ".join(faltam)),
                 "a saída tem: %s" % ", ".join(cm.colunas(t)))
        return False
    return True


def _igual(rel, achado, esperado, texto):
    if achado == esperado:
        rel.ok("%s: %s" % (texto, cm.milhar(achado)))
    else:
        rel.erro("%s: deu %s, esperado %s" % (texto, cm.milhar(achado), cm.milhar(esperado)))


def _diario_rodou(rel, appnome, etapa):
    caminho = cm.ultimo_app(appnome)
    if caminho:
        rel.ok("o diário do Spark registra o job '%s' (ele rodou no cluster)" % appnome)
    else:
        rel.erro("o diário não tem nenhum job '%s' encerrado" % appnome,
                 "rode make job j=%s com o cluster no ar" % appnome,
                 *travou(etapa))
    return caminho


# -------------------------------------------------------------------- etapas
def etapa1(rel):
    t = _precisa_saida(rel, "atividade_diaria", 1)
    if t is None:
        return
    if not _confere_colunas(rel, t, "atividade_diaria",
                            ["id_pessoa", "dia", "eventos", "sessoes", "aparelhos", "duracao_ms", "compras"]):
        return
    _igual(rel, cm.linhas(t), ref()["linhas_atividade"], "linhas (uma por cliente e dia)")
    _igual(rel, cm.soma(t, "eventos"), ref()["eventos"], "soma de eventos")
    _igual(rel, cm.soma(t, "compras"), ref()["compras"], "soma de compras")
    _igual(rel, cm.soma(t, "duracao_ms"), ref()["duracao_ms"], "soma da duração (ms)")
    _diario_rodou(rel, "atividade_diaria", 1)


def etapa2(rel):
    if not cm.apps_do_diario():
        rel.erro("o diário está vazio: nenhum job rodou ainda",
                 "faça a etapa 1 (make job j=atividade_diaria) antes")
        return
    r = resposta("02_tasks.txt")
    if r is None:
        rel.erro("escreva a sua resposta em respostas/02_tasks.txt",
                 "quantas tasks teve o 1º stage (a leitura do CSV)? Veja na Spark UI / no histórico")
        return
    try:
        n = int(r.split()[0])
    except ValueError:
        rel.erro("respostas/02_tasks.txt: escreva só o número de tasks (ex.: 12), e li '%s'" % r[:40])
        return
    caminho = cm.ultimo_app("atividade_diaria")
    esperado = cm.tasks_da_leitura(caminho) if caminho else None
    if esperado is None:
        rel.erro("o diário não tem o job 'atividade_diaria' com a leitura do CSV",
                 "faça a etapa 1 (make job j=atividade_diaria) antes")
        return
    arquivos = len(cm.arquivos_bruto())
    if n == esperado:
        rel.ok("a leitura do CSV teve %d tasks para %d arquivos de dia (o Spark junta os arquivos pequenos): "
               "você leu o diário certo" % (n, arquivos))
    else:
        rel.erro("você respondeu %d, e o 1º stage (a leitura do CSV) teve %d tasks" % (n, esperado),
                 "olhe a coluna Tasks do primeiro stage no make historico; o Spark junta vários arquivos "
                 "pequenos na mesma task, então não é um por arquivo")


def etapa3(rel):
    rel_caminho = "dados/parquet/eventos"
    caminho = os.path.join(RAIZ, rel_caminho)
    if not os.path.isdir(caminho):
        rel.erro("falta a pasta %s" % rel_caminho,
                 "rode o job desta etapa: make job j=para_parquet",
                 *travou(3))
        return
    parts = cm.particoes(rel_caminho)
    _igual(rel, len(parts), ref()["dias"], "partições dia=... (uma por dia)")
    try:
        t = cm.ler_particionado(rel_caminho)
    except Exception as e:                       # noqa: BLE001
        rel.erro("não consegui ler o Parquet particionado: %s" % str(e).splitlines()[0][:120])
        return
    _igual(rel, cm.linhas(t), ref()["eventos"], "linhas no total (mesmo que o CSV)")
    import pyarrow as pa
    tipo = t.schema.field("ts").type if "ts" in cm.colunas(t) else None
    if tipo is not None and pa.types.is_timestamp(tipo):
        rel.ok("a coluna ts foi gravada como timestamp (esquema explícito, não texto)")
    else:
        rel.erro("a coluna ts não ficou como timestamp (tipo: %s)" % tipo,
                 "passe um esquema na leitura do CSV, em vez de deixar tudo como texto")


def etapa4(rel):
    t = _precisa_saida(rel, "features", 4)
    if t is None:
        return
    if not _confere_colunas(rel, t, "features", ["id_pessoa", "dia", "eventos", "soma_eventos_7d"]):
        return
    _igual(rel, cm.linhas(t), ref()["linhas_atividade"], "linhas (uma por cliente e dia)")
    _igual(rel, cm.soma(t, "eventos"), ref()["eventos"], "soma de eventos (não mudou)")
    _igual(rel, cm.soma(t, "soma_eventos_7d"), ref()["soma_eventos_7d_total"],
           "soma da janela de 7 dias (soma_eventos_7d)")


def etapa5(rel):
    t = _precisa_saida(rel, "por_uf", 5)
    if t is None:
        return
    if not _confere_colunas(rel, t, "por_uf", ["uf", "eventos"]):
        return
    achado = {row["uf"]: row["eventos"] for row in t.to_pylist()}
    esperado = ref()["por_uf"]
    if achado == esperado:
        rel.ok("eventos por UF conferem: " + ", ".join("%s=%s" % (k, cm.milhar(v)) for k, v in sorted(esperado.items())))
    else:
        rel.erro("eventos por UF não batem", "deu: %s" % achado, "esperado: %s" % esperado)
    _igual(rel, cm.soma(t, "eventos"), ref()["eventos"], "soma de eventos (todas as UFs)")


def etapa6(rel):
    t = _precisa_saida(rel, "resumo_mensal", 6)
    if t is None:
        return
    if not _confere_colunas(rel, t, "resumo_mensal", ["mes", "eventos", "compras"]):
        return
    achado = {str(row["mes"])[:7]: row["eventos"] for row in t.to_pylist()}
    esperado = ref()["por_mes"]
    if achado == esperado:
        rel.ok("eventos por mês conferem (%d meses)" % len(esperado))
    else:
        rel.erro("eventos por mês não batem", "deu: %s" % achado, "esperado: %s" % esperado)
    _igual(rel, cm.soma(t, "eventos"), ref()["eventos"], "soma de eventos")
    _igual(rel, cm.soma(t, "compras"), ref()["compras"], "soma de compras")
    n_arq = len(cm.arquivos_parquet("resumo_mensal"))
    if n_arq <= 4:
        rel.ok("a saída tem %d arquivo(s) Parquet: sem arquivos minúsculos" % n_arq)
    else:
        rel.erro("a saída tem %d arquivos Parquet para %d meses: arquivos demais" % (n_arq, len(esperado)),
                 "junte as partições de saída (coalesce) antes de gravar")


def etapa7(rel):
    t = _precisa_saida(rel, "por_cliente", 7)
    if t is None:
        return
    if not _confere_colunas(rel, t, "por_cliente", ["id_pessoa", "eventos"]):
        return
    _igual(rel, cm.soma(t, "eventos"), ref()["eventos"], "soma de eventos (todos os clientes)")
    linha = {row["id_pessoa"]: row["eventos"] for row in t.to_pylist()}
    pid, pev = ref()["parceiro_id"], ref()["parceiro_eventos"]
    if linha.get(pid) == pev:
        rel.ok("o cliente %d (o parceiro) aparece com %s eventos, como esperado" % (pid, cm.milhar(pev)))
    else:
        rel.erro("o cliente %d (o parceiro) deu %s eventos, esperado %s"
                 % (pid, cm.milhar(linha.get(pid) or 0), cm.milhar(pev)))
    _relatar_skew(rel, "por_cliente")


def _relatar_skew(rel, appnome):
    caminho = cm.ultimo_app(appnome)
    if not caminho:
        return
    tasks = cm.tasks_do_app(caminho)
    por_stage = {}
    for sid, dur, ent, shf in tasks:
        por_stage.setdefault(sid, []).append(shf or ent)
    if not por_stage:
        return
    sid = max(por_stage, key=lambda s: sum(por_stage[s]))
    vals = sorted(por_stage[sid])
    if len(vals) < 2 or vals[-1] == 0:
        return
    import statistics
    mediana = statistics.median(vals) or 1
    razao = vals[-1] / mediana
    rel.info("diário: no stage mais pesado, a maior task leu %sx a mediana (%s registros)"
             % (("%.1f" % razao), cm.milhar(vals[-1])))


def etapa8(rel):
    if not cm.apps_do_diario():
        rel.erro("o diário está vazio: rode os jobs da etapa antes de diagnosticar")
        return
    r = resposta("08_causa.txt")
    if r is None:
        rel.erro("escreva a causa do gargalo em respostas/08_causa.txt",
                 "uma palavra: shuffle, leitura, memoria ou juncao")
        return
    escolha = r.split()[0].strip().lower()
    certo = ref()["etapa8_causa"]
    if escolha == certo:
        rel.ok("a causa do gargalo que você apontou (%s) é a certa" % certo)
    else:
        rel.erro("a causa que você apontou (%s) não é a do job doente" % escolha,
                 "meça cada hipótese no diário (leitura, shuffle, memória, junção) e descarte as que não mudam o tempo")


_FUNC = {1: etapa1, 2: etapa2, 3: etapa3, 4: etapa4, 5: etapa5, 6: etapa6, 7: etapa7, 8: etapa8}


def examinar(n):
    """(linhas_do_relatorio, pendencias) de uma etapa (1 a 8)."""
    rel = Rel()
    try:
        _FUNC[n](rel)
    except FileNotFoundError:
        rel.erro("não achei a referência (liga/referencia.json). Rode: make carregar")
    except Exception as e:                       # noqa: BLE001
        rel.erro("a conferência parou: %s" % (str(e).splitlines() or [repr(e)])[0][:140])
    return rel.linhas, rel.pend


def conferiu(n):
    _, pend = examinar(n)
    return not pend


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "todas"
    from liga.trilha import cmd_conferir
    if arg in ("", "todas"):
        return 0 if all(cmd_conferir(n) == 0 for n in range(1, ULTIMA + 1)) else 1
    return cmd_conferir(int(arg))


if __name__ == "__main__":
    raise SystemExit(main())
