# Plan técnico — CU-04: Consultar cartelera

## ADRs aplicados
- ADR-0001, ADR-0002, ADR-0003, ADR-0006 (ubicados en `docs/advr/`).

## Componentes de la vista de desarrollo (`docs/vistas/desarrollo.md`)
- **Núcleo (`src/nucleo/`):** src/nucleo/casos_uso/consultar_cartelera.py, src/nucleo/casos_uso/dtos.py, src/nucleo/puertos/salida/repositorios.py
- **Adaptadores (`src/adaptadores/`):** src/adaptadores/entrada/web/aplicacion.py, src/adaptadores/entrada/web/plantillas/cartelera.html, src/adaptadores/salida/persistencia/repositorio_eventos_sql.py
- **Ensamblaje:** `src/contenedor.py`, `src/fabrica_adaptadores.py`,
  `src/configuracion.py`

## Verificación de regla de dependencia
- El caso de uso en `src/nucleo/` depende únicamente de entidades del
  dominio y puertos abstractos en `src/nucleo/puertos/salida/`.
- Validado mediante `python -m scripts.verificar_dependencias`.
