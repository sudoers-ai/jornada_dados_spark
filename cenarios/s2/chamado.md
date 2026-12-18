# Juntaram tudo num arquivo e o job ficou lento

**De:** Mariana, da Plataforma de Dados

> Um colega resolveu o problema dos "mil arquivos pequenos" na saída de
> **eventos por dia** e, de fato, agora sai um arquivo só. Mas o job, que usava
> os quatro núcleos do cluster, passou a rodar num **executor só** e ficou
> bem mais lento. O número continua certo. O script é o `chamados/s2.py`.
> Mantenha o arquivo único na saída, mas devolva o paralelismo ao cálculo.

**Está resolvido quando:** `saida/s2_por_dia` continua com poucos arquivos e **o cálculo volta a rodar em várias tasks** (o diário mostra a leitura dividida), com o mesmo resultado.

## Como resolver

1. Rode: `make rodar f=chamados/s2.py` e depois `make historico`. Quantas tasks leram o CSV?
2. Procure onde o colega juntou tudo: foi antes ou depois do cálculo?
3. Corrija o `chamados/s2.py`, rode de novo e confira: `make conferir c=s2`

Juntar as partições cedo demais faz o cálculo inteiro passar por uma CPU só. **Decida onde juntar:** o cluster tem 4 núcleos; junte só no fim, para gravar poucos arquivos sem perder o paralelismo.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Como Spark Processa Dados  Particionamento é Essencial!](https://www.youtube.com/shorts/0MiaV2wY-gg) — corte rápido
<!-- videos:fim -->
