from abc import ABC, abstractmethod


class GeneradorQR(ABC):
    @abstractmethod
    def generar(self, contenido: str) -> bytes:
        """Devuelve la imagen PNG del código QR."""
