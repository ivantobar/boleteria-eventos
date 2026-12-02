from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class Adjunto:
    nombre: str
    contenido: bytes


@dataclass(frozen=True)
class Notificacion:
    correo: str
    celular: str
    asunto: str
    mensaje: str
    adjuntos: tuple[Adjunto, ...] = ()


class ServicioMensajeria(ABC):
    @abstractmethod
    def enviar(self, notificacion: Notificacion) -> None: ...
