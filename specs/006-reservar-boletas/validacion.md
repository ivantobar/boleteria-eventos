# Validación — CU-06: Reservar boletas

- **Iteración:** Iteración 1
- **Ejecutado por:** Luis Miguel Arias
- **Revisado por (Calidad y Proceso):** Ivan Alexander Tobar
- **Verificación de arquitectura:** `python -m scripts.verificar_dependencias` → `OK: el núcleo no depende de adaptadores.`

## Escenarios probados

### Escenario 1 — Flujo principal y reglas de negocio
- **Entrada:** POST /eventos/1/reservas con documento=1053000001 (estudiante) y cantidad=2; luego intento de reservar 3 boletas más para el mismo evento.
- **Resultado esperado:** Aparta de 1 a 4 boletas por 10 minutos, valida cupo disponible y tope de 4 boletas por comprador en el evento, y consulta el SIA para aplicar 50% estudiante o 30% egresado a una sola boleta.
- **Resultado obtenido:** Primera reserva creada con 50% de descuento en 1 boleta; segunda reserva rechazada por superar el máximo de 4 boletas por evento.
- **Estado:** APROBADO
