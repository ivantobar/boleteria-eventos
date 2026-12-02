from abc import ABC, abstractmethod

from src.nucleo.dominio.entidades.boleta import Boleta
from src.nucleo.dominio.entidades.comprador import Comprador
from src.nucleo.dominio.entidades.evento import Evento
from src.nucleo.dominio.entidades.organizador import Organizador
from src.nucleo.dominio.entidades.pago import Pago
from src.nucleo.dominio.entidades.reserva import Reserva


class RepositorioOrganizadores(ABC):
    @abstractmethod
    def guardar(self, organizador: Organizador) -> Organizador: ...

    @abstractmethod
    def buscar_por_correo(self, correo: str) -> Organizador | None: ...


class RepositorioEventos(ABC):
    @abstractmethod
    def guardar(self, evento: Evento) -> Evento: ...

    @abstractmethod
    def buscar(self, evento_id: int) -> Evento | None: ...

    @abstractmethod
    def listar_por_organizador(self, organizador_id: int) -> list[Evento]: ...

    @abstractmethod
    def listar_publicados(self) -> list[Evento]: ...


class RepositorioCompradores(ABC):
    @abstractmethod
    def guardar(self, comprador: Comprador) -> Comprador: ...

    @abstractmethod
    def buscar(self, comprador_id: int) -> Comprador | None: ...

    @abstractmethod
    def buscar_por_documento(self, documento: str) -> Comprador | None: ...


class RepositorioReservas(ABC):
    @abstractmethod
    def guardar(self, reserva: Reserva) -> Reserva: ...

    @abstractmethod
    def buscar(self, reserva_id: int) -> Reserva | None: ...

    @abstractmethod
    def listar_por_localidad(self, localidad_id: int) -> list[Reserva]: ...

    @abstractmethod
    def listar_por_evento(self, evento_id: int) -> list[Reserva]: ...

    @abstractmethod
    def listar_por_comprador_y_evento(
        self, comprador_id: int, evento_id: int
    ) -> list[Reserva]: ...


class RepositorioPagos(ABC):
    @abstractmethod
    def guardar(self, pago: Pago) -> Pago: ...

    @abstractmethod
    def buscar_por_referencia(self, referencia: str) -> Pago | None: ...

    @abstractmethod
    def listar_por_reserva(self, reserva_id: int) -> list[Pago]: ...

    @abstractmethod
    def listar_pendientes(self) -> list[Pago]: ...


class RepositorioBoletas(ABC):
    @abstractmethod
    def guardar(self, boleta: Boleta) -> Boleta: ...

    @abstractmethod
    def listar_por_reserva(self, reserva_id: int) -> list[Boleta]: ...

    @abstractmethod
    def listar_por_comprador(self, comprador_id: int) -> list[Boleta]: ...
