
from src.adaptadores.salida.codigos.generador_codigos_aleatorio import (
    GeneradorCodigosAleatorio,
)
from src.adaptadores.salida.persistencia.base_datos import (
    crear_fabrica_sesiones,
)
from src.adaptadores.salida.persistencia.repositorio_boletas_sql import (
    RepositorioBoletasSql,
)
from src.adaptadores.salida.persistencia.repositorio_compradores_sql import (
    RepositorioCompradoresSql,
)
from src.adaptadores.salida.persistencia.repositorio_eventos_sql import (
    RepositorioEventosSql,
)
from src.adaptadores.salida.persistencia.repositorio_organizadores_sql import (
    RepositorioOrganizadoresSql,
)
from src.adaptadores.salida.persistencia.repositorio_pagos_sql import (
    RepositorioPagosSql,
)
from src.adaptadores.salida.persistencia.repositorio_reservas_sql import (
    RepositorioReservasSql,
)
from src.adaptadores.salida.qr.generador_qr_png import GeneradorQRPng
from src.adaptadores.salida.sia.sia_simulado import SiaSimulado
from src.configuracion import Configuracion
from src.fabrica_adaptadores import (
    crear_mensajeria,
    crear_pasarela,
    crear_reloj,
)
from src.nucleo.casos_uso.agregar_localidad import AgregarLocalidad
from src.nucleo.casos_uso.cancelar_evento import CancelarEvento
from src.nucleo.casos_uso.comunes.emisor_boletas import EmisorBoletas
from src.nucleo.casos_uso.comunes.procesador_resultado_pago import (
    ProcesadorResultadoPago,
)
from src.nucleo.casos_uso.comunes.servicio_cupo import ServicioCupo
from src.nucleo.casos_uso.comunes.servicio_reembolso import ServicioReembolso
from src.nucleo.casos_uso.confirmar_pago import ConfirmarPago
from src.nucleo.casos_uso.consultar_boletas import ConsultarBoletas
from src.nucleo.casos_uso.consultar_cartelera import ConsultarCartelera
from src.nucleo.casos_uso.consultar_evento import ConsultarEvento
from src.nucleo.casos_uso.consultar_reserva import ConsultarReserva
from src.nucleo.casos_uso.crear_evento import CrearEvento
from src.nucleo.casos_uso.ingresar_organizador import IngresarOrganizador
from src.nucleo.casos_uso.listar_eventos import ListarEventos
from src.nucleo.casos_uso.listar_pagos_pendientes import ListarPagosPendientes
from src.nucleo.casos_uso.pagar_reserva import PagarReserva
from src.nucleo.casos_uso.publicar_evento import PublicarEvento
from src.nucleo.casos_uso.reservar_boletas import ReservarBoletas


class Contenedor:
    def __init__(self, config: Configuracion):
        self._crear_adaptadores(config)
        self._crear_servicios()
        self._crear_casos_uso()

    def _crear_adaptadores(self, config: Configuracion):
        fabrica = crear_fabrica_sesiones(config.database_url)
        self.repo_organizadores = RepositorioOrganizadoresSql(fabrica)
        self.repo_eventos = RepositorioEventosSql(fabrica)
        self.repo_compradores = RepositorioCompradoresSql(fabrica)
        self.repo_reservas = RepositorioReservasSql(fabrica)
        self.repo_pagos = RepositorioPagosSql(fabrica)
        self.repo_boletas = RepositorioBoletasSql(fabrica)
        self.reloj = crear_reloj(config.reloj)
        self.pasarela = crear_pasarela(config.pasarela)
        self.mensajeria = crear_mensajeria(
            config.mensajeria, config.ruta_registro
        )
        self.sia = SiaSimulado(config.ruta_sia)
        self.generador_qr = GeneradorQRPng()
        self.generador_codigos = GeneradorCodigosAleatorio()

    def _crear_servicios(self):
        self.servicio_cupo = ServicioCupo(self.repo_reservas)
        emisor = EmisorBoletas(
            self.repo_boletas,
            self.generador_codigos,
            self.generador_qr,
            self.mensajeria,
        )
        self.reembolso = ServicioReembolso(
            self.repo_pagos, self.repo_boletas, self.pasarela, self.mensajeria
        )
        self.procesador = ProcesadorResultadoPago(
            self.repo_pagos,
            self.repo_reservas,
            self.repo_eventos,
            self.repo_compradores,
            self.servicio_cupo,
            emisor,
            self.reembolso,
            self.reloj,
        )

    def _crear_casos_uso(self):
        self._casos_uso_administracion()
        self._casos_uso_comprador()

    def _casos_uso_administracion(self):
        self.ingresar_organizador = IngresarOrganizador(
            self.repo_organizadores
        )
        self.crear_evento = CrearEvento(self.repo_eventos, self.reloj)
        self.agregar_localidad = AgregarLocalidad(self.repo_eventos)
        self.publicar_evento = PublicarEvento(self.repo_eventos)
        self.listar_eventos = ListarEventos(self.repo_eventos)
        self.cancelar_evento = CancelarEvento(
            self.repo_eventos,
            self.repo_reservas,
            self.repo_compradores,
            self.reembolso,
            self.mensajeria,
            self.reloj,
        )

    def _casos_uso_comprador(self):
        self.consultar_cartelera = ConsultarCartelera(
            self.repo_eventos, self.servicio_cupo, self.reloj
        )
        self.consultar_evento = ConsultarEvento(
            self.repo_eventos, self.servicio_cupo, self.reloj
        )
        self.reservar_boletas = ReservarBoletas(
            self.repo_eventos,
            self.repo_compradores,
            self.repo_reservas,
            self.servicio_cupo,
            self.sia,
            self.reloj,
        )
        self.consultar_reserva = ConsultarReserva(
            self.repo_reservas,
            self.repo_eventos,
            self.repo_pagos,
            self.repo_boletas,
            self.reloj,
        )
        self.pagar_reserva = PagarReserva(
            self.repo_reservas,
            self.repo_eventos,
            self.repo_pagos,
            self.pasarela,
            self.procesador,
            self.reloj,
        )
        self.confirmar_pago = ConfirmarPago(self.repo_pagos, self.procesador)
        self.consultar_boletas = ConsultarBoletas(
            self.repo_compradores, self.repo_boletas, self.repo_eventos
        )
        self.listar_pagos_pendientes = ListarPagosPendientes(self.repo_pagos)
