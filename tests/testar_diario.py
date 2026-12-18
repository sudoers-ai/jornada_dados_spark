# -*- coding: utf-8 -*-
"""Sentinela: o diario conta as tasks como a Spark UI (so as que deram certo, uma por particao).

    python3 tests/testar_diario.py
"""
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from liga import comum as cm  # noqa: E402


def task(stage, indice, task_id, falhou=False, morta=False, lidos=100, tentativa=0):
    return {"Event": "SparkListenerTaskEnd", "Stage ID": stage, "Stage Attempt ID": tentativa,
            "Task Info": {"Task ID": task_id, "Index": indice, "Failed": falhou, "Killed": morta,
                          "Duration": 10},
            "Task Metrics": {"Input Metrics": {"Records Read": lidos}}}


def main():
    eventos = [{"Event": "SparkListenerApplicationStart", "App Name": "demo"}]
    for i in range(12):                                   # stage 0: 12 particoes
        eventos.append(task(0, i, i))
    eventos.append(task(0, 3, 100, falhou=True, lidos=0))  # tentativa que falhou
    eventos.append(task(0, 3, 101))                        # a mesma particao, de novo, com sucesso
    eventos.append(task(0, 5, 102, morta=True, lidos=0))   # execucao especulativa morta
    eventos.append(task(0, 7, 103))                        # especulativa que tambem terminou
    eventos.append(task(0, 0, 104, tentativa=1))           # o stage rodou de novo
    eventos.append({"Event": "SparkListenerApplicationEnd"})
    with tempfile.NamedTemporaryFile("w", suffix=".log", delete=False, encoding="utf-8") as fh:
        fh.write("\n".join(json.dumps(e) for e in eventos))
        caminho = fh.name
    try:
        tasks = cm.tasks_do_app(caminho)
        assert len(tasks) == 12, "esperava 12 tasks (uma por particao), li %d" % len(tasks)
        assert cm.stages_do_app(caminho) == {0: 12}, cm.stages_do_app(caminho)
        assert cm.tasks_da_leitura(caminho) == 12, cm.tasks_da_leitura(caminho)
        n, lidos, _ = cm.stages_resumo(caminho)[0]
        assert (n, lidos) == (12, 1200), (n, lidos)
    finally:
        os.remove(caminho)
    print("testar_diario: aprovado (so as tasks com sucesso, uma por particao)")


if __name__ == "__main__":
    main()
