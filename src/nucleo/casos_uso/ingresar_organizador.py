from src.nucleo.casos_uso.comunes.exigir import exigir
from src.nucleo.puertos.salida.repositorios import RepositorioOrganizadores


class IngresarOrganizador:
    """CU-01"""

    def __init__(self, repo_organizadores: RepositorioOrganizadores):
        self.repo_organizadores = repo_organizadores

    def ejecutar(self, correo: str):
        organizador = self.repo_organizadores.buscar_por_correo(correo.strip())
        return exigir(organizador, "No hay un organizador con ese correo")
