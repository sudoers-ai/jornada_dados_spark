#!/usr/bin/env bash
# Gera ferramentas/.passwd com a entrada do usuario que roda os containers.
#
# O Spark (JVM + Hadoop UserGroupInformation) exige que o UID do processo
# tenha NOME em /etc/passwd e um HOME ABSOLUTO. A imagem da familia so conhece
# o usuario 'liga' (UID 1000). Quando o curso roda com outro UID - no runner
# do GitHub o UID e 1001 -, getpwuid falha e o Spark nem sobe
# ("basedir must be absolute: ?/.ivy..." e a falha do login do Hadoop).
#
# A saida e montada em /etc/passwd:ro nos servicos do Spark (veja o compose).
# RUNUID/RUNGID vem do Makefile (que exporta UID/GID); fora dele, usa o atual.
set -euo pipefail
cd "$(dirname "$0")/.."
uid="${RUNUID:-$(id -u)}"
gid="${RUNGID:-$(id -g)}"
cat > ferramentas/.passwd <<EOF
root:x:0:0:root:/root:/bin/bash
nobody:x:65534:65534:nobody:/nonexistent:/usr/sbin/nologin
liga:x:1000:1000::/home/liga:/bin/bash
ligarun:x:${uid}:${gid}::/tmp:/bin/bash
EOF
