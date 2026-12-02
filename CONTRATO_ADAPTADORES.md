
El núcleo, `contenedor.py`, `fabrica_adaptadores.py` y `scripts/` ya están.
Faltan los **adaptadores**. Los nombres de archivo y de clase de abajo son
exactos: `contenedor.py` y `fabrica_adaptadores.py` los importan así.
Cada adaptador implementa el puerto indicado (`src/nucleo/puertos/salida/`).

## Salida (`src/adaptadores/salida/`)

| Archivo | Clase / función | Implementa |
|---|---|---|
| `persistencia/base_datos.py` | `crear_fabrica_sesiones(database_url)` | crea tablas y devuelve la fábrica de sesiones |
| `persistencia/repositorio_organizadores_sql.py` | `RepositorioOrganizadoresSql(fabrica)` | `RepositorioOrganizadores` |
| `persistencia/repositorio_eventos_sql.py` | `RepositorioEventosSql(fabrica)` | `RepositorioEventos` |
| `persistencia/repositorio_compradores_sql.py` | `RepositorioCompradoresSql(fabrica)` | `RepositorioCompradores` |
| `persistencia/repositorio_reservas_sql.py` | `RepositorioReservasSql(fabrica)` | `RepositorioReservas` |
| `persistencia/repositorio_pagos_sql.py` | `RepositorioPagosSql(fabrica)` | `RepositorioPagos` |
| `persistencia/repositorio_boletas_sql.py` | `RepositorioBoletasSql(fabrica)` | `RepositorioBoletas` |
| `pasarela/pasarela_pagofacil.py` | `PasarelaPagoFacil()` | `PasarelaPago` |
| `pasarela/pasarela_paycol.py` | `PasarelaPayCol()` | `PasarelaPago` |
| `mensajeria/mensajeria_consola.py` | `MensajeriaConsola()` | `ServicioMensajeria` |
| `mensajeria/mensajeria_archivo.py` | `MensajeriaArchivo(ruta)` | `ServicioMensajeria` |
| `sia/sia_simulado.py` | `SiaSimulado(ruta)` | `ConsultaSIA` + método `registrar(documento, vinculo)` (lo usa el script de datos) |
| `reloj/reloj_sistema.py` | `RelojSistema()` | `Reloj` |
| `reloj/reloj_controlable.py` | `RelojControlable()` | `Reloj` + método `avanzar(minutos)` |
| `qr/generador_qr_png.py` | `GeneradorQRPng()` | `GeneradorQR` (devuelve PNG en bytes) |
| `codigos/generador_codigos_aleatorio.py` | `GeneradorCodigosAleatorio()` | `GeneradorCodigos` |

Reglas para los adaptadores de salida:
- Cada `guardar(...)` devuelve la entidad **con su `id` asignado**.
- Los repositorios convierten entre modelos de BD y entidades del dominio;
  el núcleo nunca ve modelos SQL.
- Pasarelas simuladas: el último dígito del `medio_pago` decide el resultado
  (`0` rechazado, `1` pendiente, otro aprobado). La `referencia_externa`
  debe ser única (ej. `PF-<referencia>` / `PC-<referencia>`).
- Dependencias: `fastapi`, `uvicorn`, `jinja2`, `sqlalchemy`,
  `python-multipart`, `qrcode[pil]`, `python-dotenv`.

## Entrada web (`src/adaptadores/entrada/web/`)

`crear_aplicacion(contenedor) -> FastAPI` en `aplicacion.py`, y un
`src/main.py`:

```python
from src.adaptadores.entrada.web.aplicacion import crear_aplicacion
from src.configuracion import cargar_configuracion
from src.contenedor import Contenedor

app = crear_aplicacion(Contenedor(cargar_configuracion()))
```

Casos de uso disponibles en el contenedor (`c.<nombre>.ejecutar(...)`):

| Pantalla / ruta | Llamada |
|---|---|
| `GET /` cartelera | `c.consultar_cartelera.ejecutar()` |
| `GET /eventos/{id}` | `c.consultar_evento.ejecutar(evento_id)` |
| `POST /eventos/{id}/reservas` | `c.reservar_boletas.ejecutar(evento_id, localidad_id, cantidad, documento, correo, celular)` |
| `GET /reservas/{id}` | `c.consultar_reserva.ejecutar(reserva_id)` |
| `POST /reservas/{id}/pagos` | `c.pagar_reserva.ejecutar(reserva_id, medio_pago)` |
| `/mis-boletas` | `c.consultar_boletas.ejecutar(documento, correo)` |
| `/admin/ingresar` | `c.ingresar_organizador.ejecutar(correo)` |
| `/admin/eventos` (lista y crear) | `c.listar_eventos.ejecutar(org_id)` · `c.crear_evento.ejecutar(org_id, nombre, inicio, lugar)` |
| `/admin/eventos/{id}` | `c.consultar_evento.ejecutar(evento_id)` |
| agregar localidad | `c.agregar_localidad.ejecutar(evento_id, nombre, aforo, precio)` |
| publicar / cancelar | `c.publicar_evento.ejecutar(id)` · `c.cancelar_evento.ejecutar(id)` |
| `/simulador` | `c.listar_pagos_pendientes.ejecutar()` · `c.confirmar_pago.ejecutar(referencia, EstadoPago.APROBADO/RECHAZADO)` · `c.reloj.avanzar(minutos)` (solo si es `RelojControlable`) |

Los errores de negocio heredan de `ErrorDeNegocio`
(`src/nucleo/dominio/excepciones.py`): mostrar el mensaje; `NoEncontrado` → 404,
el resto → 400. Los DTO de las vistas están en `casos_uso/dtos.py`.

## Resto
`.env.example`, `requirements.txt`, `.gitignore`, `README.md`, `docs/`,
`specs/`, `prompts/`, `.github/`.
