from datetime import datetime

from src.nucleo.dominio.entidades.evento import Evento
from src.nucleo.dominio.excepciones import DatoInvalido
from src.nucleo.puertos.salida.reloj import Reloj
from src.nucleo.puertos.salida.repositorios import RepositorioEventos


class CrearEvento:
    """CU-02: registra el evento en borrador."""

    def __init__(self, repo_eventos: RepositorioEventos, reloj: Reloj):
        self.repo_eventos = repo_eventos
        self.reloj = reloj

    def ejecutar(
        self, organizador_id: int, nombre: str, inicio: datetime, lugar: str
    ) -> Evento:
        if inicio <= self.reloj.ahora():
            raise DatoInvalido("La fecha del evento debe ser futura")
        evento = Evento(nombre, inicio, lugar, organizador_id)
        return self.repo_eventos.guardar(evento)
