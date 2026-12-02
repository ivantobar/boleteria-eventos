from src.nucleo.casos_uso.comunes.emisor_boletas import EmisorBoletas
from src.nucleo.casos_uso.comunes.exigir import exigir
from src.nucleo.casos_uso.comunes.servicio_cupo import ServicioCupo
from src.nucleo.casos_uso.comunes.servicio_reembolso import ServicioReembolso
from src.nucleo.dominio.entidades.evento import EstadoEvento
from src.nucleo.dominio.entidades.pago import EstadoPago
from src.nucleo.dominio.entidades.reserva import EstadoReserva
from src.nucleo.puertos.salida.reloj import Reloj
from src.nucleo.puertos.salida.repositorios import (
    RepositorioCompradores,
    RepositorioEventos,
    RepositorioPagos,
    RepositorioReservas,
)


class ProcesadorResultadoPago:
    """Aplica el resultado de un pago (inmediato o tardío) al sistema."""

    def __init__(
        self,
        repo_pagos: RepositorioPagos,
        repo_reservas: RepositorioReservas,
        repo_eventos: RepositorioEventos,
        repo_compradores: RepositorioCompradores,
        servicio_cupo: ServicioCupo,
        emisor: EmisorBoletas,
        reembolso: ServicioReembolso,
        reloj: Reloj,
    ):
        self.repo_pagos = repo_pagos
        self.repo_reservas = repo_reservas
        self.repo_eventos = repo_eventos
        self.repo_compradores = repo_compradores
        self.servicio_cupo = servicio_cupo
        self.emisor = emisor
        self.reembolso = reembolso
        self.reloj = reloj

    def procesar(self, pago, resultado: EstadoPago):
        if resultado == EstadoPago.APROBADO:
            return self._aprobar(pago)
        if resultado == EstadoPago.RECHAZADO:
            pago.rechazar()
        return self.repo_pagos.guardar(pago)

    def _aprobar(self, pago):
        reserva = exigir(self.repo_reservas.buscar(pago.reserva_id), "Reserva")
        evento = exigir(self.repo_eventos.buscar(reserva.evento_id), "Evento")
        comprador = self.repo_compradores.buscar(reserva.comprador_id)
        motivo = self._motivo_para_reembolsar(reserva, evento)
        if motivo:
            return self.reembolso.reembolsar_pago(
                pago, evento, comprador, motivo
            )
        pago.aprobar()
        reserva.marcar_pagada()
        self.repo_reservas.guardar(reserva)
        self.emisor.emitir(reserva, evento, comprador)
        return self.repo_pagos.guardar(pago)

    def _motivo_para_reembolsar(self, reserva, evento) -> str | None:
        """None si la compra se puede confirmar; si no, la razón."""
        ahora = self.reloj.ahora()
        if evento.estado == EstadoEvento.CANCELADO:
            return "el evento fue cancelado"
        if reserva.estado != EstadoReserva.VIGENTE:
            return "la reserva ya no estaba disponible"
        if ahora >= evento.inicio:
            return "el evento ya inició"
        if reserva.esta_vigente(ahora):
            return None
        return self._motivo_por_cupo(reserva, evento, ahora)

    def _motivo_por_cupo(self, reserva, evento, ahora) -> str | None:
        """Confirmación tardía: solo se confirma si todavía hay cupo."""
        localidad = evento.buscar_localidad(reserva.localidad_id)
        cupo = self.servicio_cupo.disponible(localidad, ahora)
        return None if cupo >= reserva.cantidad else "ya no hay cupo"
