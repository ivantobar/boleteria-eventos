# CU-02 — Agregar localidad

- **Actor principal:** Organizador
- **Iteración:** Iteración 1
- **Trazabilidad:** `docs/drivers.md` (CU-02)

## Descripción y reglas de negocio
Mientras el evento esté en BORRADOR, el organizador agrega localidades con nombre, aforo > 0 y precio > 0 en pesos colombianos. Si el evento ya está PUBLICADO, se rechaza la modificación.

## Flujo principal
1. El actor (Organizador) inicia la operación desde la interfaz web.
2. El adaptador web delega la solicitud al caso de uso correspondiente en
   `src/nucleo/casos_uso/`.
3. El núcleo valida las reglas de negocio, consulta o persiste mediante sus
   puertos de salida y retorna el resultado.

## Criterios de aceptación
- **Escenario 1 (camino feliz):** Dado un estado válido del sistema, cuando
  se ejecuta agregar localidad con datos válidos, entonces se cumple la regla
  de negocio esperada y se actualiza el estado persistido.
- **Escenario 2 (validación de regla de negocio):** Cuando se incumple una
  precondición o límite del dominio, entonces el núcleo lanza `ErrorDeNegocio`
  sin corromper el estado.
