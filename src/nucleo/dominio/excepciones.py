class ErrorDeNegocio(Exception):
    """Base de los errores por violar una regla de negocio."""


class NoEncontrado(ErrorDeNegocio):
    """El recurso solicitado no existe."""


class DatoInvalido(ErrorDeNegocio):
    """Un dato de entrada no cumple las reglas."""


class EstadoInvalido(ErrorDeNegocio):
    """La operación no es válida para el estado actual."""


class VentaCerrada(ErrorDeNegocio):
    """El evento no admite reservas ni pagos."""


class CupoInsuficiente(ErrorDeNegocio):
    """No hay cupo suficiente en la localidad."""


class LimiteBoletasExcedido(ErrorDeNegocio):
    """El comprador supera el máximo de boletas por evento."""


class PagoEnCurso(ErrorDeNegocio):
    """La reserva tiene un pago pendiente de confirmación."""
