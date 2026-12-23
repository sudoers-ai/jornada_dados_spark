# -*- coding: utf-8 -*-
"""
Os arquivos que o aluno preenche ficam iguais aos que ele ja tem. Qualquer
mudanca neles (mesmo num comentario) faz o "git pull" de quem ja preencheu ser
abortado, e quem descarta o arquivo para atualizar perde o que escreveu.

    python3 tests/test_arquivos_do_aluno.py
"""
import os
import subprocess

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# arquivo -> objeto git da versao que os alunos ja tem
ARQUIVOS = {
    "jobs/atividade_diaria.py": "e682cea16aec5304d2f07bfb66c07dfb979e2bfa",
}


def git(*args):
    return subprocess.run(["git", "-C", RAIZ] + list(args), stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, universal_newlines=True)


def test_arquivos_do_aluno_nao_mudam():
    if not os.path.exists(os.path.join(RAIZ, ".git")):
        print("sem .git: nada a conferir")
        return
    mudados = [f for f, blob in sorted(ARQUIVOS.items())
               if git("rev-parse", ":" + f).stdout.strip() != blob]
    assert not mudados, ("mudou arquivo que o aluno preenche (o git pull de quem ja "
                         "preencheu aborta): " + ", ".join(mudados))


if __name__ == "__main__":
    try:
        test_arquivos_do_aluno_nao_mudam()
    except AssertionError as e:
        print("❌ %s" % e)
        raise SystemExit(1)
    print("✅ os arquivos que o aluno preenche continuam como ele os tem")
