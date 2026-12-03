from src.adaptadores.salida.persistencia.base_datos import (
    EventoModelo,
    LocalidadModelo,
)
from src.nucleo.dominio.entidades.evento import EstadoEvento, Evento
from src.nucleo.dominio.entidades.localidad import Localidad
from src.nucleo.puertos.salida.repositorios import RepositorioEventos


class RepositorioEventosSql(RepositorioEventos):
    def __init__(self, fabrica):
        self._fabrica = fabrica

    def guardar(self, evento: Evento) -> Evento:
        with self._fabrica() as sesion:
            if evento.id is None:
                modelo = EventoModelo(
                    nombre=evento.nombre,
                    inicio=evento.inicio,
                    lugar=evento.lugar,
                    organizador_id=evento.organizador_id,
                    estado=evento.estado.value,
                )
                for loc in evento.localidades:
                    modelo.localidades.append(
                        LocalidadModelo(
                            nombre=loc.nombre,
                            aforo=loc.aforo,
                            precio=loc.precio,
                        )
                    )
                sesion.add(modelo)
            else:
                modelo = sesion.get(EventoModelo, evento.id)
                modelo.nombre = evento.nombre
                modelo.inicio = evento.inicio
                modelo.lugar = evento.lugar
                modelo.organizador_id = evento.organizador_id
                modelo.estado = evento.estado.value
                existentes = {m.id: m for m in modelo.localidades}
                for loc in evento.localidades:
                    if loc.id is None:
                        modelo.localidades.append(
                            LocalidadModelo(
                                nombre=loc.nombre,
                                aforo=loc.aforo,
                                precio=loc.precio,
                            )
                        )
                    elif loc.id in existentes:
                        m_loc = existentes[loc.id]
                        m_loc.nombre = loc.nombre
                        m_loc.aforo = loc.aforo
                        m_loc.precio = loc.precio
            sesion.commit()
            sesion.refresh(modelo)
            return self._a_entidad(modelo)

    def buscar(self, evento_id: int) -> Evento | None:
        with self._fabrica() as sesion:
            modelo = sesion.get(EventoModelo, evento_id)
            return self._a_entidad(modelo) if modelo else None

    def listar_por_organizador(self, organizador_id: int) -> list[Evento]:
        with self._fabrica() as sesion:
            modelos = (
                sesion.query(EventoModelo)
                .filter(EventoModelo.organizador_id == organizador_id)
                .order_by(EventoModelo.inicio.asc())
                .all()
            )
            return [self._a_entidad(m) for m in modelos]

    def listar_publicados(self) -> list[Evento]:
        with self._fabrica() as sesion:
            modelos = (
                sesion.query(EventoModelo)
                .filter(
                    EventoModelo.estado == EstadoEvento.PUBLICADO.value
                )
                .order_by(EventoModelo.inicio.asc())
                .all()
            )
            return [self._a_entidad(m) for m in modelos]

    @staticmethod
    def _a_entidad(modelo: EventoModelo) -> Evento:
        localidades = [
            Localidad(
                id=loc.id,
                nombre=loc.nombre,
                aforo=loc.aforo,
                precio=loc.precio,
            )
            for loc in modelo.localidades
        ]
        return Evento(
            id=modelo.id,
            nombre=modelo.nombre,
            inicio=modelo.inicio,
            lugar=modelo.lugar,
            organizador_id=modelo.organizador_id,
            estado=EstadoEvento(modelo.estado),
            localidades=localidades,
        )
