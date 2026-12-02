# ADR-0003 — Frontend: plantillas HTML con Jinja2 (server-side)

- Estado: Aceptado
- Fecha: Semana 0

## Contexto
El docente no evalúa el diseño visual y el proyecto exige pantallas web funcionales en dos partes (admin y comprador). No se necesita SPA ni API pública documentada. El equipo es de 2 personas.

## Alternativas
- React/Vue SPA: sobredimensionado, requiere otro servidor o npm build, y acopla a la interfaz por JSON.
- Jinja2 server-side: simple, integrado en FastAPI, sin dependencias de JS.

## Decisión
Jinja2 server-side servido por la misma app FastAPI.

## Consecuencias
- Los adaptadores web renderizan plantillas y llaman a los casos de uso en cada request.
- Los formularios envían POST directos; el flujo es navegable sin estado en cliente.
- El "simulador de reloj" también es una pantalla HTML (solo en modo RELOJ=controlable).