from datetime import datetime
from pathlib import Path

from src.nucleo.puertos.salida.servicio_mensajeria import (
    Notificacion,
    ServicioMensajeria,
)


class MensajeriaArchivo(ServicioMensajeria):
    def __init__(self, ruta: Path | str):
        self.ruta = Path(ruta)

    def enviar(self, notificacion: Notificacion) -> None:
        self.ruta.parent.mkdir(parents=True, exist_ok=True)
        adj = ", ".join(a.nombre for a in notificacion.adjuntos) or "ninguno"
        marca = datetime.now().isoformat(timespec="seconds")
        bloque = (
            f"[{marca}] PARA: {notificacion.correo} | "
            f"CEL: {notificacion.celular}\n"
            f"ASUNTO: {notificacion.asunto}\n"
            f"MENSAJE: {notificacion.mensaje}\n"
            f"ADJUNTOS: {adj}\n"
            + "-" * 60
            + "\n"
        )
        with self.ruta.open("a", encoding="utf-8") as archivo:
            archivo.write(bloque)
