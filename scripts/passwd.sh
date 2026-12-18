#!/usr/bin/env bash
# Diz ao docker compose qual arquivo montar em /etc/passwd nos servicos do Spark.
# Imprime o caminho (o Makefile guarda em PASSWD_ARQ).
#
# O Spark (JVM + Hadoop UserGroupInformation) exige que o UID do processo
# tenha NOME em /etc/passwd e um HOME ABSOLUTO. A imagem da familia so conhece
# o usuario 'liga' (UID 1000). Quando o curso roda com outro UID - no runner
# do GitHub o UID e 1001 -, getpwuid falha e o Spark nem sobe
# ("basedir must be absolute: ?/.ivy..." e a falha do login do Hadoop).
#
#   UID 1000  usa ferramentas/.passwd, que vem versionado no repositorio
#             (e e o que o docker compose up cru usa, sem o make).
#   outro UID gera ferramentas/.passwd.local (fora do git) com esse usuario.
#
# RUNUID/RUNGID vem do Makefile (que exporta UID/GID); fora dele, usa o atual.
set -euo pipefail
cd "$(dirname "$0")/.."
uid="${RUNUID:-$(id -u)}"
gid="${RUNGID:-$(id -g)}"
if [ "$uid" = "1000" ]; then
  echo "./ferramentas/.passwd"
  exit 0
fi
cat > ferramentas/.passwd.local <<EOF
root:x:0:0:root:/root:/bin/bash
nobody:x:65534:65534:nobody:/nonexistent:/usr/sbin/nologin
liga:x:1000:1000::/home/liga:/bin/bash
ligarun:x:${uid}:${gid}::/tmp:/bin/bash
EOF
echo "./ferramentas/.passwd.local"
