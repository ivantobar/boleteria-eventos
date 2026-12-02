from src.nucleo.dominio.entidades.vinculo import Vinculo

DESCUENTOS = {Vinculo.ESTUDIANTE: 50, Vinculo.EGRESADO: 30}


def porcentaje_descuento(vinculos) -> int:
    """Si el comprador tiene varios vínculos, gana el mayor descuento."""
    return max((DESCUENTOS[v] for v in vinculos), default=0)
