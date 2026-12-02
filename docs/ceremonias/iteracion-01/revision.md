# Acta de revisión — Iteración 1

- **Fecha:** 27/11/2026
- **Asistentes:** Luis Miguel Arias (@NaikerWins), Ivan Alexander Tobar (@ivantobar)

## Demostración realizada
- Creación de evento en borrador, adición de localidades y publicación.
- Reserva de 1 a 4 boletas con validación de cupo y descuentos SIA
  (50 % estudiante, 30 % egresado).
- Vencimiento de reserva a los 10 minutos demostrado con RelojControlable.
- Cobro con las dos pasarelas simuladas (pagofacil y paycol) y manejo de
  confirmación tardía con reembolso automático.

## Resultado
- **Ítems completados:** CU-01, CU-02, CU-03, CU-04, CU-06, CU-08, CU-09.
- **Desviación:** la integración de estados pendientes en PasarelaPayCol
  tomó 2 h adicionales por la validación de doble pago.
- **Etiqueta generada:** v0.1.
