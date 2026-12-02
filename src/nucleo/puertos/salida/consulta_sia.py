from abc import ABC, abstractmethod

from src.nucleo.dominio.entidades.vinculo import Vinculo


class ConsultaSIA(ABC):
    @abstractmethod
    def consultar_vinculos(self, documento: str) -> set[Vinculo]: ...
