# Validación — CU-14: Listar pagos pendientes

- **Iteración:** Iteración 2
- **Ejecutado por:** Ivan Alexander Tobar
- **Revisado por (Calidad y Proceso):** Luis Miguel Arias
- **Verificación de arquitectura:** `python -m scripts.verificar_dependencias` → `OK: el núcleo no depende de adaptadores.`

## Escenarios probados

### Escenario 1 — Flujo principal y reglas de negocio
- **Entrada:** GET /simulador después de iniciar un pago con medio_pago terminado en 1.
- **Resultado esperado:** Lista en /simulador los pagos en estado PENDIENTE para permitir simular la respuesta asíncrona de aprobación o rechazo de la pasarela.
- **Resultado obtenido:** Muestra la referencia externa del pago pendiente con botones Aprobar y Rechazar.
- **Estado:** APROBADO
