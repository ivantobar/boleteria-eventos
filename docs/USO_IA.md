# Declaración de uso de Inteligencia Artificial

## 1. Herramientas utilizadas
- **Asistente / Agente de IA:** Antigravity / Gemini (asistencia guiada por
  fases SDD con carga manual de `AGENTS.md` y `prompts/`).
- **Integrantes responsables de revisión:** Luis Miguel Arias (`@NaikerWins`)
  e Ivan Alexander Tobar (`@ivantobar`).

## 2. Fases en las que se utilizó IA
1. **Fase 1 (Especificación):** redacción estructurada de los 14 archivos
   `spec.md` a partir de las reglas de negocio del enunciado y `drivers.md`.
2. **Fase 2 (Planeación técnica):** generación de `plan.md` mapeando cada
   caso de uso contra `docs/vistas/desarrollo.md` y `docs/advr/ADR-0001` a
   `ADR-0007`.
3. **Fase 3 (Descomposición de tareas):** división en tareas `T-XX-YY` de
   máximo 4 horas en `tasks.md`.
4. **Fase 4 (Implementación):** apoyo en la generación de adaptadores de
   salida (`src/adaptadores/salida/`), repositorios SQLAlchemy, rutas
   FastAPI y plantillas Jinja2.
5. **Fase 5 (Validación y soporte):** estructuración de escenarios en
   `validacion.md`, actas de ceremonias y `README.md`.

## 3. Qué corrigió y ajustó el equipo a mano
- **Ubicación y doble asignación de roles TSPi:** el agente inicialmente
  ubicó los roles en `docs/roles.md` sin la doble asignación obligatoria;
  el equipo movió el archivo a `docs/equipo/roles.md` y dejó explícito el
  rol adicional de Gerente de soporte para Ivan Alexander Tobar.
- **Protección de la regla de dependencia:** se revisó cada adaptador y
  se ejecutó `python -m scripts.verificar_dependencias` para garantizar que
  ningún archivo dentro de `src/nucleo/` importara FastAPI, SQLAlchemy ni
  clases de `src/adaptadores/`.
- **Coherencia con configuración `.env` y contratos:** se ajustaron los
  nombres de pasarelas (`pagofacil` y `paycol`), la ruta del SIA simulado
  (`datos/sia_simulado.json`) y el manejo de `RelojControlable` en
  `/simulador` para demostrar vencimientos de 10 minutos y confirmaciones
  tardías sin modificar el núcleo.
- **Revisión humana de escenarios:** cada caso de uso fue probado en el
  navegador con los datos de `scripts/cargar_datos_demo.py` antes de
  registrar su resultado en `validacion.md`.
