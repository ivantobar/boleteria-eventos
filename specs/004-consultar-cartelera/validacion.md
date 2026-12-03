# Validación — CU-04: Consultar cartelera

- **Iteración:** Iteración 1
- **Ejecutado por:** Ivan Alexander Tobar
- **Revisado por (Calidad y Proceso):** Luis Miguel Arias
- **Verificación de arquitectura:** `python -m scripts.verificar_dependencias` → `OK: el núcleo no depende de adaptadores.`

## Escenarios probados

### Escenario 1 — Flujo principal y reglas de negocio
- **Entrada:** GET / con datos demo cargados (4 eventos publicados y 1 en borrador).
- **Resultado esperado:** Cualquier comprador consulta en / la lista de eventos en estado PUBLICADO; los eventos en BORRADOR o CANCELADO no se muestran.
- **Resultado obtenido:** Se listan únicamente los 4 eventos publicados con enlace a su detalle.
- **Estado:** APROBADO
