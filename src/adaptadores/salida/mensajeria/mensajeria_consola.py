from src.nucleo.puertos.salida.servicio_mensajeria import (
    Notificacion,
    ServicioMensajeria,
)


class MensajeriaConsola(ServicioMensajeria):
    def enviar(self, notificacion: Notificacion) -> None:
        adj = ", ".join(a.nombre for a in notificacion.adjuntos) or "ninguno"
        print("=" * 60)
        print(f"PARA: {notificacion.correo} | CEL: {notificacion.celular}")
        print(f"ASUNTO: {notificacion.asunto}")
        print(f"MENSAJE: {notificacion.mensaje}")
        print(f"ADJUNTOS: {adj}")
        print("=" * 60)
