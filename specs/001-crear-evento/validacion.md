# Validación — CU-01: Crear evento

- **Iteración:** Iteración 1
- **Ejecutado por:** Luis Miguel Arias
- **Revisado por (Calidad y Proceso):** Ivan Alexander Tobar
- **Verificación de arquitectura:** `python -m scripts.verificar_dependencias` → `OK: el núcleo no depende de adaptadores.`

## Escenarios probados

### Escenario 1 — Flujo principal y reglas de negocio
- **Entrada:** POST /admin/eventos con nombre='Festival Jazz UCaldas', fecha futura y lugar='Teatro 8 de Junio'.
- **Resultado esperado:** El organizador autenticado crea un evento con nombre, fecha/hora de inicio y lugar; el evento queda en estado BORRADOR y no aparece en la cartelera pública.
- **Resultado obtenido:** Evento guardado en SQLite con estado BORRADOR y redirigido a /admin/eventos/{id}.
- **Estado:** APROBADO
