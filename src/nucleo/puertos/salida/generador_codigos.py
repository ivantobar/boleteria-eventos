from abc import ABC, abstractmethod


class GeneradorCodigos(ABC):
    @abstractmethod
    def generar(self) -> str:
        """Devuelve un código único, aleatorio y no consecutivo."""
