from src.adaptadores.salida.persistencia.base_datos import CompradorModelo
from src.nucleo.dominio.entidades.comprador import Comprador
from src.nucleo.puertos.salida.repositorios import RepositorioCompradores


class RepositorioCompradoresSql(RepositorioCompradores):
    def __init__(self, fabrica):
        self._fabrica = fabrica

    def guardar(self, comprador: Comprador) -> Comprador:
        with self._fabrica() as sesion:
            if comprador.id is None:
                modelo = CompradorModelo(
                    documento=comprador.documento.strip(),
                    correo=comprador.correo.strip(),
                    celular=comprador.celular.strip(),
                )
                sesion.add(modelo)
            else:
                modelo = sesion.get(CompradorModelo, comprador.id)
                modelo.documento = comprador.documento.strip()
                modelo.correo = comprador.correo.strip()
                modelo.celular = comprador.celular.strip()
            sesion.commit()
            sesion.refresh(modelo)
            return self._a_entidad(modelo)

    def buscar(self, comprador_id: int) -> Comprador | None:
        with self._fabrica() as sesion:
            modelo = sesion.get(CompradorModelo, comprador_id)
            return self._a_entidad(modelo) if modelo else None

    def buscar_por_documento(self, documento: str) -> Comprador | None:
        with self._fabrica() as sesion:
            modelo = (
                sesion.query(CompradorModelo)
                .filter(CompradorModelo.documento == documento.strip())
                .first()
            )
            return self._a_entidad(modelo) if modelo else None

    @staticmethod
    def _a_entidad(modelo: CompradorModelo) -> Comprador:
        return Comprador(
            id=modelo.id,
            documento=modelo.documento,
            correo=modelo.correo,
            celular=modelo.celular,
        )
