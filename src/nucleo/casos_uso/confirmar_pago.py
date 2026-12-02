from src.nucleo.casos_uso.comunes.exigir import exigir
from src.nucleo.casos_uso.comunes.procesador_resultado_pago import (
    ProcesadorResultadoPago,
)
from src.nucleo.dominio.entidades.pago import EstadoPago
from src.nucleo.puertos.salida.repositorios import RepositorioPagos


class ConfirmarPago:
    """CU-12: la pasarela informa el resultado de un pago pendiente."""

    def __init__(
        self,
        repo_pagos: RepositorioPagos,
        procesador: ProcesadorResultadoPago,
    ):
        self.repo_pagos = repo_pagos
        self.procesador = procesador

    def ejecutar(self, referencia_externa: str, resultado: EstadoPago):
        pago = exigir(
            self.repo_pagos.buscar_por_referencia(referencia_externa),
            "No existe un pago con esa referencia",
        )
        if not pago.esta_pendiente():
            return pago
        return self.procesador.procesar(pago, resultado)
