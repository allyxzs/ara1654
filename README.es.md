# ARA 1654 — Cuaderno de Biotecnología

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1654 logo">

> Estima una fermentación antes de inocular la levadura.

## Qué hace

Cuaderno de Biotecnología es un agente Python local y privado (fermenter tank gauges, acento #fb923c), con interfaz completa EN/PT/ES (inglés por defecto, preferencia guardada), API JSON y CLI. Cero dependencias, solo biblioteca estándar, sin red externa, sin telemetría.

## Demostración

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

![Captura](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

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

## Pruebas

```bash
make test    # core logic + trilingual (EN/PT/ES keys, selector, README links)
make check   # tests + deterministic chart diff + demo + example
```

## Privacidad

Todo funciona en tu máquina en 127.0.0.1:16540. Ningún dato sale del dispositivo; la demostración usa datos ficticios fijos y funciona totalmente sin conexión.

## Límites honestos

Estimación estequiométrica con factor de idoneidad; las fermentaciones reales dependen de cepa, nutrientes y sanitización. No sirve para decisiones de producción regulada.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
