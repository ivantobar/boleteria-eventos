from src.nucleo.casos_uso.comunes.exigir import exigir
from src.nucleo.dominio.entidades.localidad import Localidad
from src.nucleo.puertos.salida.repositorios import RepositorioEventos


class AgregarLocalidad:
    """CU-03: solo mientras el evento está en borrador."""

    def __init__(self, repo_eventos: RepositorioEventos):
        self.repo_eventos = repo_eventos

    def ejecutar(self, evento_id: int, nombre: str, aforo: int, precio: int):
        evento = exigir(
            self.repo_eventos.buscar(evento_id), "El evento no existe"
        )
        evento.agregar_localidad(Localidad(nombre, aforo, precio))
        return self.repo_eventos.guardar(evento)
