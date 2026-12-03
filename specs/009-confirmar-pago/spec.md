# CU-09 — Confirmar pago

- **Actor principal:** Pasarela (webhook)
- **Iteración:** Iteración 1
- **Trazabilidad:** `docs/drivers.md` (CU-09)

## Descripción y reglas de negocio
Recibe la confirmación asíncrona de un pago PENDIENTE: si está vigente o vencido con cupo y antes del inicio, emite boletas; si no hay cupo o ya inició el evento, reembolsa automáticamente y notifica.

## Flujo principal
1. El actor (Pasarela (webhook)) inicia la operación desde la interfaz web.
2. El adaptador web delega la solicitud al caso de uso correspondiente en
   `src/nucleo/casos_uso/`.
3. El núcleo valida las reglas de negocio, consulta o persiste mediante sus
   puertos de salida y retorna el resultado.

## Criterios de aceptación
- **Escenario 1 (camino feliz):** Dado un estado válido del sistema, cuando
  se ejecuta confirmar pago con datos válidos, entonces se cumple la regla
  de negocio esperada y se actualiza el estado persistido.
- **Escenario 2 (validación de regla de negocio):** Cuando se incumple una
  precondición o límite del dominio, entonces el núcleo lanza `ErrorDeNegocio`
  sin corromper el estado.
