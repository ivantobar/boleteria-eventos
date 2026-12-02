from dataclasses import dataclass

from src.nucleo.dominio.excepciones import DatoInvalido


@dataclass
class Localidad:
    nombre: str
    aforo: int
    precio: int
    id: int | None = None

    def __post_init__(self):
        if not self.nombre.strip():
            raise DatoInvalido("La localidad necesita un nombre")
        if self.aforo <= 0:
            raise DatoInvalido("El aforo debe ser mayor que cero")
        if self.precio <= 0:
            raise DatoInvalido("El precio debe ser mayor que cero")

    def cupo_disponible(self, reservas, ahora) -> int:
        """Aforo menos boletas pagadas y reservas vigentes."""
        ocupadas = sum(r.cantidad for r in reservas if r.esta_activa(ahora))
        return self.aforo - ocupadas
