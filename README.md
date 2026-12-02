# Sistema de Boletería — Arquitectura de Soluciones de Software

## Requisitos
- Python 3.11+
- (Opcional) PostgreSQL si quieres usar otro motor; por defecto usa SQLite.

## Instalación desde cero
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
copy .env.example .env
python -m scripts.cargar_datos_demo
python -m uvicorn src.main:app --reload

Abre http://127.0.0.1:8000.

## Pantallas
- / — cartelera (comprador)
- /mis-boletas — boletas del comprador
- /admin/ingresar — ingreso del organizador
- /simulador — reloj controlable (solo RELOJ=controlable)

## Pasarelas de prueba
- PASARELA=rapida → tarjeta terminada en 0 rechaza, en 1 queda pendiente, otra aprueba.
- PASARELA=diferida → siempre pendiente; se resuelve con POST /pagos/{ref}/confirmar.

## Cambiar adaptadores por configuración (sin tocar código)
Editar .env:
PASARELA=rapida | diferida
MENSAJERIA=consola | archivo
RELOJ=sistema | controlable
DATABASE_URL=sqlite:///boleteria.db  |  postgresql://...

## Verificar la regla de dependencia
python -m scripts.verificar_dependencias

## Documentación
- docs/vision.md, docs/drivers.md, docs/arquitectura.md
- docs/adr/ADR-0001..0007
- docs/vistas/ (4+1)
- specs/ (una carpeta por caso de uso)
- docs/equipo/roles.md, docs/equipo/normas.md
- docs/USO_IA.md

## Datos de demostración
python -m scripts.cargar_datos_demo crea:
- 1 organizador (org@uni.edu).
- 2 eventos con localidades.
- 2 compradores (1 estudiante, 1 egresado, 1 público).
- SIA simulado en datos/sia.json.