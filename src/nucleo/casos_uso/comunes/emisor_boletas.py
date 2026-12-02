from src.nucleo.casos_uso.comunes.mensajes import notificacion_boletas
from src.nucleo.dominio.entidades.boleta import Boleta
from src.nucleo.puertos.salida.generador_codigos import GeneradorCodigos
from src.nucleo.puertos.salida.generador_qr import GeneradorQR
from src.nucleo.puertos.salida.repositorios import RepositorioBoletas
from src.nucleo.puertos.salida.servicio_mensajeria import ServicioMensajeria


class EmisorBoletas:
    """Emite una boleta por cupo reservado y se las envía al comprador."""

    def __init__(
        self,
        repo_boletas: RepositorioBoletas,
        generador_codigos: GeneradorCodigos,
        generador_qr: GeneradorQR,
        mensajeria: ServicioMensajeria,
    ):
        self.repo_boletas = repo_boletas
        self.generador_codigos = generador_codigos
        self.generador_qr = generador_qr
        self.mensajeria = mensajeria

    def emitir(self, reserva, evento, comprador) -> list[Boleta]:
        boletas = [self._crear(reserva) for _ in range(reserva.cantidad)]
        guardadas = [self.repo_boletas.guardar(b) for b in boletas]
        self.mensajeria.enviar(
            notificacion_boletas(comprador, evento, guardadas)
        )
        return guardadas

    def _crear(self, reserva) -> Boleta:
        codigo = self.generador_codigos.generar()
        return Boleta(
            reserva_id=reserva.id,
            evento_id=reserva.evento_id,
            localidad_id=reserva.localidad_id,
            comprador_id=reserva.comprador_id,
            codigo=codigo,
            imagen_qr=self.generador_qr.generar(codigo),
        )
