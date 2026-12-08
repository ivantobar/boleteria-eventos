"""Pasarela que siempre queda pendiente hasta confirmar."""
from src.nucleo.puertos.salida.pasarela_pago import (
    PasarelaPago, ResultadoInicio, ResultadoConfirmacion,
)


class PasarelaSimuladaDiferida(PasarelaPago):
    def __init__(self) -> None:
        self._confirmados: dict[str, str] = {}

    def iniciar_pago(self, referencia: str, monto: float) -> ResultadoInicio:
        return ResultadoInicio("PENDIENTE")

    def confirmar_pago(self, referencia: str) -> ResultadoConfirmacion:
        # la primera consulta aprueba; el resto ya está confirmado
        self._confirmados.setdefault(referencia, "APROBADO")
        return ResultadoConfirmacion(self._confirmados[referencia]) 