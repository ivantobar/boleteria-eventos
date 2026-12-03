# Plan técnico — CU-01: Crear evento

## ADRs aplicados
- ADR-0001, ADR-0002, ADR-0004, ADR-0006 (ubicados en `docs/advr/`).

## Componentes de la vista de desarrollo (`docs/vistas/desarrollo.md`)
- **Núcleo (`src/nucleo/`):** src/nucleo/dominio/entidades/evento.py, src/nucleo/casos_uso/crear_evento.py, src/nucleo/puertos/salida/repositorios.py
- **Adaptadores (`src/adaptadores/`):** src/adaptadores/entrada/web/aplicacion.py, src/adaptadores/entrada/web/plantillas/admin_eventos.html, src/adaptadores/salida/persistencia/repositorio_eventos_sql.py
- **Ensamblaje:** `src/contenedor.py`, `src/fabrica_adaptadores.py`,
  `src/configuracion.py`

## Verificación de regla de dependencia
- El caso de uso en `src/nucleo/` depende únicamente de entidades del
  dominio y puertos abstractos en `src/nucleo/puertos/salida/`.
- Validado mediante `python -m scripts.verificar_dependencias`.
