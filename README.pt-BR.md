# ARA 1654 — Caderno de Biotecnologia

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1654 logo">

> Estime uma fermentação antes de inocular a levedura.

## O que faz

Caderno de Biotecnologia é um agente Python local e privado (fermenter tank gauges, acento #fb923c), com interface completa EN/PT/ES (inglês padrão, preferência salva), API JSON e CLI. Zero dependências, só biblioteca padrão, sem rede externa, sem telemetria.

## Demo

```bash
./bin/ara1654 demo
./bin/ara1654 ferment exemplo/fermentacao.json
```

Input (`exemplo/fermentacao.json`):

```json
{
  "sugar_g_l": 180,
  "temp_c": 25,
  "ph": 4.5,
  "hours": 72
}
```

Output:

```json
{
  "sugar_g_l": 180.0,
  "temp_c": 25.0,
  "ph": 4.5,
  "hours": 72.0,
  "suitability": 1.0,
  "completion": 0.8647,
  "ethanol_g_l": 79.53,
  "estimated_abv_percent": 10.08,
  "co2_g_l": 76.07,
  "residual_sugar_g_l": 24.36,
  "verdict": "healthy"
}
```

![Print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1654 serve        # http://127.0.0.1:16540
./bin/ara1654 --version
./bin/ara1654 grafico assets/grafico.svg
make check
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1654","porta":16540}`
- `GET /api/demo` → deterministic offline demo result
- `POST /api/ferment` → JSON body like `exemplo/fermentacao.json`, returns the analysis

## Testes

```bash
make test    # core logic + trilingual (EN/PT/ES keys, selector, README links)
make check   # tests + deterministic chart diff + demo + example
```

## Privacidade

Tudo roda na sua máquina em 127.0.0.1:16540. Nenhum dado sai do dispositivo; a demo usa dados fictícios fixos e funciona totalmente offline.

## Limites honestos

Estimativa estequiométrica com fator de adequação; fermentações reais dependem de cepa, nutrientes e sanitização. Não serve para decisões de produção regulada.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
