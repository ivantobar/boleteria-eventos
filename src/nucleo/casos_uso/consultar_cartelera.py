from src.nucleo.casos_uso.comunes.servicio_cupo import ServicioCupo
from src.nucleo.casos_uso.consultar_evento import armar_vista
from src.nucleo.casos_uso.dtos import VistaEvento
from src.nucleo.puertos.salida.reloj import Reloj
from src.nucleo.puertos.salida.repositorios import RepositorioEventos


class ConsultarCartelera:
    """CU-07: eventos publicados que aún no han iniciado."""

    def __init__(
        self,
        repo_eventos: RepositorioEventos,
        servicio_cupo: ServicioCupo,
        reloj: Reloj,
    ):
        self.repo_eventos = repo_eventos
        self.servicio_cupo = servicio_cupo
        self.reloj = reloj

    def ejecutar(self) -> list[VistaEvento]:
        ahora = self.reloj.ahora()
        vistas = [
            armar_vista(e, self.servicio_cupo, ahora)
            for e in self.repo_eventos.listar_publicados()
        ]
        return [v for v in vistas if v.venta_abierta]
