from src.nucleo.casos_uso.comunes.exigir import exigir
from src.nucleo.casos_uso.comunes.servicio_cupo import ServicioCupo
from src.nucleo.casos_uso.dtos import VistaEvento
from src.nucleo.puertos.salida.reloj import Reloj
from src.nucleo.puertos.salida.repositorios import RepositorioEventos


class ConsultarEvento:
    """CU-08: detalle de un evento con el cupo de cada localidad."""

    def __init__(
        self,
        repo_eventos: RepositorioEventos,
        servicio_cupo: ServicioCupo,
        reloj: Reloj,
    ):
        self.repo_eventos = repo_eventos
        self.servicio_cupo = servicio_cupo
        self.reloj = reloj

    def ejecutar(self, evento_id: int) -> VistaEvento:
        evento = exigir(
            self.repo_eventos.buscar(evento_id), "El evento no existe"
        )
        return armar_vista(evento, self.servicio_cupo, self.reloj.ahora())


def armar_vista(evento, servicio_cupo, ahora) -> VistaEvento:
    cupos = {
        loc.id: servicio_cupo.disponible(loc, ahora)
        for loc in evento.localidades
    }
    return VistaEvento(evento, cupos, evento.venta_abierta(ahora))
