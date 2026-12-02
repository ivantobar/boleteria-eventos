# Vista de procesos

## Secuencia — Reservar boletas (CU-06)
Comprador       Web(FastAPI)      Caso de uso ReservarBoletas    Dominio
   │──POST /eventos/{id}/reservar──▶│                              │
   │                                │──consultar aforo/localidad──▶│
   │                                │──consultar pagadas+vigentes──▶│
   │                                │──verificar ≤4 por comprador──▶│
   │                                │──crear Reserva (10 min)──────▶│
   │                                │◀──────Reserva creada─────────│
   │◀──HTML "reserva #N vence en 10:00"──────────│

## Secuencia — Pagar reserva (CU-08)
Comprador  Web    PagarReserva    PasarelaPago   RepositorioPagos   Mensajería
   │──POST /reservas/{id}/pagar──▶│                  │                  │
   │                              │──iniciar_pago───▶│                  │
   │                              │◀─APROBADO/RECHAZADO/PENDIENTE       │
   │                              │──guardar Pago───▶│                  │
   │                              │──si APROBADO: emitir boletas + QR──▶│
   │◀──HTML estado del pago───────│                                      │

## Secuencia — Confirmar pago tardío (CU-09)
Pasarela (webhook/simulador)   ConfirmarPago   ProcesadorResultadoPago   Cupo   Reembolso
   │──POST /pagos/{ref}/confirmar──▶│                                       │        │
   │                                │──¿reserva vigente?                    │        │
   │                                │  ├─ sí y hay cupo → aprobar y emitir  │        │
   │                                │  ├─ no hay cupo → reembolsar          │        │
   │                                │  └─ pasó hora inicio → reembolsar     │        │
   │◀──────ACK─────────────────────│                                       │        │

## Secuencia — Cancelar evento (CU-11)
Organizador  Web   CancelarEvento   Repositorios   Pasarela   Mensajería
   │──POST /admin/eventos/{id}/cancelar──▶│              │          │
   │                                      │──anular reservas vigentes          │
   │                                      │──reembolsar pagadas──▶│          │
   │                                      │──notificar compradores──────────▶│
   │◀────────HTML confirmación────────────│                                   │