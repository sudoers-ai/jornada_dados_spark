# -*- coding: utf-8 -*-
"""
Gera liga/referencia.json: a RESPOSTA CERTA de cada etapa, calculada direto do
gerador (determinístico, semente 42), SEM Spark. O make conferir compara a sua
saída com estes números. Rode com: make referencia  (ou python3 scripts/gerar_referencia.py)
"""
import json
import os
from collections import defaultdict

import numpy as np

from gerador import eventos as ev

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JANELA = 7  # etapa 4: soma dos eventos nas 7 últimas linhas (dias) do cliente


def main():
    from gerador.liga_sudoers_gen import UF_LEGITIMAS
    c = ev.Cadastro()
    uf_nome = np.array(UF_LEGITIMAS)

    eventos_total = 0
    compras_total = 0
    duracao_total = 0
    por_uf = defaultdict(int)
    por_mes = defaultdict(int)
    parceiro_eventos = 0
    # atividade[pessoa] = lista de (data_ordinal, eventos_do_dia)
    serie = defaultdict(list)
    linhas = 0

    for dia in range(ev.DIAS):
        e = ev.eventos_do_dia(dia, c)
        pessoa = e["id_pessoa"]
        ts = e["ts"]
        datas = ts.astype("datetime64[D]")
        n = len(pessoa)
        eventos_total += n
        compras_total += int((e["tipo_evento"] == "compra").sum())
        duracao_total += int(e["duracao_ms"].sum())
        # grupos (pessoa, data) deste arquivo
        chave = pessoa.astype(np.int64) * 100000 + datas.astype("int64")
        uni, inv, cont = np.unique(chave, return_inverse=True, return_counts=True)
        linhas += len(uni)
        # para cada grupo, a pessoa e a data
        primeiro = np.zeros(len(uni), dtype=np.int64)
        primeiro[inv[::-1]] = np.arange(n)[::-1]
        g_pessoa = pessoa[primeiro]
        g_data = datas[primeiro]
        for p, d, qt in zip(g_pessoa.tolist(), g_data.astype("int64").tolist(), cont.tolist()):
            por_uf[uf_nome[c.uf[p]]] += qt
            mes = str(np.datetime64(d, "D").astype("datetime64[M]"))
            por_mes[mes] += qt
            if p == ev.ID_PARCEIRO:
                parceiro_eventos += qt
            serie[p].append((d, qt))

    # etapa 4: soma dos eventos nas JANELA últimas linhas de cada cliente, ordenado por dia
    soma7_total = 0
    for p, pares in serie.items():
        pares.sort()
        vals = [q for _, q in pares]
        acc = 0
        janela = []
        for v in vals:
            janela.append(v)
            if len(janela) > JANELA:
                janela.pop(0)
            soma7_total += sum(janela)

    ref = {
        "semente": ev.SEMENTE,
        "dias": ev.DIAS,
        "linhas_atividade": int(linhas),
        "eventos": int(eventos_total),
        "compras": int(compras_total),
        "duracao_ms": int(duracao_total),
        "soma_eventos_7d_total": int(soma7_total),
        "por_uf": {k: int(v) for k, v in sorted(por_uf.items())},
        "meses": sorted(por_mes.keys()),
        "por_mes": {k: int(v) for k, v in sorted(por_mes.items())},
        "parceiro_id": int(ev.ID_PARCEIRO),
        "parceiro_eventos": int(parceiro_eventos),
        "etapa8_causa": "shuffle",
    }
    destino = os.path.join(RAIZ, "liga", "referencia.json")
    with open(destino, "w", encoding="utf-8") as fh:
        json.dump(ref, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print("escrito:", destino)
    print(json.dumps({k: ref[k] for k in ("linhas_atividade", "eventos", "compras",
          "soma_eventos_7d_total", "por_uf", "meses", "parceiro_eventos")}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
