from src.nucleo.casos_uso.comunes.mensajes import notificacion_reembolso
from src.nucleo.dominio.entidades.pago import EstadoPago
from src.nucleo.puertos.salida.pasarela_pago import PasarelaPago
from src.nucleo.puertos.salida.repositorios import (
    RepositorioBoletas,
    RepositorioPagos,
)
from src.nucleo.puertos.salida.servicio_mensajeria import ServicioMensajeria


class ServicioReembolso:
    def __init__(
        self,
        repo_pagos: RepositorioPagos,
        repo_boletas: RepositorioBoletas,
        pasarela: PasarelaPago,
        mensajeria: ServicioMensajeria,
    ):
        self.repo_pagos = repo_pagos
        self.repo_boletas = repo_boletas
        self.pasarela = pasarela
        self.mensajeria = mensajeria

    def reembolsar_reserva(self, reserva):
        """Devuelve el dinero de una reserva pagada y anula sus boletas."""
        for pago in self.repo_pagos.listar_por_reserva(reserva.id):
            if pago.estado == EstadoPago.APROBADO:
                self._devolver_dinero(pago)
        for boleta in self.repo_boletas.listar_por_reserva(reserva.id):
            boleta.reembolsar()
            self.repo_boletas.guardar(boleta)

    def reembolsar_pago(self, pago, evento, comprador, motivo):
        """Reembolso automático de un pago que no se pudo confirmar."""
        pago = self._devolver_dinero(pago)
        self.mensajeria.enviar(
            notificacion_reembolso(comprador, evento, pago.monto, motivo)
        )
        return pago

    def _devolver_dinero(self, pago):
        self.pasarela.reembolsar(pago.referencia_externa, pago.monto)
        pago.reembolsar()
        return self.repo_pagos.guardar(pago)
