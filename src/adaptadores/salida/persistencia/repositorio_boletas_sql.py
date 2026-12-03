from src.adaptadores.salida.persistencia.base_datos import BoletaModelo
from src.nucleo.dominio.entidades.boleta import Boleta, EstadoBoleta
from src.nucleo.puertos.salida.repositorios import RepositorioBoletas


class RepositorioBoletasSql(RepositorioBoletas):
    def __init__(self, fabrica):
        self._fabrica = fabrica

    def guardar(self, boleta: Boleta) -> Boleta:
        with self._fabrica() as sesion:
            if boleta.id is None:
                modelo = BoletaModelo(
                    reserva_id=boleta.reserva_id,
                    evento_id=boleta.evento_id,
                    localidad_id=boleta.localidad_id,
                    comprador_id=boleta.comprador_id,
                    codigo=boleta.codigo,
                    imagen_qr=boleta.imagen_qr,
                    estado=boleta.estado.value,
                )
                sesion.add(modelo)
            else:
                modelo = sesion.get(BoletaModelo, boleta.id)
                modelo.estado = boleta.estado.value
            sesion.commit()
            sesion.refresh(modelo)
            return self._a_entidad(modelo)

    def listar_por_reserva(self, reserva_id: int) -> list[Boleta]:
        with self._fabrica() as sesion:
            modelos = (
                sesion.query(BoletaModelo)
                .filter(BoletaModelo.reserva_id == reserva_id)
                .all()
            )
            return [self._a_entidad(m) for m in modelos]

    def listar_por_comprador(self, comprador_id: int) -> list[Boleta]:
        with self._fabrica() as sesion:
            modelos = (
                sesion.query(BoletaModelo)
                .filter(BoletaModelo.comprador_id == comprador_id)
                .all()
            )
            return [self._a_entidad(m) for m in modelos]

    @staticmethod
    def _a_entidad(modelo: BoletaModelo) -> Boleta:
        return Boleta(
            id=modelo.id,
            reserva_id=modelo.reserva_id,
            evento_id=modelo.evento_id,
            localidad_id=modelo.localidad_id,
            comprador_id=modelo.comprador_id,
            codigo=modelo.codigo,
            imagen_qr=modelo.imagen_qr,
            estado=EstadoBoleta(modelo.estado),
        )
