# ARA 1598 — Planificador de Clínica Jurídica Comunitaria

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Una fila justa para ayuda jurídica comunitaria.

## Qué hace

Community Legal Clinic Planner — clinic queue board. Local-first, private, zero dependencies, Python standard library only. Interface complete in English (default), Portuguese and Spanish, with a visible EN/PT/ES selector and saved preference.

## Demo (salida real)

```json
{
  "total": 7,
  "capacity": 4,
  "scheduled": [
    {
      "id": "C-04",
      "area": "housing",
      "urgency": 5,
      "vulnerability": 5,
      "wait_days": 30,
      "documents": true,
      "score": 115,
      "position": 1,
      "slot": "S1"
    },
    {
      "id": "C-01",
      "area": "housing",
      "urgency": 5,
      "vulnerability": 4,
      "wait_days": 12,
      "documents": true,
      "score": 91,
      "position": 2,
      "slot": "S2"
    },
    {
      "id": "C-02",
      "area": "family",
      "urgency": 4,
      "vulnerability": 5,
      "wait_days": 20,
      "documents": false,
      "score": 90,
      "position": 3,
      "slot": "S3"
    },
    {
      "id": "C-07",
      "area": "work",
      "urgency": 3,
      "vulnerability": 4,
      "wait_days": 25,
      "documents": false,
      "score": 79,
      "position": 4,
      "slot": "S4"
    }
  ],
  "waitlist": [
    {
      "id": "C-06",
      "area": "family",
      "urgency": 4,
      "vulnerability": 3,
      "wait_days": 15,
      "documents": true,
      "score": 78,
      "position": 5,
      "slot": "waitlist"
    },
    {
      "id": "C-03",
      "area": "work",
      "urgency": 3,
      "vulnerability": 2,
      "wait_days": 5,
      "documents": true,
      "score": 52,
      "position": 6,
      "slot": "waitlist"
    },
    {
      "id": "C-05",
      "area": "consumer",
      "urgency": 2,
      "vulnerability": 3,
      "wait_days": 8,
      "documents": true,
      "score": 51,
      "position": 7,
      "slot": "waitlist"
    }
  ],
  "scheduled_count": 4,
  "waitlist_count": 3,
  "by_area": {
    "consumer": 1,
    "family": 2,
    "housing": 2,
    "work": 2
  },
  "avg_wait_days": 16.4,
  "missing_documents": [
    "C-02",
    "C-07"
  ],
  "note": "Triage score is an organizational aid only; a qualified professional must review every case."
}
```

## Captura

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutar

```sh
./bin/ara1598 demo
./bin/ara1598 triage exemplo/dados.json
./bin/ara1598 grafico assets/grafico.svg
./bin/ara1598 serve   # http://127.0.0.1:15980
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1598","porta":15980}`
- `GET /api/demo`
- `POST /api/triage` with the example JSON shape.

## Pruebas

```sh
make check
```

Tests cover the core logic, the three UI dictionaries (same keys in EN/PT/ES), the language selector, and that the three READMEs exist and link to each other.

## Privacidad

Runs only on `127.0.0.1:15980`. No external network, no CDN, no telemetry, no accounts. Your data stays on your machine.

## Límites honestos

Límite honesto: es solo una herramienta de organización y educación. No brinda asesoramiento jurídico, no crea una relación abogado–cliente y no sustituye a un abogado cualificado, defensoría, tribunal ni fuente oficial. Verifique plazos, fechas y términos de su jurisdicción.

Fictional demo data only; reference dates are fixed for reproducibility. General information may not match your jurisdiction, court, clinic or official calendar.

## Licencia

MIT — Copyright (c) 2026 allyxzs. See [LICENSE](LICENSE).
