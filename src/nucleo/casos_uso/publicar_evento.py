from src.nucleo.casos_uso.comunes.exigir import exigir
from src.nucleo.puertos.salida.repositorios import RepositorioEventos


class PublicarEvento:
    """CU-04: el evento aparece en la cartelera."""

    def __init__(self, repo_eventos: RepositorioEventos):
        self.repo_eventos = repo_eventos

    def ejecutar(self, evento_id: int):
        evento = exigir(
            self.repo_eventos.buscar(evento_id), "El evento no existe"
        )
        evento.publicar()
        return self.repo_eventos.guardar(evento)
