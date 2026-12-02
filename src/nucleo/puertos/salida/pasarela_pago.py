from abc import ABC, abstractmethod
from dataclasses import dataclass

from src.nucleo.dominio.entidades.pago import EstadoPago


@dataclass(frozen=True)
class ResultadoCobro:
    estado: EstadoPago
    referencia_externa: str


class PasarelaPago(ABC):
    @abstractmethod
    def cobrar(
        self, referencia: str, monto: int, medio_pago: str
    ) -> ResultadoCobro: ...

    @abstractmethod
    def reembolsar(self, referencia_externa: str, monto: int) -> None: ...
