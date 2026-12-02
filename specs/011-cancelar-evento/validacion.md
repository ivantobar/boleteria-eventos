# Validación — CU-11: Cancelar evento

- **Iteración:** Iteración 2
- **Ejecutado por:** Luis Miguel Arias
- **Revisado por (Calidad y Proceso):** Ivan Alexander Tobar
- **Verificación de arquitectura:** `python -m scripts.verificar_dependencias` → `OK: el núcleo no depende de adaptadores.`

## Escenarios probados

### Escenario 1 — Flujo principal y reglas de negocio
- **Entrada:** POST /admin/eventos/{id}/cancelar sobre un evento con una reserva pagada y una vigente.
- **Resultado esperado:** El organizador cancela un evento PUBLICADO: sale de la cartelera, se anulan reservas vigentes, se reembolsan boletas pagadas y se notifica a cada comprador.
- **Resultado obtenido:** Evento pasa a CANCELADO, desaparece de /, boletas quedan REEMBOLSADAS y se registran notificaciones.
- **Estado:** APROBADO
