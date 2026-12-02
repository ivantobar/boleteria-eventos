from src.nucleo.dominio.excepciones import NoEncontrado


def exigir(valor, mensaje: str):
    """Devuelve el valor o lanza NoEncontrado si es None."""
    if valor is None:
        raise NoEncontrado(mensaje)
    return valor
