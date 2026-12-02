# ADR-0004 — Base de datos: SQLite por defecto, PostgreSQL con solo cambiar DATABASE_URL

- Estado: Aceptado
- Fecha: Semana 0

## Contexto
La exigencia del docente es "base de datos relacional". El equipo de 2 personas debe poder arrancar el sistema en su máquina sin infraestructura y aun así demostrar que la persistencia es relacional y sustituible.

## Alternativas
- SQLite: embebida, cero configuración, archivo único, suficiente para el MVP y la sustentación.
- PostgreSQL: relacional robusto, pero exige instalar y administrar un servidor.
- MySQL: similar a PostgreSQL en esfuerzo.
- SQLAlchemy vs SQL directo: SQLAlchemy añade ORM, pero también oculta el modelo.

## Decisión
SQLite por defecto con sqlite3 estándar y SQL directo (no ORM). Si en el entorno del docente se define DATABASE_URL=postgresql://..., la fábrica de repositorios conmuta al adaptador PostgreSQL (misma interfaz). Cambio sin tocar el núcleo.

## Consecuencias
- El adaptador de persistencia queda detrás de RepositorioEventos, RepositorioReservas, RepositorioPagos, RepositorioBoletas, RepositorioCompradores, RepositorioOrganizadores.
- El esquema se crea al arrancar si no existe (CREATE TABLE IF NOT EXISTS).
- Deuda técnica aceptada: SQLite no soporta concurrencia fuerte; no hay control de concurrencia explícito en el cupo (ver arquitectura.md §9).