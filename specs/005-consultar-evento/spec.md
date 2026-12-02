# CU-05 — Consultar evento

- **Actor principal:** Comprador
- **Iteración:** Iteración 2
- **Trazabilidad:** `docs/drivers.md` (CU-05)

## Descripción y reglas de negocio
Muestra el detalle del evento, sus localidades con precio y cupo disponible calculado en tiempo real, y habilita el formulario si la venta sigue abierta.

## Flujo principal
1. El actor (Comprador) inicia la operación desde la interfaz web.
2. El adaptador web delega la solicitud al caso de uso correspondiente en
   `src/nucleo/casos_uso/`.
3. El núcleo valida las reglas de negocio, consulta o persiste mediante sus
   puertos de salida y retorna el resultado.

## Criterios de aceptación
- **Escenario 1 (camino feliz):** Dado un estado válido del sistema, cuando
  se ejecuta consultar evento con datos válidos, entonces se cumple la regla
  de negocio esperada y se actualiza el estado persistido.
- **Escenario 2 (validación de regla de negocio):** Cuando se incumple una
  precondición o límite del dominio, entonces el núcleo lanza `ErrorDeNegocio`
  sin corromper el estado.
