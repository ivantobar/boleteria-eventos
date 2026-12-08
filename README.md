
# Sistema de Boletería — Arquitectura de Soluciones de Software

MVP funcional de un sistema de boletería para los eventos culturales de la Universidad de Caldas. Permite a los organizadores gestionar eventos y localidades, y a los compradores reservar boletas, pagar en línea (simulado) y recibir sus boletas con código QR.

El proyecto está construido bajo **Arquitectura Hexagonal**, con un núcleo de negocio 100% independiente de frameworks y bases de datos.

## 🛠️ Tecnologías Utilizadas
* **Backend:** Python 3.11 + FastAPI
* **Frontend:** Jinja2 (Renderizado en servidor)
* **Base de datos:** SQLite (con SQLAlchemy). Sustituible por PostgreSQL.
* **Estilo Arquitectónico:** Hexagonal (Puertos y Adaptadores).


## 🚀 Cómo ejecutar el proyecto desde cero

Sigue estos pasos exactos en tu terminal (PowerShell) desde la raíz del proyecto. 

**1. Crear y activar el entorno virtual:**
```powershell
python -m venv .venv
.venv\Scripts\activate


**2. Instalar las dependencias:**
```powershell
pip install -r requirements.txt
```

**3. Configurar las variables de entorno:**
```powershell
Copy-Item .env.example .env


**4. Cargar los datos de demostración (Organizador, Eventos y SIA):**
```powershell
python -m scripts.cargar_datos_demo
```

**5. Arrancar el servidor:**
```powershell
python -m uvicorn src.main:app --reload
```

**6. Abrir en el navegador:**
Visita [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## 🖥️ Pantallas Principales

* `/` — Cartelera de eventos publicados.
* `/admin/ingresar` — Login del organizador (usa `organizador@demo.co`).
* `/mis-boletas` — Consulta de boletas con QR del comprador.
* `/simulador` — Adelantar el reloj y confirmar pagos pendientes.

---

## 🏛️ Arquitectura Hexagonal (Regla de Dependencia)
El núcleo del sistema (`src/nucleo/`) no conoce FastAPI, ni SQLAlchemy, ni Jinja2. Todo lo externo se comunica mediante **puertos** (interfaces) e **implementaciones** en `src/adaptadores/`.

Para demostrar que la regla de dependencia no se ha roto:
```powershell
python -m scripts.verificar_dependencias
```
*(Debe imprimir: "OK: el núcleo no depende de adaptadores").*

---

## ⚙️ Configuración (Cambio de adaptadores sin tocar código)
El sistema puede cambiar sus integraciones simplemente editando el archivo `.env` y reiniciando el servidor. Esto demuestra el desacoplamiento exigido.

* `PASARELA=pagofacil` o `PASARELA=paycol`
* `MENSAJERIA=consola` o `MENSAJERIA=archivo`
* `RELOJ=sistema` o `RELOJ=controlable`
* `DATABASE_URL=sqlite:///boleteria.db` (o una URL de PostgreSQL).

---

## 🧪 Guía de prueba y escenarios

El script de datos crea automáticamente:
* **Organizador:** `organizador@demo.co`
* **Estudiante (50% desc):** Doc `1053000001`
* **Egresado (30% desc):** Doc `1053000002`
* **Público General (0% desc):** Doc `1053000004`

### Simulación de Pasarela de Pago
Al pagar una reserva, el comportamiento de la pasarela depende del último dígito de la referencia de pago (o número de tarjeta ingresado):
* Termina en **`0`** → Pago **RECHAZADO**. La reserva sigue vigente.
* Termina en **`1`** → Pago **PENDIENTE**. Se resolverá en `/simulador`.
* Termina en **cualquier otro número** → Pago **APROBADO**. Se emiten las boletas.

### El Reloj Controlable (Vencimiento de reservas)
El sistema aparta boletas por 10 minutos. Para probar que expiran sin esperar:
1. Asegúrate de tener `RELOJ=controlable` en el `.env`.
2. Entra a `/simulador` y adelanta el reloj 11 minutos.
3. Si un pago estaba pendiente, el sistema le aplicará la lógica de **Confirmación Tardía** (reembolso automático si ya no hay cupo o el evento ya inició).

---

## 📁 Estructura del Proyecto
* `src/nucleo/`: Dominio, entidades y casos de uso (sin dependencias externas).
* `src/adaptadores/`: Base de datos, Web (FastAPI), pasarelas simuladas, SIA, reloj.
* `specs/`: Especificaciones SDD (spec, plan, tasks, validacion) de los 14 casos de uso.
* `docs/`: Documentación de arquitectura (Visión, Drivers, ADRs, Vistas).
* `scripts/`: Utilidades de inicialización y verificación de reglas.

Por ultimo:

```powershell
git add README.md
git commit -m "T-00-12 documenta instalacion, arquitectura y pruebas en el README"
git push
```