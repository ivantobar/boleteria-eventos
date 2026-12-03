# CU-03 — Publicar evento

- **Actor principal:** Organizador
- **Iteración:** Iteración 1
- **Trazabilidad:** `docs/drivers.md` (CU-03)

## Descripción y reglas de negocio
Un evento en BORRADOR con al menos una localidad pasa a estado PUBLICADO y queda visible en la cartelera para reservas.

## Flujo principal
1. El actor (Organizador) inicia la operación desde la interfaz web.
2. El adaptador web delega la solicitud al caso de uso correspondiente en
   `src/nucleo/casos_uso/`.
3. El núcleo valida las reglas de negocio, consulta o persiste mediante sus
   puertos de salida y retorna el resultado.

## Criterios de aceptación
- **Escenario 1 (camino feliz):** Dado un estado válido del sistema, cuando
  se ejecuta publicar evento con datos válidos, entonces se cumple la regla
  de negocio esperada y se actualiza el estado persistido.
- **Escenario 2 (validación de regla de negocio):** Cuando se incumple una
  precondición o límite del dominio, entonces el núcleo lanza `ErrorDeNegocio`
  sin corromper el estado.
