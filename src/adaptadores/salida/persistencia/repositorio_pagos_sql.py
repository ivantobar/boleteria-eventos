from src.adaptadores.salida.persistencia.base_datos import PagoModelo
from src.nucleo.dominio.entidades.pago import EstadoPago, Pago
from src.nucleo.puertos.salida.repositorios import RepositorioPagos


class RepositorioPagosSql(RepositorioPagos):
    def __init__(self, fabrica):
        self._fabrica = fabrica

    def guardar(self, pago: Pago) -> Pago:
        with self._fabrica() as sesion:
            if pago.id is None:
                modelo = PagoModelo(
                    reserva_id=pago.reserva_id,
                    monto=pago.monto,
                    creado_en=pago.creado_en,
                    estado=pago.estado.value,
                    referencia_externa=pago.referencia_externa,
                )
                sesion.add(modelo)
            else:
                modelo = sesion.get(PagoModelo, pago.id)
                modelo.estado = pago.estado.value
                modelo.referencia_externa = pago.referencia_externa
            sesion.commit()
            sesion.refresh(modelo)
            return self._a_entidad(modelo)

    def buscar_por_referencia(self, referencia: str) -> Pago | None:
        with self._fabrica() as sesion:
            modelo = (
                sesion.query(PagoModelo)
                .filter(PagoModelo.referencia_externa == referencia.strip())
                .first()
            )
            return self._a_entidad(modelo) if modelo else None

    def listar_por_reserva(self, reserva_id: int) -> list[Pago]:
        with self._fabrica() as sesion:
            modelos = (
                sesion.query(PagoModelo)
                .filter(PagoModelo.reserva_id == reserva_id)
                .all()
            )
            return [self._a_entidad(m) for m in modelos]

    def listar_pendientes(self) -> list[Pago]:
        with self._fabrica() as sesion:
            modelos = (
                sesion.query(PagoModelo)
                .filter(PagoModelo.estado == EstadoPago.PENDIENTE.value)
                .all()
            )
            return [self._a_entidad(m) for m in modelos]

    @staticmethod
    def _a_entidad(modelo: PagoModelo) -> Pago:
        return Pago(
            id=modelo.id,
            reserva_id=modelo.reserva_id,
            monto=modelo.monto,
            creado_en=modelo.creado_en,
            estado=EstadoPago(modelo.estado),
            referencia_externa=modelo.referencia_externa,
        )
