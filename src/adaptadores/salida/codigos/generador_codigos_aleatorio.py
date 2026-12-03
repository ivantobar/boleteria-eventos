import secrets

from src.nucleo.puertos.salida.generador_codigos import GeneradorCodigos


class GeneradorCodigosAleatorio(GeneradorCodigos):
    def generar(self) -> str:
        return f"BOL-{secrets.token_hex(4).upper()}"
