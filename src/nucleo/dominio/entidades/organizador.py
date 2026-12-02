from dataclasses import dataclass


@dataclass
class Organizador:
    nombre: str
    correo: str
    id: int | None = None
