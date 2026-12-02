from datetime import datetime

from src.nucleo.puertos.salida.reloj import Reloj


class RelojSistema(Reloj):
    def ahora(self) -> datetime:
        return datetime.now()
