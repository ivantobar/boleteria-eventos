# CU-04 — Consultar cartelera

- **Actor principal:** Comprador
- **Iteración:** Iteración 1
- **Trazabilidad:** `docs/drivers.md` (CU-04)

## Descripción y reglas de negocio
Cualquier comprador consulta en / la lista de eventos en estado PUBLICADO; los eventos en BORRADOR o CANCELADO no se muestran.

## Flujo principal
1. El actor (Comprador) inicia la operación desde la interfaz web.
2. El adaptador web delega la solicitud al caso de uso correspondiente en
   `src/nucleo/casos_uso/`.
3. El núcleo valida las reglas de negocio, consulta o persiste mediante sus
   puertos de salida y retorna el resultado.

## Criterios de aceptación
- **Escenario 1 (camino feliz):** Dado un estado válido del sistema, cuando
  se ejecuta consultar cartelera con datos válidos, entonces se cumple la regla
  de negocio esperada y se actualiza el estado persistido.
- **Escenario 2 (validación de regla de negocio):** Cuando se incumple una
  precondición o límite del dominio, entonces el núcleo lanza `ErrorDeNegocio`
  sin corromper el estado.
