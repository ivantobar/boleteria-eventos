# Vista lógica

## Capas
┌─────────────────────────────────────────────────────────────┐
│  Adaptadores de entrada (web)                               │
│  FastAPI + Jinja2 — rutas admin y comprador                 │
└───────────────────────┬─────────────────────────────────────┘
                        │ invoca casos de uso
┌───────────────────────▼─────────────────────────────────────┐
│  NÚCLEO                                                     │
│  ┌───────────────────────────────────────────────────────┐  │
│  │ Casos de uso (14) + comunes                           │  │
│  │   reservar_boletas, pagar_reserva, confirmar_pago,    │  │
│  │   cancelar_evento, ...                                │  │
│  └────────────────────┬──────────────────────────────────┘  │
│                       │ usa                                 │
│  ┌────────────────────▼──────────────────────────────────┐  │
│  │ Dominio: entidades + reglas + tarifas + excepciones   │  │
│  └───────────────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────────────┐  │
│  │ Puertos de salida (interfaces):                       │  │
│  │   repositorios, pasarela, mensajería, SIA, reloj,     │  │
│  │   generador QR, generador códigos                     │  │
│  └───────────────────────────────────────────────────────┘  │
└───────────────────────┬─────────────────────────────────────┘
                        │ implementados por
┌───────────────────────▼─────────────────────────────────────┐
│  Adaptadores de salida                                      │
│  persistencia, pasarelas, mensajería, SIA, reloj, QR,       │
│  códigos                                                    │
└─────────────────────────────────────────────────────────────┘

## Entidades principales
- Evento (nombre, fecha, hora, lugar, estado, localidades).
- Localidad (nombre, aforo, precio).
- Reserva (comprador, localidad, cantidad, creada_en, vence_en, estado).
- Pago (reserva, monto, estado: pendiente/aprobado/rechazado/reembolsado).
- Boleta (código, reserva, qr).
- Comprador (documento, correo, celular).
- Organizador (correo).
- Vinculo (comprador ↔ reservas vigentes + pagadas por evento; sirve para la regla de 4 boletas).

## Reglas modeladas
- reglas.py: cupo, límite de 4, plazo de 10 min, descuentos por tipo de público, cierre de venta.
- politica_tarifas.py: 50 % estudiante, 30 % egresado, 0 % público; descuento solo a la boleta del comprador.
- servicio_cupo.py: calcula cupo disponible = aforo − pagadas − vigentes.