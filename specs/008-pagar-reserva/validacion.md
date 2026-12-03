# Validación — CU-08: Pagar reserva

- **Iteración:** Iteración 1
- **Ejecutado por:** Ivan Alexander Tobar
- **Revisado por (Calidad y Proceso):** Luis Miguel Arias
- **Verificación de arquitectura:** `python -m scripts.verificar_dependencias` → `OK: el núcleo no depende de adaptadores.`

## Escenarios probados

### Escenario 1 — Flujo principal y reglas de negocio
- **Entrada:** POST /reservas/{id}/pagos con medio_pago terminado en 0, luego en 1, y en otra reserva terminado en 4; cambio de PASARELA=paycol en .env.
- **Resultado esperado:** Invoca la pasarela configurada en .env (pagofacil o paycol): dígito final 0 rechaza permitiendo reintento, dígito 1 deja PENDIENTE bloqueando doble cobro, otro dígito aprueba y emite boletas con QR.
- **Resultado obtenido:** Rechazo mantiene reserva vigente; pendiente bloquea segundo pago; aprobado emite boletas y notifica. Intercambio de pasarela funcional sin editar núcleo.
- **Estado:** APROBADO
