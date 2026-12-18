# -*- coding: utf-8 -*-
"""
Gera o clickstream em dados/bruto/eventos, um CSV por dia, e o manifesto com
a resposta certa de cada dia. Voce nao roda este arquivo direto: ele e
chamado pelo `make subir` e pelo `make carregar`.
"""
import json
import os
import shutil
import sys
import time
from multiprocessing import Pool

from pyarrow import csv

from gerador import eventos as ev
from gerador.liga_sudoers_gen import UF_LEGITIMAS

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRUTO = os.path.join(RAIZ, "dados", "bruto")
PASTA = os.path.join(BRUTO, "eventos")
MANIFESTO = os.path.join(BRUTO, "manifesto.json")
DIM = os.path.join(RAIZ, "dados", "dim")
_CADASTRO = None


def gerar_dim():
    """A dimensão de clientes (pequena): id_pessoa -> UF. É o lado pequeno da
    junção da etapa 5 (broadcast). Determinística, como o resto."""
    import csv as _csv
    os.makedirs(DIM, exist_ok=True)
    c = ev.Cadastro()
    caminho = os.path.join(DIM, "pessoas.csv")
    with open(caminho, "w", encoding="utf-8", newline="") as fh:
        w = _csv.writer(fh)
        w.writerow(["id_pessoa", "uf"])
        for i in range(1, ev.CLIENTES_NO_FIM + 1):
            w.writerow([i, UF_LEGITIMAS[int(c.uf[i])]])
    return caminho


def _preparar():
    global _CADASTRO
    _CADASTRO = ev.Cadastro()


def _gerar(dia):
    e = ev.eventos_do_dia(dia, _CADASTRO)
    destino = os.path.join(PASTA, ev.data(dia).strftime("%Y-%m-%d") + ".csv")
    csv.write_csv(ev.tabela(dia, e), destino, csv.WriteOptions(quoting_style="none"))
    return dict(ev.resumo(dia, e), bytes=os.path.getsize(destino))


def main():
    if os.path.exists(MANIFESTO) and "--limpar" not in sys.argv:
        print("\033[92m✅ Os dados já estão gerados.\033[0m Nada foi alterado.")
        print("   Para apagar e gerar de novo: make carregar args=--limpar")
        return
    print("Gerando 180 dias de clickstream da Liga Sudoers...")
    inicio = time.time()
    shutil.rmtree(BRUTO, ignore_errors=True)
    os.makedirs(PASTA)
    gerar_dim()
    dias = []
    with Pool(min(4, os.cpu_count() or 1), initializer=_preparar) as pool:
        for r in pool.imap(_gerar, range(ev.DIAS)):
            dias.append(r)
            if len(dias) % 30 == 0:
                print("  %3d dias · %5.1f milhões de eventos" % (len(dias), sum(d["eventos"] for d in dias) / 1e6))
    total = {k: sum(d[k] for d in dias) for k in dias[0] if k != "dia"}
    with open(MANIFESTO, "w", encoding="utf-8") as fh:
        json.dump({"semente": ev.SEMENTE, "dias": dias, "total": total}, fh, indent=1)
    print("\033[92m✅ %s eventos, %.1f GB em %d arquivos\033[0m (%.0fs)"
          % (format(total["eventos"], ",d").replace(",", "."), total["bytes"] / 1e9, len(dias), time.time() - inicio))


if __name__ == "__main__":
    main()
