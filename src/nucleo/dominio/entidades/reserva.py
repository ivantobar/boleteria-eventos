from dataclasses import dataclass
from datetime import datetime, timedelta
from enum import Enum

from src.nucleo.dominio.excepciones import DatoInvalido, EstadoInvalido
from src.nucleo.dominio.reglas import MAX_BOLETAS_POR_EVENTO, MINUTOS_APARTADO


class EstadoReserva(Enum):
    VIGENTE = "VIGENTE"
    PAGADA = "PAGADA"
    ANULADA = "ANULADA"


@dataclass
class Reserva:
    comprador_id: int
    evento_id: int
    localidad_id: int
    cantidad: int
    precio_unitario: int
    porcentaje_descuento: int
    creada_en: datetime
    id: int | None = None
    estado: EstadoReserva = EstadoReserva.VIGENTE

    def __post_init__(self):
        if not 1 <= self.cantidad <= MAX_BOLETAS_POR_EVENTO:
            raise DatoInvalido("Una reserva tiene de 1 a 4 boletas")

    @property
    def expira_en(self) -> datetime:
        return self.creada_en + timedelta(minutes=MINUTOS_APARTADO)

    @property
    def monto_descuento(self) -> int:
        """El descuento aplica a una sola boleta de la reserva."""
        return self.precio_unitario * self.porcentaje_descuento // 100

    @property
    def total(self) -> int:
        return self.precio_unitario * self.cantidad - self.monto_descuento

    def esta_vigente(self, ahora: datetime) -> bool:
        vigente = self.estado == EstadoReserva.VIGENTE
        return vigente and ahora < self.expira_en

    def esta_activa(self, ahora: datetime) -> bool:
        """Activa = ocupa cupo: pagada o vigente."""
        pagada = self.estado == EstadoReserva.PAGADA
        return pagada or self.esta_vigente(ahora)

    def marcar_pagada(self):
        if self.estado != EstadoReserva.VIGENTE:
            raise EstadoInvalido("La reserva ya no admite pago")
        self.estado = EstadoReserva.PAGADA

    def anular(self):
        self.estado = EstadoReserva.ANULADA
