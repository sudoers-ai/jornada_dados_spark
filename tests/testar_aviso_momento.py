# -*- coding: utf-8 -*-
"""Sentinela: sem o momento no volume, o aviso ao aluno e honesto e os dados do curso sao os mesmos.

    python3 tests/testar_aviso_momento.py

O curso nao tem banco, entao o aviso nao pode mandar rodar o make conferir-momento
(que responde sobre um banco fora do ar). Ele diz que os dados gerados aqui tem os
mesmos numeros: com o momento montado (LIGA_MOMENTO_DIR), o teste confere isso
tambem. Precisa do Faker; no ambiente do curso:

    docker compose exec -T jupyter python3 tests/testar_aviso_momento.py
"""
import contextlib
import io
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gerador import eventos as ev          # noqa: E402
from gerador import momento_loader as ml  # noqa: E402


# o que o clickstream (gerador/eventos.py) tira do universo
CADASTRO = ("modelo", "uf", "device", "anel_device", "anel_modelo", "em_anel", "categoria", "geo")


def obter(pasta, criar=ml.obter_universo, **k):
    antes = os.environ.get("LIGA_MOMENTO_DIR")
    os.environ["LIGA_MOMENTO_DIR"] = pasta
    saida = io.StringIO()
    try:
        with contextlib.redirect_stdout(saida):
            u = criar(**k)
    finally:
        os.environ.pop("LIGA_MOMENTO_DIR")
        if antes is not None:
            os.environ["LIGA_MOMENTO_DIR"] = antes
    return u, saida.getvalue()


def main():
    montado = ml.diretorio_do_momento()
    with tempfile.TemporaryDirectory() as vazia:
        gerado, aviso = obter(vazia, ev.Cadastro)
        assert "AVISO" in aviso, "gerou calado, sem avisar"
        assert "conferir-momento" not in aviso, "manda rodar um comando que nao serve neste curso: " + aviso.strip()
        assert "mesmos números" in aviso, aviso
        _, outro = obter(vazia, n_pedidos=100)
        assert "AVISO" not in outro, "com outro tamanho, o momento nem seria usado"
    if not montado:
        print("testar_aviso_momento: aprovado (momento nao montado: a comparacao dos dados foi pulada)")
        return
    pronto, _ = obter(montado, ev.Cadastro)
    for nome in CADASTRO:
        assert getattr(gerado, nome).tolist() == getattr(pronto, nome).tolist(), "%s: o gerado difere do momento" % nome
    print("testar_aviso_momento: aprovado (aviso certo, e o cadastro gerado e o do momento)")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as e:
        print("testar_aviso_momento: REPROVADO: %s" % e)
        sys.exit(1)
