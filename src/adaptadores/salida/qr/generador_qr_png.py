from io import BytesIO

import qrcode

from src.nucleo.puertos.salida.generador_qr import GeneradorQR


class GeneradorQRPng(GeneradorQR):
    def generar(self, contenido: str) -> bytes:
        imagen = qrcode.make(contenido)
        buffer = BytesIO()
        imagen.save(buffer, format="PNG")
        return buffer.getvalue()
