# ADR-0006 — Persistencia detrás de repositorios

- Estado: Aceptado
- Fecha: Semana 0

## Contexto
Los casos de uso necesitan guardar y leer, pero la regla de dependencia prohíbe que conozcan SQL. También se quiere demostrar que la BD es relacional sin acoplar el dominio.

## Decisión
Definir en src/nucleo/puertos/salida/repositorios.py una interfaz por agregado:
RepositorioEventos, RepositorioLocalidades, RepositorioReservas, RepositorioPagos, RepositorioBoletas, RepositorioCompradores, RepositorioOrganizadores.

Cada una expone métodos de dominio (guardar, obtener, listar_*, buscar_*) sin filtrar SQL ni ORM.

## Consecuencias
- La persistencia real vive en src/adaptadores/salida/persistencia/.
- Cambiar a PostgreSQL no toca el núcleo (ADR-0004).
- Los repositorios se inyectan al construir los casos de uso en contenedor.py.
- Sin ORM: SQL directo, tablas planas, transacciones simples.