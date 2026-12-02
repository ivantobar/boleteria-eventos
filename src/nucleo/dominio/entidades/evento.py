from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum

from src.nucleo.dominio.entidades.localidad import Localidad
from src.nucleo.dominio.excepciones import (
    DatoInvalido,
    EstadoInvalido,
    NoEncontrado,
)


class EstadoEvento(Enum):
    BORRADOR = "BORRADOR"
    PUBLICADO = "PUBLICADO"
    CANCELADO = "CANCELADO"


@dataclass
class Evento:
    nombre: str
    inicio: datetime
    lugar: str
    organizador_id: int
    id: int | None = None
    estado: EstadoEvento = EstadoEvento.BORRADOR
    localidades: list[Localidad] = field(default_factory=list)

    def __post_init__(self):
        if not self.nombre.strip() or not self.lugar.strip():
            raise DatoInvalido("El evento necesita nombre y lugar")

    def agregar_localidad(self, localidad: Localidad):
        if self.estado != EstadoEvento.BORRADOR:
            raise EstadoInvalido("Un evento publicado no admite cambios")
        self.localidades.append(localidad)

    def publicar(self):
        if self.estado != EstadoEvento.BORRADOR:
            raise EstadoInvalido("Solo se publica un evento en borrador")
        if not self.localidades:
            raise EstadoInvalido("Agrega al menos una localidad")
        self.estado = EstadoEvento.PUBLICADO

    def cancelar(self):
        if self.estado != EstadoEvento.PUBLICADO:
            raise EstadoInvalido("Solo se cancela un evento publicado")
        self.estado = EstadoEvento.CANCELADO

    def venta_abierta(self, ahora: datetime) -> bool:
        publicado = self.estado == EstadoEvento.PUBLICADO
        return publicado and ahora < self.inicio

    def buscar_localidad(self, localidad_id: int) -> Localidad:
        for localidad in self.localidades:
            if localidad.id == localidad_id:
                return localidad
        raise NoEncontrado("La localidad no existe en este evento")
