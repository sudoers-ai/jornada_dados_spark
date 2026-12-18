# ✅ Checklist do aluno

> ⬅️ [README principal](../README.md)

## Antes de começar

- [ ] Docker e Docker Compose v2 instalados (`make verificar`)
- [ ] `make` instalado
- [ ] ~5 GB de memória livre e ~3 GB de disco
- [ ] No Windows: [WSL2 pronto](./windows.md), e os comandos no terminal do Ubuntu

## Ambiente

- [ ] `make subir` terminou sem erro
- [ ] `make status` mostra os 4 serviços verdes
- [ ] os dados foram gerados (`dados/bruto/`)

## A trilha (as etapas que contam)

- [ ] 1. O job que não cabe — `make conferir e=1`
- [ ] 2. Jobs, stages e tasks — `make conferir e=2`
- [ ] 3. Ler e escrever — `make conferir e=3`
- [ ] 4. Transformações e janelas — `make conferir e=4`
- [ ] 5. Junções — `make conferir e=5`
- [ ] 6. Partições, cache e AQE — `make conferir e=6`
- [ ] 7. O cliente que trava o job — `make conferir e=7`
- [ ] 8. A análise de gargalo — `make conferir e=8`

## Os chamados do dia a dia

- [ ] 🟢 j1, j2, j3 — `make cenarios`

Confira tudo de uma vez: `make conferir`.
