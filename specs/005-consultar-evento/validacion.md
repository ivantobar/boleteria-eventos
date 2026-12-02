# Validación — CU-05: Consultar evento

- **Iteración:** Iteración 2
- **Ejecutado por:** Ivan Alexander Tobar
- **Revisado por (Calidad y Proceso):** Luis Miguel Arias
- **Verificación de arquitectura:** `python -m scripts.verificar_dependencias` → `OK: el núcleo no depende de adaptadores.`

## Escenarios probados

### Escenario 1 — Flujo principal y reglas de negocio
- **Entrada:** GET /eventos/1 antes de la hora de inicio y después de adelantar el reloj más allá del inicio.
- **Resultado esperado:** Muestra el detalle del evento, sus localidades con precio y cupo disponible calculado en tiempo real, y habilita el formulario si la venta sigue abierta.
- **Resultado obtenido:** Muestra cupos disponibles descontando reservas vigentes/pagadas; al pasar la hora de inicio indica venta cerrada.
- **Estado:** APROBADO
