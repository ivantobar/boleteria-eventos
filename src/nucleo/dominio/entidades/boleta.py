from dataclasses import dataclass, field
from enum import Enum


class EstadoBoleta(Enum):
    VALIDA = "VALIDA"
    REEMBOLSADA = "REEMBOLSADA"


@dataclass
class Boleta:
    reserva_id: int
    evento_id: int
    localidad_id: int
    comprador_id: int
    codigo: str
    imagen_qr: bytes = field(repr=False)
    id: int | None = None
    estado: EstadoBoleta = EstadoBoleta.VALIDA

    def reembolsar(self):
        self.estado = EstadoBoleta.REEMBOLSADA
