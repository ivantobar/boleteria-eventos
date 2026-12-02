from src.nucleo.dominio.entidades.localidad import Localidad
from src.nucleo.puertos.salida.repositorios import RepositorioReservas


class ServicioCupo:
    def __init__(self, repo_reservas: RepositorioReservas):
        self.repo_reservas = repo_reservas

    def disponible(self, localidad: Localidad, ahora) -> int:
        reservas = self.repo_reservas.listar_por_localidad(localidad.id)
        return localidad.cupo_disponible(reservas, ahora)
