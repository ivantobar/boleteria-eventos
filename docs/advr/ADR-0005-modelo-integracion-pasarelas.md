# ADR-0005 — Modelo de integración con las pasarelas de pago

- Estado: Aceptado
- Fecha: Semana 0

## Contexto
El enunciado exige que la pasarela de pago pueda cambiarse sin tocar el dominio ni los casos de uso, y probar con dos pasarelas. El resultado de un pago puede ser aprobado, rechazado o pendiente, y hay confirmación tardía.

## Alternativas
- Llamada síncrona con retorno único: simple pero no representa "pendiente".
- Puerto único PasarelaPago con dos métodos (iniciar y confirmar) y dos adaptadores simulados: uno decide síncrono y otro devuelve pendiente y confirma por consulta. Esta opción modela la realidad y sigue siendo simple.

## Decisión
Puerto PasarelaPago con:
- iniciar_pago(referencia, monto) -> ResultadoInicio (APROBADO / RECHAZADO / PENDIENTE)
- confirmar_pago(referencia) -> ResultadoConfirmacion (APROBADO / RECHAZADO / PENDIENTE)

Dos adaptadores simulados:
1. PasarelaSimuladaRapida: decide en iniciar_pago según último dígito de la tarjeta (0 rechaza, 1 pendiente, otros aprueba).
2. PasarelaSimuladaDiferida: siempre devuelve PENDIENTE en iniciar y resuelve en confirmar.

## Consecuencias
- El caso de uso PagarReserva no sabe de tarjetas ni de lógica de pasarela; solo invoca el puerto.
- ConfirmarPago y ListarPagosPendientes son los únicos casos que consultan confirmar_pago.
- Cambiar de pasarela = cambiar PASARELA= en .env (la fábrica selecciona el adaptador).
- Los adaptadores simulan el comportamiento; nunca llaman a servicios reales.
- La regla de negocio del pendiente (no se puede pagar dos veces la misma reserva) vive en reservar/pagar y no en el adaptador.