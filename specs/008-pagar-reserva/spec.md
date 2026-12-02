# CU-08 — Pagar reserva

- **Actor principal:** Comprador
- **Iteración:** Iteración 1
- **Trazabilidad:** `docs/drivers.md` (CU-08)

## Descripción y reglas de negocio
Invoca la pasarela configurada en .env (pagofacil o paycol): dígito final 0 rechaza permitiendo reintento, dígito 1 deja PENDIENTE bloqueando doble cobro, otro dígito aprueba y emite boletas con QR.

## Flujo principal
1. El actor (Comprador) inicia la operación desde la interfaz web.
2. El adaptador web delega la solicitud al caso de uso correspondiente en
   `src/nucleo/casos_uso/`.
3. El núcleo valida las reglas de negocio, consulta o persiste mediante sus
   puertos de salida y retorna el resultado.

## Criterios de aceptación
- **Escenario 1 (camino feliz):** Dado un estado válido del sistema, cuando
  se ejecuta pagar reserva con datos válidos, entonces se cumple la regla
  de negocio esperada y se actualiza el estado persistido.
- **Escenario 2 (validación de regla de negocio):** Cuando se incumple una
  precondición o límite del dominio, entonces el núcleo lanza `ErrorDeNegocio`
  sin corromper el estado.
