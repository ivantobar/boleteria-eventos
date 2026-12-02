
## 1. Catálogo de casos de uso

| ID | Nombre | Actor | Parte | Primario | Se especifica en |
|---|---|---|---|---|---|
| CU-01 | Crear evento | Organizador | Admin | Sí | specs/001-crear-evento/ |
| CU-02 | Agregar localidad | Organizador | Admin | Sí | specs/002-agregar-localidad/ |
| CU-03 | Publicar evento | Organizador | Admin | Sí | specs/003-publicar-evento/ |
| CU-04 | Consultar cartelera | Comprador | Compra | Sí | specs/004-consultar-cartelera/ |
| CU-05 | Consultar evento | Comprador | Compra | No | specs/005-consultar-evento/ |
| CU-06 | Reservar boletas | Comprador | Compra | Sí | specs/006-reservar-boletas/ |
| CU-07 | Consultar reserva | Comprador | Compra | No | specs/007-consultar-reserva/ |
| CU-08 | Pagar reserva | Comprador | Compra | Sí | specs/008-pagar-reserva/ |
| CU-09 | Confirmar pago | Pasarela (webhook) | Compra | Sí | specs/009-confirmar-pago/ |
| CU-10 | Consultar boletas | Comprador | Compra | Sí | specs/010-consultar-boletas/ |
| CU-11 | Cancelar evento | Organizador | Admin | Sí | specs/011-cancelar-evento/ |
| CU-12 | Ingresar organizador | Organizador | Admin | No | specs/012-ingresar-organizador/ |
| CU-13 | Listar eventos (admin) | Organizador | Admin | No | specs/013-listar-eventos/ |
| CU-14 | Listar pagos pendientes | Organizador | Admin | No | specs/014-listar-pagos-pendientes/ |

### Casos primarios justificados
- CU-01, CU-02, CU-03 son la entrada de la parte admin: sin evento publicado no hay venta.
- CU-04 es la puerta de entrada del comprador.
- CU-06 materializa la regla de cupo y límite de 4 boletas.
- CU-08, CU-09 son el corazón del sistema con pasarela intercambiable.
- CU-10 cierra el ciclo: el comprador recibe lo que pagó.
- CU-11 cubre la regla de cancelación con reembolso.

### Priorización (importancia × dificultad)

| ID | Importancia (1-5) | Dificultad (1-5) | Prioridad |
|---|---|---|---|
| CU-01 | 5 | 3 | Alta |
| CU-02 | 5 | 2 | Alta |
| CU-03 | 5 | 2 | Alta |
| CU-04 | 5 | 2 | Alta |
| CU-06 | 5 | 4 | Alta |
| CU-08 | 5 | 4 | Alta |
| CU-09 | 5 | 5 | Alta |
| CU-10 | 5 | 2 | Alta |
| CU-11 | 4 | 3 | Alta |
| CU-05 | 3 | 1 | Media |
| CU-07 | 3 | 1 | Media |
| CU-12 | 4 | 2 | Media |
| CU-13 | 3 | 1 | Media |
| CU-14 | 3 | 2 | Media |

Iteración 1: CU-01, CU-02, CU-03, CU-04, CU-06, CU-08, CU-09.
Iteración 2: CU-05, CU-07, CU-10, CU-11, CU-12, CU-13, CU-14.

## 2. Escenarios de atributos de calidad

| ID | Atributo | Escenario | Táctica |
|---|---|---|---|
| QA-01 | Modificabilidad | Cambiar la pasarela de pago sin tocar el núcleo | Puerto PasarelaPago + fábrica por configuración |
| QA-02 | Modificabilidad | Cambiar el servicio de mensajería sin tocar el núcleo | Puerto ServicioMensajeria |
| QA-03 | Testabilidad | Demostrar el vencimiento de una reserva sin esperar 10 min | Reloj controlable (puerto Reloj) |
| QA-04 | Testabilidad | Demostrar el cierre de venta sin esperar a la hora real | Reloj controlable |
| QA-05 | Consistencia | No vender por encima del aforo | Regla en servicio_cupo |
| QA-06 | Reusabilidad | Sustituir SQLite por PostgreSQL sin tocar el núcleo | Repositorios contra puerto + DATABASE_URL |
| QA-07 | Auditabilidad | Toda notificación queda registrada | Mensajería simulada a archivo/consola |
| QA-08 | Seguridad mínima | El comprador no repite pago pendiente | Estado de pago en reserva |

## 3. Restricciones
- Núcleo sin frameworks (verificado por scripts/verificar_dependencias.py).
- BD relacional (ADR-0004).
- Tiempo como puerto (ADR-0007).
- 2 personas → doble rol TSPi.

## 4. Preocupaciones arquitectónicas
- Intercambiabilidad de pasarela y mensajería (driver nº 1 del enunciado).
- Regla de negocio del cupo garantizada en un solo lugar (servicio_cupo.py).
- Confirmación tardía con reembolso resuelta en comunes/procesador_resultado_pago.py.
- Trazabilidad SDD entre drivers, specs, issues y commits.
- Deuda técnica conocida: sin control de concurrencia en cupo; login de organizador sin contraseña.