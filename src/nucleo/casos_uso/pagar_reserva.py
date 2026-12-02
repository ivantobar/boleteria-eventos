from src.nucleo.casos_uso.comunes.exigir import exigir
from src.nucleo.casos_uso.comunes.procesador_resultado_pago import (
    ProcesadorResultadoPago,
)
from src.nucleo.dominio.entidades.pago import Pago
from src.nucleo.dominio.excepciones import (
    EstadoInvalido,
    PagoEnCurso,
    VentaCerrada,
)
from src.nucleo.puertos.salida.pasarela_pago import PasarelaPago
from src.nucleo.puertos.salida.reloj import Reloj
from src.nucleo.puertos.salida.repositorios import (
    RepositorioEventos,
    RepositorioPagos,
    RepositorioReservas,
)


class PagarReserva:
    """CU-11: cobra la reserva con la pasarela configurada."""

    def __init__(
        self,
        repo_reservas: RepositorioReservas,
        repo_eventos: RepositorioEventos,
        repo_pagos: RepositorioPagos,
        pasarela: PasarelaPago,
        procesador: ProcesadorResultadoPago,
        reloj: Reloj,
    ):
        self.repo_reservas = repo_reservas
        self.repo_eventos = repo_eventos
        self.repo_pagos = repo_pagos
        self.pasarela = pasarela
        self.procesador = procesador
        self.reloj = reloj

    def ejecutar(self, reserva_id: int, medio_pago: str) -> Pago:
        ahora = self.reloj.ahora()
        reserva = exigir(
            self.repo_reservas.buscar(reserva_id), "La reserva no existe"
        )
        evento = exigir(self.repo_eventos.buscar(reserva.evento_id), "Evento")
        if not evento.venta_abierta(ahora):
            raise VentaCerrada("El evento ya no admite pagos")
        if not reserva.esta_vigente(ahora):
            raise EstadoInvalido("La reserva venció o ya no admite pago")
        self._validar_sin_pago_pendiente(reserva)
        pago = self.repo_pagos.guardar(Pago(reserva.id, reserva.total, ahora))
        cobro = self.pasarela.cobrar(str(pago.id), pago.monto, medio_pago)
        pago.referencia_externa = cobro.referencia_externa
        return self.procesador.procesar(pago, cobro.estado)

    def _validar_sin_pago_pendiente(self, reserva):
        pagos = self.repo_pagos.listar_por_reserva(reserva.id)
        if any(p.esta_pendiente() for p in pagos):
            raise PagoEnCurso(
                "Hay un pago pendiente: espera la respuesta de la pasarela"
            )
