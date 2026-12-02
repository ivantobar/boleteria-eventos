from src.adaptadores.entrada.web.aplicacion import crear_aplicacion
from src.configuracion import cargar_configuracion
from src.contenedor import Contenedor

app = crear_aplicacion(Contenedor(cargar_configuracion()))
