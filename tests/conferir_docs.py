# -*- coding: utf-8 -*-
"""
Confere se a documentação é consistente. Roda SEM Docker:

    make testar-docs

  1. todo link relativo e âncora interna citados nos .md existem;
  2. todo "make <alvo>" citado existe, e todo e=N é uma etapa (0 a 8);
  3. todo arquivo "pasta/arquivo" citado em código no texto existe;
  4. cada etapa de 1 a 8 tem a pasta trilha/NN_.../README.md.
"""
import os
import re
import sys
from urllib.parse import unquote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, R, F = "\033[92m", "\033[91m", "\033[0m"
erros, n_links, n_make = [], 0, 0


def ler(c):
    with open(os.path.join(RAIZ, c), encoding="utf-8") as fh:
        return fh.read()


def arquivos(ext):
    for raiz, pastas, nomes in os.walk(RAIZ):
        pastas[:] = [p for p in pastas if p not in {".git", "saida", "dados", "diario", "entregas",
                                                     ".ipynb_checkpoints", "__pycache__"}]
        for n in sorted(nomes):
            if n.endswith(ext):
                yield os.path.relpath(os.path.join(raiz, n), RAIZ)


def ancora(titulo):
    t = re.sub(r"[`*]", "", titulo.strip().lower())
    return re.sub(r"[^\w\- ]", "", t).replace(" ", "-")


def ancoras(md):
    return {ancora(t) for t in re.findall(r"^#+ (.*)$", ler(md), re.M)}


_mkfiles = ["Makefile"] + [f for f in ("liga.mk",) if os.path.isfile(os.path.join(RAIZ, f))]
alvos = set()
for _mk in _mkfiles:
    alvos |= set(re.findall(r"^([a-zA-Z0-9_-]+):", ler(_mk), re.M))
etapas = sorted(d for d in os.listdir(os.path.join(RAIZ, "trilha")) if re.match(r"\d\d_", d))
ULTIMA = 8

for i in range(1, ULTIMA + 1):
    pasta = next((d for d in etapas if d.startswith("%02d_" % i)), None)
    if not pasta or not os.path.exists(os.path.join(RAIZ, "trilha", pasta, "README.md")):
        erros.append("falta trilha/%02d_*/README.md" % i)

textos = [(m, ler(m)) for m in arquivos(".md")]

for arq, texto in textos:
    sem_codigo = re.sub(r"```.*?```", "", texto, flags=re.S)
    for alvo in re.findall(r"\]\(([^)\s]+)", sem_codigo):
        if re.match(r"(https?|mailto):", alvo):
            continue
        n_links += 1
        caminho, _, anc = unquote(alvo).partition("#")
        destino = os.path.normpath(os.path.join(os.path.dirname(arq), caminho)) if caminho else arq
        if not os.path.exists(os.path.join(RAIZ, destino)):
            erros.append("%s: link quebrado -> %s" % (arq, alvo))
        elif anc and destino.endswith(".md") and anc not in ancoras(destino):
            erros.append("%s: âncora inexistente -> %s" % (arq, alvo))
    for alvo, resto in re.findall(r"\bmake ([a-z][a-z0-9_-]*)([^\n`|]*)", texto):
        if alvo in ("command", "git"):
            continue
        n_make += 1
        if alvo not in alvos:
            erros.append("%s: make %s não existe" % (arq, alvo))
        for e in re.findall(r"\be=(\d+)", resto):
            if not 0 <= int(e) <= ULTIMA:
                erros.append("%s: etapa %s não existe" % (arq, e))
    for c in re.findall(r"`((?:jobs|gabarito|liga|carga|scripts|docs|trilha|tests|cenarios|respostas|dados|ferramentas)/[\w./-]+\.\w+)`", texto):
        base = c.split("/")[0]
        if base == "dados":
            continue
        if not os.path.exists(os.path.join(RAIZ, c)):
            erros.append("%s: arquivo citado não existe -> %s" % (arq, c))

