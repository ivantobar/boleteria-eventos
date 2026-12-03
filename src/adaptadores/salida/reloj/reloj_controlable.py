from datetime import datetime, timedelta

from src.nucleo.puertos.salida.reloj import Reloj


class RelojControlable(Reloj):
    def __init__(self):
        self._desfase = timedelta()

    def ahora(self) -> datetime:
        return datetime.now() + self._desfase

    def avanzar(self, minutos: int) -> None:
        self._desfase += timedelta(minutes=minutos)
