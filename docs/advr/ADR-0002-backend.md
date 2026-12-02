# ADR-0002 — Backend: Python 3.11 + FastAPI

- Estado: Aceptado
- Fecha: Semana 0

## Contexto
El equipo es de 2 personas, dos iteraciones de una semana, sin experiencia previa con frameworks de backend en producción. El backend debe exponer pantallas web (no solo API) y conectar con el núcleo sin arrastrar dependencias al dominio.

## Alternativas
- Flask: minimalista, pero añade boilerplate manual para validación y OpenAPI.
- Django: framework completo, pero su ORM y su admin acoplan fuertemente el dominio; además impone una estructura de proyecto que choca con la regla de dependencia.
- FastAPI: moderno, con tipado, validación por Pydantic, plantillas con Jinja2, y no obliga a ORM ni a estructura; encaja como adaptador de entrada.

## Decisión
Python 3.11 + FastAPI con Jinja2 para las pantallas y uvicorn como servidor. La capa web solo traduce formularios a llamadas a casos de uso.

## Consecuencias
- El núcleo no importa fastapi, jinja2 ni uvicorn (verificado por script).
- La lógica de validación de formularios se queda en los adaptadores web; los casos de uso reciben DTOs ya saneados.
- Se descarta Django porque su ORM vive en el mismo nivel que el dominio y erosionaría la regla de dependencia.