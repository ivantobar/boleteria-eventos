from dataclasses import dataclass
from datetime import datetime
from enum import Enum

from src.nucleo.dominio.excepciones import EstadoInvalido


class EstadoPago(Enum):
    PENDIENTE = "PENDIENTE"
    APROBADO = "APROBADO"
    RECHAZADO = "RECHAZADO"
    REEMBOLSADO = "REEMBOLSADO"


@dataclass
class Pago:
    reserva_id: int
    monto: int
    creado_en: datetime
    id: int | None = None
    estado: EstadoPago = EstadoPago.PENDIENTE
    referencia_externa: str = ""

    def esta_pendiente(self) -> bool:
        return self.estado == EstadoPago.PENDIENTE

    def aprobar(self):
        self._exigir_pendiente()
        self.estado = EstadoPago.APROBADO

    def rechazar(self):
        self._exigir_pendiente()
        self.estado = EstadoPago.RECHAZADO

    def reembolsar(self):
        if self.estado not in (EstadoPago.PENDIENTE, EstadoPago.APROBADO):
            raise EstadoInvalido("Este pago no se puede reembolsar")
        self.estado = EstadoPago.REEMBOLSADO

    def _exigir_pendiente(self):
        if not self.esta_pendiente():
            raise EstadoInvalido("El pago ya fue resuelto")
