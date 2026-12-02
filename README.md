# Sistema de Boletería — Arquitectura de Soluciones de Software

MVP del sistema de boletería para eventos culturales de la Universidad de
Caldas, construido con Arquitectura Hexagonal en Python 3.11 + FastAPI +
Jinja2 + SQLite/SQLAlchemy.

## Requisitos
- Python 3.11+
- (Opcional) PostgreSQL si se desea cambiar el motor mediante DATABASE_URL;
  por defecto usa SQLite.

## Instalación y ejecución desde cero

    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    copy .env.example .env
    python -m scripts.cargar_datos_demo
    python -m uvicorn src.main:app --reload

Abrir en el navegador: http://127.0.0.1:8000

## Pantallas disponibles
- / — Cartelera de eventos publicados (comprador)
- /eventos/{id} — Detalle de evento y reserva de boletas (comprador)
- /reservas/{id} — Estado de reserva y pago (comprador)
- /mis-boletas — Consulta de boletas emitidas con código QR (comprador)
- /admin/ingresar — Ingreso y gestión de eventos del organizador
- /simulador — Reloj controlable y confirmación de pagos pendientes

## Pasarelas de pago simuladas
El último dígito del campo medio_pago determina el resultado:
- Terminado en 0 -> RECHAZADO
- Terminado en 1 -> PENDIENTE (se resuelve luego desde /simulador)
- Cualquier otro dígito -> APROBADO

## Cambiar adaptadores por configuración (sin tocar código)
Editar el archivo .env y reiniciar el servidor:
- PASARELA=pagofacil o paycol
- MENSAJERIA=consola o archivo
- RELOJ=sistema o controlable
- DATABASE_URL=sqlite:///boleteria.db o postgresql://...

## Verificar la regla de dependencia

    python -m scripts.verificar_dependencias

## Datos de demostración
El script python -m scripts.cargar_datos_demo carga:
- Organizador: organizador@demo.co
- 4 eventos publicados con localidades y 1 evento en borrador
- Compradores de prueba:
  - 1053000001 (estudiante@demo.co, descuento 50 % estudiante)
  - 1053000002 (egresado@demo.co, descuento 30 % egresado)
  - 1053000003 (ambos@demo.co, estudiante y egresado, aplica 50 %)
  - 1053000004 (publico@demo.co, público general, 0 %)
- Archivo SIA simulado en datos/sia_simulado.json
