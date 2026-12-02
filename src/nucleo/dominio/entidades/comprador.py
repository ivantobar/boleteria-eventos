from dataclasses import dataclass

from src.nucleo.dominio.excepciones import DatoInvalido


@dataclass
class Comprador:
    documento: str
    correo: str
    celular: str
    id: int | None = None

    def __post_init__(self):
        if not self.documento.strip() or not self.celular.strip():
            raise DatoInvalido("Documento y celular son obligatorios")
        if "@" not in self.correo:
            raise DatoInvalido("El correo no es válido")

    def verificar_correo(self, correo: str):
        if self.correo.lower() != correo.strip().lower():
            raise DatoInvalido(
                "El correo no coincide con el registrado para ese documento"
            )
