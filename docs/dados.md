# 📊 Os dados

> ⬅️ [README principal](../README.md)

O clickstream da Liga Sudoers: cada linha é um evento (uma visita, uma busca, uma
compra). Os dados são **gerados** na sua máquina, sempre iguais (semente fixa), em
`dados/bruto/eventos`, um arquivo CSV por dia (180 dias).

## As colunas

| Coluna | O que é |
|---|---|
| `id_evento` | o identificador do evento |
| `id_pessoa` | o cliente |
| `ts` | quando aconteceu (timestamp) |
| `id_sessao` | a sessão de navegação |
| `tipo_evento` | page_view, busca, ver_produto, add_carrinho, remove_carrinho, checkout, compra |
| `id_produto`, `categoria` | o produto e a categoria |
| `dispositivo`, `device_id` | o aparelho |
| `geohash` | a região (aproximada) |
| `duracao_ms` | quanto durou |

## O que esperar

- A Liga **cresce**: de uns 5 mil eventos por dia no começo a mais de 60 mil no fim.
- Um dos "clientes" é um **parceiro** (id 4242) que varre o catálogo a partir do
  3º mês: ele gera eventos demais e é o que causa o *data skew* da etapa 7.
- A dimensão de clientes (id → UF) está em `dados/dim/pessoas.csv` — o lado pequeno
  da junção da etapa 5.

A resposta certa de cada dia fica em `dados/bruto/manifesto.json`, e os totais da
trilha, em `liga/referencia.json`.
