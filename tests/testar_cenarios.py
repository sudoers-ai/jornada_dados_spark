# -*- coding: utf-8 -*-
"""
Testa os chamados do dia a dia (cenarios/), do jeito que o aluno faria.
Ferramenta de quem mantém o repositório (precisa do cluster no ar):

    make testar-cenarios            abre, roda o script quebrado, reprova e desfaz cada chamado
    make testar-cenarios s=PASTA    e roda PASTA/j1.py como chamados/j1.py (passa), e cada PASTA/j1.erradaN.py (reprova)

As soluções NÃO ficam neste repositório, que é público. O estado do aluno
(.cenarios.json e chamados/) é guardado e devolvido no fim.
"""
import contextlib
import glob
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import cenarios                          # noqa: E402
from liga.comum import R, V, F, C                  # noqa: E402

ANSI = re.compile(r"\x1b\[[0-9;]*m")
SPARK_SUBMIT = os.environ.get("SPARK_SUBMIT") or "spark-submit"


def rodar(*args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        codigo = cenarios.main(list(args))
    linhas = [l.strip() for l in ANSI.sub("", buf.getvalue()).splitlines() if l.strip()]
    return codigo, (linhas[-1] if linhas else "")


def resto_fora_dos_chamados():
    """O que existe em saida/ e dados/ que NÃO é de chamado (o 'resto' da trilha)."""
    itens = set()
    for base in ("saida", "dados"):
        d = os.path.join(RAIZ, base)
        if os.path.isdir(d):
            for nome in os.listdir(d):
                if base == "saida" and re.match(r"[jps]\d_", nome):
                    continue
                if base == "dados" and nome == "chamados":
                    continue
                itens.add(base + "/" + nome)
    return itens


def submeter(caminho, c):
    """A solução vira o arquivo do aluno e roda no cluster, como o make rodar."""
    destino = os.path.join(cenarios.TRABALHO, c + ".py")
    os.makedirs(cenarios.TRABALHO, exist_ok=True)
    shutil.copyfile(caminho, destino)
    p = subprocess.run([SPARK_SUBMIT, destino], cwd=RAIZ, capture_output=True, text=True)
    return p.returncode, (p.stderr.strip().splitlines() or [""])[-1][:160]


def main():
    solucoes = sys.argv[sys.argv.index("--solucoes") + 1] if "--solucoes" in sys.argv else None
    guarda = tempfile.mkdtemp()
    for nome in (".cenarios.json", "chamados"):
        origem = os.path.join(RAIZ, nome)
        if os.path.isdir(origem):
            shutil.copytree(origem, os.path.join(guarda, nome))
        elif os.path.isfile(origem):
            shutil.copy2(origem, guarda)

    erros = []

    def falhou(c, texto):
        erros.append("%s: %s" % (c, texto))
        print("  %s❌ %s: %s%s" % (R, c, texto, F))

    tem, pulados = [], []
    try:
        rodar("abrir", "0")
        resto_antes = resto_fora_dos_chamados()
        tem = cenarios.existentes()
        if not tem:
            falhou("-", "nenhum chamado em cenarios/")
        for c in tem:
            texto = cenarios.ler(c, "chamado.md")
            if not re.search(r"^\*\*De:\*\*", texto, re.M) or not texto.startswith("# "):
                falhou(c, "chamado.md sem '# Titulo' ou sem '**De:**'")
            for arq in ("dica1.md", "dica2.md", "dica3.md", "cenario.py", "modelo.py"):
                if not os.path.isfile(os.path.join(cenarios.PASTA, c, arq)):
                    falhou(c, "falta cenarios/%s/%s" % (c, arq))
            cod, ultima = rodar("conferir", c)
            if cod == 0:
                falhou(c, "a conferência passou com o chamado fechado")
            cod, ultima = rodar("abrir", c)
            # o p2 lê a saída da etapa 3; sem ela (prova sem solução) não há o que abrir
            if (cod != 0 and c == "p2" and not solucoes
                    and not os.path.isdir(os.path.join(RAIZ, "dados", "parquet", "eventos"))):
                print("  %s·  p2 pulado: depende da saída da etapa 3 (só na prova com solução)%s" % (C, F))
                pulados.append(c)
                continue
            if cod != 0:
                falhou(c, "não abriu: " + ultima)
                continue
            # roda o script QUEBRADO (como veio): tem que continuar reprovando
            cod, erro = submeter(os.path.join(cenarios.PASTA, c, "modelo.py"), c)
            if cod != 0:
                falhou(c, "o script do chamado nem rodou: " + erro)
            cod, ultima = rodar("conferir", c)
            if cod == 0 or not ultima.startswith("❌"):
                falhou(c, "a conferência passou sem resolver (com o script quebrado)")
            else:
                print("  %s✅%s %s reprova o problema: %s%s%s" % (V, F, c, C, ultima, F))
            for n in range(1, 4):
                if rodar("dica", c)[0] != 0:
                    falhou(c, "make dica falhou na dica %d" % n)
            if solucoes:
                sol = os.path.join(RAIZ, solucoes, c + ".py")
                if not os.path.isfile(sol):
                    falhou(c, "sem solução em %s" % sol)
                else:
                    cod, erro = submeter(sol, c)
                    if cod != 0:
                        falhou(c, "a solução deu erro: " + erro)
                    else:
                        cod, ultima = rodar("conferir", c)
                        if cod != 0:
                            falhou(c, "a solução não passou: " + ultima)
                        else:
                            print("  %s✅%s %s aprova a solução" % (V, F, c))
                for errada in sorted(glob.glob(os.path.join(RAIZ, solucoes, c + ".errada*.py"))):
                    cod, erro = submeter(errada, c)
                    cod2, ultima = rodar("conferir", c)
                    if cod2 == 0:
                        falhou(c, "a solução errada passou: " + os.path.basename(errada))
                    else:
                        print("  %s✅%s %s reprova a errada %s" % (V, F, c, os.path.basename(errada)))
            rodar("abrir", "0")
        sobra = [x for x in (resto_fora_dos_chamados() - resto_antes)]
        if glob.glob(os.path.join(RAIZ, "saida", "[jps]*_")) or any(True for _ in glob.glob(os.path.join(RAIZ, "saida", "[jps]?_*"))):
            pass
        if resto_fora_dos_chamados() != resto_antes:
            falhou("-", "algo fora dos chamados mudou em saida/ ou dados/: " + ", ".join(sobra))
    finally:
        rodar("abrir", "0")
        for base in ("saida", "dados"):
            for p in glob.glob(os.path.join(RAIZ, base, "[jps]?_*")):
                shutil.rmtree(p, ignore_errors=True)
        shutil.rmtree(os.path.join(RAIZ, "dados", "chamados"), ignore_errors=True)
        for nome in (".cenarios.json", "chamados"):
            alvo = os.path.join(RAIZ, nome)
            if os.path.isdir(alvo):
                shutil.rmtree(alvo)
            elif os.path.isfile(alvo):
                os.remove(alvo)
            salvo = os.path.join(guarda, nome)
            if os.path.isdir(salvo):
                shutil.copytree(salvo, alvo)
            elif os.path.isfile(salvo):
                shutil.copy2(salvo, alvo)
        shutil.rmtree(guarda, ignore_errors=True)

    print()
    if erros:
        print("%s❌ %d problema(s) nos chamados.%s" % (R, len(erros), F))
        return 1
    print("%s✅ %d chamado(s) testados%s.%s" % (V, len(tem) - len(pulados), " com as soluções" if solucoes else "", F))
    return 0


if __name__ == "__main__":
    sys.exit(main())
