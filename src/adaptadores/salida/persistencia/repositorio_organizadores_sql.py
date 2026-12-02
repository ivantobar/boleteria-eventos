from src.adaptadores.salida.persistencia.base_datos import (
    OrganizadorModelo,
    igual_texto,
)
from src.nucleo.dominio.entidades.organizador import Organizador
from src.nucleo.puertos.salida.repositorios import RepositorioOrganizadores


class RepositorioOrganizadoresSql(RepositorioOrganizadores):
    def __init__(self, fabrica):
        self._fabrica = fabrica

    def guardar(self, organizador: Organizador) -> Organizador:
        with self._fabrica() as sesion:
            if organizador.id is None:
                modelo = OrganizadorModelo(
                    nombre=organizador.nombre,
                    correo=organizador.correo.strip(),
                )
                sesion.add(modelo)
            else:
                modelo = sesion.get(OrganizadorModelo, organizador.id)
                modelo.nombre = organizador.nombre
                modelo.correo = organizador.correo.strip()
            sesion.commit()
            sesion.refresh(modelo)
            return self._a_entidad(modelo)

    def buscar_por_correo(self, correo: str) -> Organizador | None:
        with self._fabrica() as sesion:
            modelo = (
                sesion.query(OrganizadorModelo)
                .filter(igual_texto(OrganizadorModelo.correo, correo))
                .first()
            )
            return self._a_entidad(modelo) if modelo else None

    @staticmethod
    def _a_entidad(modelo: OrganizadorModelo) -> Organizador:
        return Organizador(
            id=modelo.id, nombre=modelo.nombre, correo=modelo.correo
        )
