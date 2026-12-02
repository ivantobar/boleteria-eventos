from src.nucleo.dominio.entidades.evento import Evento
from src.nucleo.puertos.salida.repositorios import RepositorioEventos


class ListarEventos:
    """CU-06: eventos del organizador (cualquier estado)."""

    def __init__(self, repo_eventos: RepositorioEventos):
        self.repo_eventos = repo_eventos

    def ejecutar(self, organizador_id: int) -> list[Evento]:
        return self.repo_eventos.listar_por_organizador(organizador_id)
