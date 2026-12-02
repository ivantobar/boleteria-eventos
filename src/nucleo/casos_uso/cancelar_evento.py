from src.nucleo.casos_uso.comunes.exigir import exigir
from src.nucleo.casos_uso.comunes.mensajes import notificacion_cancelacion
from src.nucleo.casos_uso.comunes.servicio_reembolso import ServicioReembolso
from src.nucleo.dominio.entidades.reserva import EstadoReserva
from src.nucleo.puertos.salida.reloj import Reloj
from src.nucleo.puertos.salida.repositorios import (
    RepositorioCompradores,
    RepositorioEventos,
    RepositorioReservas,
)
from src.nucleo.puertos.salida.servicio_mensajeria import ServicioMensajeria


class CancelarEvento:
    """CU-05: anula reservas, reembolsa boletas pagadas y notifica."""

    def __init__(
        self,
        repo_eventos: RepositorioEventos,
        repo_reservas: RepositorioReservas,
        repo_compradores: RepositorioCompradores,
        reembolso: ServicioReembolso,
        mensajeria: ServicioMensajeria,
        reloj: Reloj,
    ):
        self.repo_eventos = repo_eventos
        self.repo_reservas = repo_reservas
        self.repo_compradores = repo_compradores
        self.reembolso = reembolso
        self.mensajeria = mensajeria
        self.reloj = reloj

    def ejecutar(self, evento_id: int):
        evento = exigir(
            self.repo_eventos.buscar(evento_id), "El evento no existe"
        )
        evento.cancelar()
        self.repo_eventos.guardar(evento)
        ahora = self.reloj.ahora()
        for reserva in self.repo_reservas.listar_por_evento(evento.id):
            if reserva.esta_activa(ahora):
                self._anular(reserva, evento)
        return evento

    def _anular(self, reserva, evento):
        estaba_pagada = reserva.estado == EstadoReserva.PAGADA
        if estaba_pagada:
            self.reembolso.reembolsar_reserva(reserva)
        reserva.anular()
        self.repo_reservas.guardar(reserva)
        comprador = self.repo_compradores.buscar(reserva.comprador_id)
        self.mensajeria.enviar(
            notificacion_cancelacion(comprador, evento, estaba_pagada)
        )
