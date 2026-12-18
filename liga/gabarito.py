# -*- coding: utf-8 -*-
"""
make gabarito e=N   roda por você o job pronto da etapa N (ou grava a resposta,
                    nas etapas de leitura 2 e 8).
make refazer  e=N   apaga a sua saída da etapa N para refazer do zero.

É o escape de quando você travou: o gabarito faz a etapa passar. Nos chamados
do dia a dia (make conferir c=...), o gabarito NÃO vale - lá o problema é seu.
"""
import glob
import os
import shutil
import subprocess
import sys

from liga.comum import C, F, N, R, V, RAIZ, tasks_da_leitura, ultimo_app
from liga.etapas import DE_RESPOSTA, JOB, ULTIMA

SPARK_SUBMIT = os.environ.get("SPARK_SUBMIT") or "spark-submit"
RESPOSTAS = os.path.join(RAIZ, "respostas")


def _submit(job):
    caminho = os.path.join(RAIZ, "gabarito", job + ".py")
    print("  %s▶%s  spark-submit gabarito/%s.py" % (N, F, job))
    r = subprocess.run([SPARK_SUBMIT, caminho], cwd=RAIZ)
    return r.returncode


def _tem_diario(appnome):
    from liga.comum import ultimo_app
    return ultimo_app(appnome) is not None


def _escrever_resposta(nome, conteudo):
    os.makedirs(RESPOSTAS, exist_ok=True)
    with open(os.path.join(RESPOSTAS, nome), "w", encoding="utf-8") as fh:
        fh.write(conteudo + "\n")
    print("  %s✅%s respostas/%s preenchido com a resposta certa." % (V, F, nome))


def gabarito(n):
    if n == 0:
        print("  A etapa 0 é só o ambiente: make subir.")
        return 0
    if n == 2:
        if not _tem_diario("atividade_diaria"):
            print("  (a etapa 2 lê o diário da etapa 1; rodando a etapa 1 antes...)")
            if _submit("atividade_diaria") != 0:
                return 1
        _escrever_resposta("02_tasks.txt", str(tasks_da_leitura(ultimo_app("atividade_diaria"))))
        return 0
    if n == 8:
        _escrever_resposta("08_causa.txt", "shuffle")
        return 0
    job = JOB.get(n)
    if not job:
        print("%s❌ Não conheço a etapa %s.%s" % (R, n, F))
        return 1
    return _submit(job)


def refazer(n):
    job = JOB.get(n)
    alvos = []
    if job:
        alvos.append(os.path.join(RAIZ, "saida", job))
    if n == 3:
        alvos.append(os.path.join(RAIZ, "dados", "parquet", "eventos"))
    if n in DE_RESPOSTA:
        print("  A etapa %d é de resposta escrita: edite respostas/ e confira de novo." % n)
        return 0
    for alvo in alvos:
        shutil.rmtree(alvo, ignore_errors=True)
    print("  %s✅%s saída da etapa %d apagada. Refaça com: make job (ou make gabarito e=%d)." % (V, F, n, n))
    return 0


def main(argv):
    if argv[:1] == ["--refazer"]:
        return refazer(int(argv[1]))
    if len(argv) == 1 and argv[0].isdigit() and 0 <= int(argv[0]) <= ULTIMA:
        return gabarito(int(argv[0]))
    print("uso: python -m liga.gabarito N   |   python -m liga.gabarito --refazer N")
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
