from src.nucleo.casos_uso.comunes.exigir import exigir
from src.nucleo.casos_uso.dtos import VistaBoleta
from src.nucleo.puertos.salida.repositorios import (
    RepositorioBoletas,
    RepositorioCompradores,
    RepositorioEventos,
)


class ConsultarBoletas:
    """CU-13: boletas de un comprador (documento + correo)."""

    def __init__(
        self,
        repo_compradores: RepositorioCompradores,
        repo_boletas: RepositorioBoletas,
        repo_eventos: RepositorioEventos,
    ):
        self.repo_compradores = repo_compradores
        self.repo_boletas = repo_boletas
        self.repo_eventos = repo_eventos

    def ejecutar(self, documento: str, correo: str) -> list[VistaBoleta]:
        comprador = exigir(
            self.repo_compradores.buscar_por_documento(documento.strip()),
            "No encontramos compras con esos datos",
        )
        comprador.verificar_correo(correo)
        boletas = self.repo_boletas.listar_por_comprador(comprador.id)
        return [self._vista(b) for b in boletas]

    def _vista(self, boleta) -> VistaBoleta:
        evento = self.repo_eventos.buscar(boleta.evento_id)
        localidad = evento.buscar_localidad(boleta.localidad_id)
        return VistaBoleta(boleta, evento, localidad)
