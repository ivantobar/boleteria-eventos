"""Pasarela que decide en el primer intento.

Último dígito de la referencia:
  0 -> RECHAZADO
  1 -> PENDIENTE
  otro -> APROBADO
"""
from src.nucleo.puertos.salida.pasarela_pago import (
    PasarelaPago, ResultadoInicio, ResultadoConfirmacion,
)


class PasarelaSimuladaRapida(PasarelaPago):
    def __init__(self) -> None:
        self._resultados: dict[str, str] = {}

    def iniciar_pago(self, referencia: str, monto: float) -> ResultadoInicio:
        ultimo = referencia[-1] if referencia else "0"
        if ultimo == "0":
            estado = "RECHAZADO"
        elif ultimo == "1":
            estado = "PENDIENTE"
        else:
            estado = "APROBADO"
        self._resultados[referencia] = estado
        return ResultadoInicio(estado)

    def confirmar_pago(self, referencia: str) -> ResultadoConfirmacion:
        return ResultadoConfirmacion(self._resultados.get(referencia, "PENDIENTE"))