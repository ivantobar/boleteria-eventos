import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

RAIZ = Path(__file__).resolve().parent.parent


@dataclass(frozen=True)
class Configuracion:
    database_url: str
    pasarela: str
    mensajeria: str
    reloj: str
    ruta_registro: Path
    ruta_sia: Path


def cargar_configuracion() -> Configuracion:
    """Lee el archivo .env (si existe) y las variables de entorno."""
    load_dotenv(RAIZ / ".env")
    return Configuracion(
        database_url=os.getenv("DATABASE_URL", "sqlite:///boleteria.db"),
        pasarela=os.getenv("PASARELA", "pagofacil"),
        mensajeria=os.getenv("MENSAJERIA", "consola"),
        reloj=os.getenv("RELOJ", "sistema"),
        ruta_registro=RAIZ
        / os.getenv("RUTA_REGISTRO", "registro/mensajes.log"),
        ruta_sia=RAIZ / os.getenv("RUTA_SIA", "datos/sia_simulado.json"),
    )
