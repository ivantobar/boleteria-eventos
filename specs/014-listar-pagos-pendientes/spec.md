# CU-14 — Listar pagos pendientes

- **Actor principal:** Organizador
- **Iteración:** Iteración 2
- **Trazabilidad:** `docs/drivers.md` (CU-14)

## Descripción y reglas de negocio
Lista en /simulador los pagos en estado PENDIENTE para permitir simular la respuesta asíncrona de aprobación o rechazo de la pasarela.

## Flujo principal
1. El actor (Organizador) inicia la operación desde la interfaz web.
2. El adaptador web delega la solicitud al caso de uso correspondiente en
   `src/nucleo/casos_uso/`.
3. El núcleo valida las reglas de negocio, consulta o persiste mediante sus
   puertos de salida y retorna el resultado.

## Criterios de aceptación
- **Escenario 1 (camino feliz):** Dado un estado válido del sistema, cuando
  se ejecuta listar pagos pendientes con datos válidos, entonces se cumple la regla
  de negocio esperada y se actualiza el estado persistido.
- **Escenario 2 (validación de regla de negocio):** Cuando se incumple una
  precondición o límite del dominio, entonces el núcleo lanza `ErrorDeNegocio`
  sin corromper el estado.
