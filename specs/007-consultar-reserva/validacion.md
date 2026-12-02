# Validación — CU-07: Consultar reserva

- **Iteración:** Iteración 2
- **Ejecutado por:** Ivan Alexander Tobar
- **Revisado por (Calidad y Proceso):** Luis Miguel Arias
- **Verificación de arquitectura:** `python -m scripts.verificar_dependencias` → `OK: el núcleo no depende de adaptadores.`

## Escenarios probados

### Escenario 1 — Flujo principal y reglas de negocio
- **Entrada:** GET /reservas/{id} recién creada y después de avanzar 11 minutos en /simulador.
- **Resultado esperado:** Muestra el estado de la reserva (VIGENTE, PAGADA, VENCIDA, ANULADA), el desglose de descuento SIA, el tiempo restante y el formulario de pago si aún puede pagarse.
- **Resultado obtenido:** Muestra segundos restantes y botón de pago mientras está vigente; tras 11 minutos marca estado VENCIDA y oculta el pago.
- **Estado:** APROBADO
