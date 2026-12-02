
from src.adaptadores.salida.mensajeria.mensajeria_archivo import (
    MensajeriaArchivo,
)
from src.adaptadores.salida.mensajeria.mensajeria_consola import (
    MensajeriaConsola,
)
from src.adaptadores.salida.pasarela.pasarela_paycol import PasarelaPayCol
from src.adaptadores.salida.pasarela.pasarela_pagofacil import (
    PasarelaPagoFacil,
)
from src.adaptadores.salida.reloj.reloj_controlable import RelojControlable
from src.adaptadores.salida.reloj.reloj_sistema import RelojSistema

PASARELAS = {"pagofacil": PasarelaPagoFacil, "paycol": PasarelaPayCol}
MENSAJERIAS = {
    "consola": lambda ruta: MensajeriaConsola(),
    "archivo": lambda ruta: MensajeriaArchivo(ruta),
}
RELOJES = {"sistema": RelojSistema, "controlable": RelojControlable}


def _elegir(opciones: dict, nombre: str, variable: str):
    if nombre not in opciones:
        validas = ", ".join(opciones)
        raise ValueError(
            f"{variable}='{nombre}' no existe. Opciones: {validas}"
        )
    return opciones[nombre]


def crear_pasarela(nombre: str):
    return _elegir(PASARELAS, nombre, "PASARELA")()


def crear_mensajeria(nombre: str, ruta_registro):
    return _elegir(MENSAJERIAS, nombre, "MENSAJERIA")(ruta_registro)


def crear_reloj(nombre: str):
    return _elegir(RELOJES, nombre, "RELOJ")()
