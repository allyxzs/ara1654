# ARA 1654 — Biotechnology Notebook

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1654 logo">

> Estimate a fermentation before you pitch the yeast.

## What it does

Biotechnology Notebook is a local-first Python agent for fermentation, enzymes and biotech processes. It serves a dark premium dashboard (fermenter tank gauges, accent #fb923c) with a complete EN/PT/ES interface (English by default, preference saved), a JSON API and a CLI. Zero dependencies, standard library only, no external network, no telemetry.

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

![Screenshot](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## Run it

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

## Tests

```bash
make test    # core logic + trilingual (EN/PT/ES keys, selector, README links)
make check   # tests + deterministic chart diff + demo + example
```

## Privacy

Everything runs on your machine at 127.0.0.1:16540. No data leaves the device; the demo uses fixed fictional data and works fully offline.

## Honest limits

Stoichiometric estimate with a suitability factor; real fermentations depend on strain, nutrients and sanitation. Not for regulated production decisions.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
