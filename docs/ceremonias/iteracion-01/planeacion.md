# Acta de planeación — Iteración 1

- **Fecha:** 21/11/2026
- **Asistentes:** Luis Miguel Arias (@NaikerWins), Ivan Alexander Tobar (@ivantobar)
- **Capacidad:** 2 personas x 5 días x ~2,4 h = 24 h (12 h por integrante)

## Objetivo de la iteración
Construir el núcleo hexagonal completo y los flujos principales de
administración y compra: crear evento, agregar localidades, publicar,
consultar cartelera, reservar boletas y pagar con pasarela intercambiable.

## Ítems seleccionados
| ID | Caso de uso / Ítem | Responsable | Est. (h) |
|---|---|---|---|
| CU-01 | Crear evento | Luis Miguel Arias | 2 |
| CU-02 | Agregar localidad | Luis Miguel Arias | 1 |
| CU-03 | Publicar evento | Luis Miguel Arias | 1 |
| CU-04 | Consultar cartelera | Ivan Alexander Tobar | 1 |
| CU-06 | Reservar boletas | Luis Miguel Arias | 4 |
| CU-08 | Pagar reserva | Ivan Alexander Tobar | 4 |
| CU-09 | Confirmar pago | Ivan Alexander Tobar | 4 |
| — | Núcleo, puertos, contenedor y fábrica | Luis Miguel Arias | 4 |
| — | Adaptadores base (SQLite, reloj, mensajería) | Ivan Alexander Tobar | 3 |

**Total estimado:** 24 h de 24 h disponibles (12 h Luis Miguel / 12 h Ivan Alexander).

## Compromisos
- Tareas divididas en sub-issues de máximo 4 horas.
- Un commit por tarea con ID T-XX-YY y PR revisado por el compañero.
- Al cierre: etiqueta v0.1, revisión y retrospectiva.
