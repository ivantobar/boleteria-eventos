# CU-06 — Reservar boletas

- **Actor principal:** Comprador
- **Iteración:** Iteración 1
- **Trazabilidad:** `docs/drivers.md` (CU-06)

## Descripción y reglas de negocio
Aparta de 1 a 4 boletas por 10 minutos, valida cupo disponible y tope de 4 boletas por comprador en el evento, y consulta el SIA para aplicar 50% estudiante o 30% egresado a una sola boleta.

## Flujo principal
1. El actor (Comprador) inicia la operación desde la interfaz web.
2. El adaptador web delega la solicitud al caso de uso correspondiente en
   `src/nucleo/casos_uso/`.
3. El núcleo valida las reglas de negocio, consulta o persiste mediante sus
   puertos de salida y retorna el resultado.

## Criterios de aceptación
- **Escenario 1 (camino feliz):** Dado un estado válido del sistema, cuando
  se ejecuta reservar boletas con datos válidos, entonces se cumple la regla
  de negocio esperada y se actualiza el estado persistido.
- **Escenario 2 (validación de regla de negocio):** Cuando se incumple una
  precondición o límite del dominio, entonces el núcleo lanza `ErrorDeNegocio`
  sin corromper el estado.
