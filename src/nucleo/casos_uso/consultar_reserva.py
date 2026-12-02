from src.nucleo.casos_uso.comunes.exigir import exigir
from src.nucleo.casos_uso.dtos import VistaReserva
from src.nucleo.puertos.salida.reloj import Reloj
from src.nucleo.puertos.salida.repositorios import (
    RepositorioBoletas,
    RepositorioEventos,
    RepositorioPagos,
    RepositorioReservas,
)


class ConsultarReserva:
    """CU-10: estado de la reserva, sus pagos y sus boletas."""

    def __init__(
        self,
        repo_reservas: RepositorioReservas,
        repo_eventos: RepositorioEventos,
        repo_pagos: RepositorioPagos,
        repo_boletas: RepositorioBoletas,
        reloj: Reloj,
    ):
        self.repo_reservas = repo_reservas
        self.repo_eventos = repo_eventos
        self.repo_pagos = repo_pagos
        self.repo_boletas = repo_boletas
        self.reloj = reloj

    def ejecutar(self, reserva_id: int) -> VistaReserva:
        ahora = self.reloj.ahora()
        reserva = exigir(
            self.repo_reservas.buscar(reserva_id), "La reserva no existe"
        )
        evento = exigir(self.repo_eventos.buscar(reserva.evento_id), "Evento")
        pagos = self.repo_pagos.listar_por_reserva(reserva.id)
        pendiente = any(p.esta_pendiente() for p in pagos)
        vigente = reserva.esta_vigente(ahora)
        restante = (reserva.expira_en - ahora).total_seconds()
        return VistaReserva(
            reserva=reserva,
            evento=evento,
            localidad=evento.buscar_localidad(reserva.localidad_id),
            pagos=pagos,
            boletas=self.repo_boletas.listar_por_reserva(reserva.id),
            vigente=vigente,
            segundos_restantes=max(0, int(restante)) if vigente else 0,
            puede_pagar=vigente
            and evento.venta_abierta(ahora)
            and not pendiente,
            pago_pendiente=pendiente,
        )
