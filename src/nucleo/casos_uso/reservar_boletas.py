from src.nucleo.casos_uso.comunes.exigir import exigir
from src.nucleo.casos_uso.comunes.servicio_cupo import ServicioCupo
from src.nucleo.dominio.entidades.comprador import Comprador
from src.nucleo.dominio.entidades.reserva import Reserva
from src.nucleo.dominio.excepciones import (
    CupoInsuficiente,
    LimiteBoletasExcedido,
    VentaCerrada,
)
from src.nucleo.dominio.reglas import MAX_BOLETAS_POR_EVENTO
from src.nucleo.dominio.servicios.politica_tarifas import porcentaje_descuento
from src.nucleo.puertos.salida.consulta_sia import ConsultaSIA
from src.nucleo.puertos.salida.reloj import Reloj
from src.nucleo.puertos.salida.repositorios import (
    RepositorioCompradores,
    RepositorioEventos,
    RepositorioReservas,
)


class ReservarBoletas:
    """CU-09: aparta de 1 a 4 boletas durante 10 minutos."""

    def __init__(
        self,
        repo_eventos: RepositorioEventos,
        repo_compradores: RepositorioCompradores,
        repo_reservas: RepositorioReservas,
        servicio_cupo: ServicioCupo,
        sia: ConsultaSIA,
        reloj: Reloj,
    ):
        self.repo_eventos = repo_eventos
        self.repo_compradores = repo_compradores
        self.repo_reservas = repo_reservas
        self.servicio_cupo = servicio_cupo
        self.sia = sia
        self.reloj = reloj

    def ejecutar(
        self, evento_id, localidad_id, cantidad, documento, correo, celular
    ) -> Reserva:
        ahora = self.reloj.ahora()
        evento = exigir(
            self.repo_eventos.buscar(evento_id), "El evento no existe"
        )
        if not evento.venta_abierta(ahora):
            raise VentaCerrada("El evento no admite reservas")
        localidad = evento.buscar_localidad(localidad_id)
        comprador = self._registrar(documento, correo, celular)
        activas = self._reservas_activas(comprador, evento, ahora)
        self._validar_limite(activas, cantidad)
        if cantidad > self.servicio_cupo.disponible(localidad, ahora):
            raise CupoInsuficiente("No hay cupo suficiente en la localidad")
        porcentaje = self._descuento(documento, activas)
        reserva = Reserva(
            comprador_id=comprador.id,
            evento_id=evento.id,
            localidad_id=localidad.id,
            cantidad=cantidad,
            precio_unitario=localidad.precio,
            porcentaje_descuento=porcentaje,
            creada_en=ahora,
        )
        return self.repo_reservas.guardar(reserva)

    def _registrar(self, documento, correo, celular) -> Comprador:
        existente = self.repo_compradores.buscar_por_documento(documento)
        if existente is None:
            nuevo = Comprador(
                documento.strip(), correo.strip(), celular.strip()
            )
            return self.repo_compradores.guardar(nuevo)
        existente.verificar_correo(correo)
        return existente

    def _reservas_activas(self, comprador, evento, ahora) -> list[Reserva]:
        reservas = self.repo_reservas.listar_por_comprador_y_evento(
            comprador.id, evento.id
        )
        return [r for r in reservas if r.esta_activa(ahora)]

    def _validar_limite(self, activas, cantidad):
        total = sum(r.cantidad for r in activas) + cantidad
        if total > MAX_BOLETAS_POR_EVENTO:
            raise LimiteBoletasExcedido(
                "Máximo 4 boletas por evento (reservas vigentes y pagadas)"
            )

    def _descuento(self, documento, activas) -> int:
        """El descuento aplica a una sola boleta por evento."""
        if any(r.porcentaje_descuento > 0 for r in activas):
            return 0
        return porcentaje_descuento(self.sia.consultar_vinculos(documento))
