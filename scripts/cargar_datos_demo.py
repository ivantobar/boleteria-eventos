"""Carga datos de demostración.

Uso (desde la raíz del proyecto):
    python -m scripts.cargar_datos_demo
"""

from datetime import datetime, timedelta

from src.configuracion import cargar_configuracion
from src.contenedor import Contenedor
from src.nucleo.dominio.entidades.comprador import Comprador
from src.nucleo.dominio.entidades.organizador import Organizador
from src.nucleo.dominio.entidades.vinculo import Vinculo

ESTUDIANTES = ["1053000001", "1053000003"]
EGRESADOS = ["1053000002", "1053000003"]
COMPRADORES = [
    ("1053000001", "estudiante@demo.co", "3001000001"),
    ("1053000002", "egresado@demo.co", "3001000002"),
    ("1053000003", "ambos@demo.co", "3001000003"),
    ("1053000004", "publico@demo.co", "3001000004"),
]
EVENTOS = [
    (
        "Concierto Sinfónico",
        7,
        "Teatro Fundadores",
        [("General", 100, 40000), ("Preferencial", 30, 80000)],
    ),
    (
        "Obra: La Casa de Bernarda Alba",
        10,
        "Auditorio Mayor",
        [("General", 80, 30000)],
    ),
    (
        "Conferencia de Inteligencia Artificial",
        14,
        "Aula Magna",
        [("General", 200, 15000)],
    ),
    (
        "Recital de Cámara (cupo corto)",
        5,
        "Sala de Música",
        [("General", 5, 20000)],
    ),
]


def cargar(c: Contenedor):
    if c.repo_organizadores.buscar_por_correo("organizador@demo.co"):
        print("Los datos de demostración ya estaban cargados.")
        return
    organizador = c.repo_organizadores.guardar(
        Organizador("Organizador Demo", "organizador@demo.co")
    )
    _cargar_eventos(c, organizador.id)
    _cargar_compradores(c)
    _cargar_sia(c)
    print("Datos de demostración cargados.")
    print("  Organizador: organizador@demo.co")
    print("  Compradores: documentos 1053000001 a 1053000004")


def _cargar_eventos(c: Contenedor, organizador_id: int):
    for nombre, dias, lugar, localidades in EVENTOS:
        inicio = (datetime.now() + timedelta(days=dias)).replace(
            hour=19, minute=0, second=0, microsecond=0
        )
        evento = c.crear_evento.ejecutar(organizador_id, nombre, inicio, lugar)
        for loc_nombre, aforo, precio in localidades:
            c.agregar_localidad.ejecutar(evento.id, loc_nombre, aforo, precio)
        c.publicar_evento.ejecutar(evento.id)
    c.crear_evento.ejecutar(
        organizador_id,
        "Festival de Jazz (borrador)",
        datetime.now() + timedelta(days=30),
        "Plaza de Bolívar",
    )


def _cargar_compradores(c: Contenedor):
    for documento, correo, celular in COMPRADORES:
        c.repo_compradores.guardar(Comprador(documento, correo, celular))


def _cargar_sia(c: Contenedor):
    for documento in ESTUDIANTES:
        c.sia.registrar(documento, Vinculo.ESTUDIANTE)
    for documento in EGRESADOS:
        c.sia.registrar(documento, Vinculo.EGRESADO)


if __name__ == "__main__":
    cargar(Contenedor(cargar_configuracion()))
