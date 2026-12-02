from src.nucleo.dominio.entidades.pago import Pago
from src.nucleo.puertos.salida.repositorios import RepositorioPagos


class ListarPagosPendientes:
    """CU-14: apoyo del simulador de la pasarela."""

    def __init__(self, repo_pagos: RepositorioPagos):
        self.repo_pagos = repo_pagos

    def ejecutar(self) -> list[Pago]:
        return self.repo_pagos.listar_pendientes()
