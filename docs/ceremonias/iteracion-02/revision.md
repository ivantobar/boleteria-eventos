# Acta de revisión — Iteración 2

- **Fecha:** 02/12/2026
- **Asistentes:** Luis Miguel Arias (@NaikerWins), Ivan Alexander Tobar (@ivantobar)

## Demostración realizada
- Flujo completo desde la interfaz web: ingreso de organizador, creación y
  publicación de evento, reserva con descuento SIA, pago y recepción de
  boletas con código único y QR PNG.
- Cancelación de evento publicado: anulación de reservas vigentes, reembolso
  automático de boletas pagadas y envío de notificaciones.
- Intercambio de PASARELA (pagofacil / paycol) y MENSAJERIA
  (consola / archivo) desde .env sin modificar el núcleo.

## Resultado
- **Ítems completados:** los 14 casos de uso del catálogo implementados.
- **Deuda técnica:** registrada en docs/arquitectura.md sección 9.
- **Etiqueta generada:** v1.0.
