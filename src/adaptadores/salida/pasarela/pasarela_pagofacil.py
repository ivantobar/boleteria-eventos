from src.nucleo.dominio.entidades.pago import EstadoPago
from src.nucleo.puertos.salida.pasarela_pago import (
    PasarelaPago,
    ResultadoCobro,
)


def _evaluar_medio(medio_pago: str) -> EstadoPago:
    limpio = medio_pago.strip()
    ultimo = limpio[-1] if limpio else ""
    if ultimo == "0":
        return EstadoPago.RECHAZADO
    if ultimo == "1":
        return EstadoPago.PENDIENTE
    return EstadoPago.APROBADO


class PasarelaPagoFacil(PasarelaPago):
    def cobrar(
        self, referencia: str, monto: int, medio_pago: str
    ) -> ResultadoCobro:
        estado = _evaluar_medio(medio_pago)
        ref_ext = f"PF-{referencia}"
        print(
            f"[PagoFacil] Cobro ref={ref_ext} monto=${monto:,} -> "
            f"{estado.value}"
        )
        return ResultadoCobro(estado=estado, referencia_externa=ref_ext)

    def reembolsar(self, referencia_externa: str, monto: int) -> None:
        print(
            f"[PagoFacil] Reembolso ref={referencia_externa} "
            f"monto=${monto:,}"
        )
