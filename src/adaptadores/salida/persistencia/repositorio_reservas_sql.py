from src.adaptadores.salida.persistencia.base_datos import ReservaModelo
from src.nucleo.dominio.entidades.reserva import EstadoReserva, Reserva
from src.nucleo.puertos.salida.repositorios import RepositorioReservas


class RepositorioReservasSql(RepositorioReservas):
    def __init__(self, fabrica):
        self._fabrica = fabrica

    def guardar(self, reserva: Reserva) -> Reserva:
        with self._fabrica() as sesion:
            if reserva.id is None:
                modelo = ReservaModelo(
                    comprador_id=reserva.comprador_id,
                    evento_id=reserva.evento_id,
                    localidad_id=reserva.localidad_id,
                    cantidad=reserva.cantidad,
                    precio_unitario=reserva.precio_unitario,
                    porcentaje_descuento=reserva.porcentaje_descuento,
                    creada_en=reserva.creada_en,
                    estado=reserva.estado.value,
                )
                sesion.add(modelo)
            else:
                modelo = sesion.get(ReservaModelo, reserva.id)
                modelo.estado = reserva.estado.value
            sesion.commit()
            sesion.refresh(modelo)
            return self._a_entidad(modelo)

    def buscar(self, reserva_id: int) -> Reserva | None:
        with self._fabrica() as sesion:
            modelo = sesion.get(ReservaModelo, reserva_id)
            return self._a_entidad(modelo) if modelo else None

    def listar_por_localidad(self, localidad_id: int) -> list[Reserva]:
        with self._fabrica() as sesion:
            modelos = (
                sesion.query(ReservaModelo)
                .filter(ReservaModelo.localidad_id == localidad_id)
                .all()
            )
            return [self._a_entidad(m) for m in modelos]

    def listar_por_evento(self, evento_id: int) -> list[Reserva]:
        with self._fabrica() as sesion:
            modelos = (
                sesion.query(ReservaModelo)
                .filter(ReservaModelo.evento_id == evento_id)
                .all()
            )
            return [self._a_entidad(m) for m in modelos]

    def listar_por_comprador_y_evento(
        self, comprador_id: int, evento_id: int
    ) -> list[Reserva]:
        with self._fabrica() as sesion:
            modelos = (
                sesion.query(ReservaModelo)
                .filter(
                    ReservaModelo.comprador_id == comprador_id,
                    ReservaModelo.evento_id == evento_id,
                )
                .all()
            )
            return [self._a_entidad(m) for m in modelos]

    @staticmethod
    def _a_entidad(modelo: ReservaModelo) -> Reserva:
        return Reserva(
            id=modelo.id,
            comprador_id=modelo.comprador_id,
            evento_id=modelo.evento_id,
            localidad_id=modelo.localidad_id,
            cantidad=modelo.cantidad,
            precio_unitario=modelo.precio_unitario,
            porcentaje_descuento=modelo.porcentaje_descuento,
            creada_en=modelo.creada_en,
            estado=EstadoReserva(modelo.estado),
        )
