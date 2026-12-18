# Caixa de ferramentas da disciplina: o Spark oficial + JupyterLab e pandas.
# UMA imagem so, usada por master, worker1, worker2 e jupyter: o driver e os
# executores precisam do MESMO Spark e do MESMO Python.
# O aluno nao instala nada na maquina.
FROM spark:4.2.1-scala2.13-java17-python3-ubuntu

USER root
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_ROOT_USER_ACTION=ignore \
    TZ=America/Sao_Paulo \
    HOME=/tmp \
    PATH=/opt/spark/bin:/opt/java/openjdk/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin \
    PYTHONPATH=/app:/opt/spark/python:/opt/spark/python/lib/py4j-0.10.9.9-src.zip \
    PYSPARK_PYTHON=python3 \
    PYSPARK_DRIVER_PYTHON=python3

COPY requirements.txt /tmp/requirements.txt
RUN pip install -r /tmp/requirements.txt

# O Java exige que o usuario do container tenha um nome. Os containers rodam
# com o SEU usuario (os arquivos que eles gravam ficam seus): damos um nome a ele.
ARG UID=1000
ARG GID=1000
RUN (getent group "$GID" || groupadd -g "$GID" aluno) \
 && (getent passwd "$UID" || useradd -o -u "$UID" -g "$GID" -d /tmp -M -s /bin/bash aluno)

ENTRYPOINT []
WORKDIR /app
EXPOSE 8888
CMD ["jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser", \
     "--IdentityProvider.token=", "--ServerApp.password=", \
     "--ServerApp.root_dir=/app", "--LabApp.default_url=/lab/tree/trilha"]
