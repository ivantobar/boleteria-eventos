from dataclasses import dataclass

from src.nucleo.dominio.entidades.boleta import Boleta
from src.nucleo.dominio.entidades.evento import Evento
from src.nucleo.dominio.entidades.localidad import Localidad
from src.nucleo.dominio.entidades.pago import Pago
from src.nucleo.dominio.entidades.reserva import Reserva


@dataclass
class VistaEvento:
    evento: Evento
    cupos: dict[int, int]
    venta_abierta: bool


@dataclass
class VistaReserva:
    reserva: Reserva
    evento: Evento
    localidad: Localidad
    pagos: list[Pago]
    boletas: list[Boleta]
    vigente: bool
    segundos_restantes: int
    puede_pagar: bool
    pago_pendiente: bool


@dataclass
class VistaBoleta:
    boleta: Boleta
    evento: Evento
    localidad: Localidad
