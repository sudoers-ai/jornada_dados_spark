# 🪟 Preparando o Windows (WSL2)

> ⬅️ [README principal](../README.md)

A maioria da turma usa Windows. O jeito certo de rodar a Jornada no Windows é
pelo **WSL2** (o Ubuntu dentro do Windows). **Todos os comandos `make` são
digitados no terminal do Ubuntu (WSL)** — nunca no PowerShell.

## 1. Instale o WSL2

No **PowerShell como administrador**:

```powershell
wsl --install
```

Reinicie o computador quando ele pedir. Vai abrir um Ubuntu; crie um usuário e
uma senha (a senha não aparece ao digitar, é normal).

## 2. Instale o Docker Desktop

Baixe o [Docker Desktop](https://www.docker.com/products/docker-desktop/), instale
e, em **Settings → Resources → WSL Integration**, ligue a integração com o seu
Ubuntu. Em **Settings → Resources**, deixe pelo menos **5 GB de memória** para o
Docker (o cluster Spark usa cerca de 4 GB).

## 3. Tudo daqui em diante é no Ubuntu (WSL)

Abra o **Ubuntu** (menu Iniciar). O `make`, o `git` e o `docker` rodam aí.

Digite uma linha de cada vez:

```bash
sudo apt update && sudo apt install -y make git
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/jornada_dados_spark.git
cd jornada_dados_spark
make verificar
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

## Guarde o projeto DENTRO do Ubuntu

Clone em `~/jornada` (dentro do Ubuntu), e **não** em `/mnt/c/...` (o disco do Windows):
dentro do Ubuntu os arquivos são muito mais rápidos, e o Spark grava bastante.

## Problemas comuns

| Sintoma | O que fazer |
|---|---|
| `make: command not found` | você está no PowerShell. Abra o **Ubuntu**. |
| `docker: command not found` | ligue a integração WSL no Docker Desktop (passo 2). |
| Porta ocupada | troque a porta no arquivo `.env` (veja `make verificar`). |
| Muito lento | o projeto está em `/mnt/c`? Mova para `~` dentro do Ubuntu. |