# a resposta da trilha nao fica no repositorio publico: nem alvo make, nem
# arquivo, nem a oferta dela nos textos
_ALVO = "gabarito"
# quem ja preencheu estes arquivos nao pode te-los mudados (o git pull abortaria):
# a linha antiga que eles trazem continua tolerada, so ela e so neles
_ANTIGAS = {"jobs/atividade_diaria.py": "Travou?    make %s e=1\n" % _ALVO}
# os arquivos que o aluno ja tem ainda citam o atalho antigo: o Makefile responde
# com um aviso e nada mais. O bloco tem de ser exatamente este e o ultimo do
# arquivo (nada entra na receita); qualquer outra regra de gabarito reprova.
_AVISO = ('\n.PHONY: gabarito\ngabarito:\n'
          '\t@echo "O gabarito não vem com o curso. Travou? Leia o Travou? do README."\n')
with open(os.path.join(RAIZ, "Makefile"), encoding="utf-8") as _fh:
    _regras = _fh.read()
if not _regras.endswith(_AVISO):
    erros.append("Makefile: falta o aviso do atalho antigo, sem nada a mais, no fim do arquivo")
_regras = _regras.replace(_AVISO, "\n", 1)
for _mk in sorted(f for f in os.listdir(RAIZ) if f.endswith(".mk")):
    with open(os.path.join(RAIZ, _mk), encoding="utf-8") as _fh:
        _regras += "\n" + _fh.read()
if re.search(r"^(?!\t)[^#\n=]*gabarit[o][^\n=]*:", _regras, re.M):
    erros.append("Makefile: o alvo de gabarito voltou ao curso")
for _pasta, _subs, _nomes in os.walk(RAIZ):
    _subs[:] = [s for s in _subs if s not in (".git", "__pycache__", "saida", "trabalho",
                                              "chamados", "dados", "carga", "tests")]
    for _n in _nomes:
        _rel = os.path.relpath(os.path.join(_pasta, _n), RAIZ).replace(os.sep, "/")
        if _rel.startswith(_ALVO + "/") or _n.startswith(_ALVO):
            erros.append("%s: a resposta da trilha nao fica no repositorio publico" % _rel)
        elif _n.endswith((".md", ".py", ".sh", ".txt", ".ipynb")):
            with open(os.path.join(_pasta, _n), encoding="utf-8", errors="ignore") as _fh:
                if "make " + _ALVO in _fh.read().replace(_ANTIGAS.get(_rel, ""), "", 1):
                    erros.append("%s: oferece make %s" % (_rel, _ALVO))

# a secao de ajuda que o «Travou?» manda ler tem de existir no curso
_titulos, _citadas = set(), []
for _pasta, _subs, _nomes in os.walk(RAIZ):
    _subs[:] = [s for s in _subs if s not in (".git", "__pycache__", "saida", "trabalho",
                                              "chamados", "dados", "tests")]
    for _n in _nomes:
        if not _n.endswith((".md", ".py")):
            continue
        with open(os.path.join(_pasta, _n), encoding="utf-8", errors="ignore") as _fh:
            _txt = _fh.read()
        if _n.endswith(".md"):
            _titulos |= {re.sub(r"^#{1,6}\s+\W*", "", l).strip()
                         for l in _txt.splitlines() if re.match(r"#{1,6}\s", l)}
        _citadas += [(os.path.relpath(os.path.join(_pasta, _n), RAIZ), c)
                     for c in re.findall(r"Leia o «([^»]+)» d[oa] ", _txt)]
for _arq, _nome in _citadas:
    if _nome not in _titulos:
        erros.append("%s: manda ler «%s», que nao e titulo de secao do curso" % (_arq, _nome))

print("links: %d   comandos make: %d   etapas: %d" % (n_links, n_make, len(etapas)))
for e in erros:
    print("%s❌%s %s" % (R, F, e))
if erros:
    sys.exit(1)
print("%s✅ Documentação consistente.%s" % (V, F))
