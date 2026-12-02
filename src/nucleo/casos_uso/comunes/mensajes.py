"""Construcción de las notificaciones que envía el sistema."""

from src.nucleo.puertos.salida.servicio_mensajeria import (
    Adjunto,
    Notificacion,
)


def notificacion_boletas(comprador, evento, boletas) -> Notificacion:
    codigos = ", ".join(b.codigo for b in boletas)
    adjuntos = tuple(Adjunto(f"{b.codigo}.png", b.imagen_qr) for b in boletas)
    return Notificacion(
        correo=comprador.correo,
        celular=comprador.celular,
        asunto=f"Tus boletas para {evento.nombre}",
        mensaje=f"Pago aprobado. Códigos de tus boletas: {codigos}",
        adjuntos=adjuntos,
    )


def notificacion_reembolso(comprador, evento, monto, motivo) -> Notificacion:
    return Notificacion(
        correo=comprador.correo,
        celular=comprador.celular,
        asunto=f"Reembolso de tu compra para {evento.nombre}",
        mensaje=f"Te reembolsamos ${monto:,} porque {motivo}.",
    )


def notificacion_cancelacion(comprador, evento, hubo_pago) -> Notificacion:
    detalle = (
        "Tu pago será reembolsado." if hubo_pago else "Tu reserva se anuló."
    )
    return Notificacion(
        correo=comprador.correo,
        celular=comprador.celular,
        asunto=f"Evento cancelado: {evento.nombre}",
        mensaje=f"El organizador canceló el evento. {detalle}",
    )
