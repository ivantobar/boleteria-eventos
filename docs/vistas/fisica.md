# Vista física

Para el MVP se ejecuta todo en un solo proceso (uvicorn) y una sola BD SQLite.

┌──────────────────────────────────────────────┐
│  Navegador del comprador / organizador       │
└────────────────────┬─────────────────────────┘
                     │ HTTP
┌────────────────────▼─────────────────────────┐
│  Proceso Python: uvicorn src.main:app        │
│  ├── Adaptadores web (FastAPI + Jinja2)      │
│  ├── Contenedor + Fábrica                    │
│  ├── Núcleo                                  │
│  └── Adaptadores de salida (simulados)       │
└────────────────────┬─────────────────────────┘
                     │
        ┌────────────┴────────────┐
        │                         │
┌───────▼────────┐      ┌─────────▼──────────┐
│  boleteria.db  │      │  datos/sia.json    │
│  (SQLite)      │      │  datos/*.log       │
└────────────────┘      └────────────────────┘

Si se define DATABASE_URL=postgresql://..., el adaptador de persistencia conmuta a PostgreSQL. El resto del sistema no cambia.