# Validación — CU-09: Confirmar pago

- **Iteración:** Iteración 1
- **Ejecutado por:** Ivan Alexander Tobar
- **Revisado por (Calidad y Proceso):** Luis Miguel Arias
- **Verificación de arquitectura:** `python -m scripts.verificar_dependencias` → `OK: el núcleo no depende de adaptadores.`

## Escenarios probados

### Escenario 1 — Flujo principal y reglas de negocio
- **Entrada:** POST /simulador/pagos/{ref}/confirmar con decision=APROBADO dentro del plazo y tras avanzar el reloj 11 minutos.
- **Resultado esperado:** Recibe la confirmación asíncrona de un pago PENDIENTE: si está vigente o vencido con cupo y antes del inicio, emite boletas; si no hay cupo o ya inició el evento, reembolsa automáticamente y notifica.
- **Resultado obtenido:** Pago aprobado a tiempo emite boletas; confirmación tardía sin cupo o tras inicio ejecuta reembolso en pasarela y envía notificación.
- **Estado:** APROBADO
