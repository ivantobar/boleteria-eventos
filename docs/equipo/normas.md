# Normas del equipo

Acordadas por **Luis Miguel Arias** (@NaikerWins) e
**Ivan Alexander Tobar** (@ivantobar).

## 1. Comunicación y reuniones
- **Canal oficial:** WhatsApp del equipo y comentarios en Issues/PRs de GitHub.
- **Tiempo máximo de respuesta:** 2 horas en horario de trabajo
  (8:00 a. m. a 10:00 p. m.).
- **Ceremonias:** planeación al inicio de cada iteración, seguimiento diario
  asíncrono por chat, revisión y retrospectiva al cierre. Actas registradas
  en docs/ceremonias/iteracion-01/ y docs/ceremonias/iteracion-02/.

## 2. Toma de decisiones y cumplimiento
- Las decisiones técnicas se toman por consenso verificando siempre los ADRs
  y la regla de dependencia; en caso de empate en arquitectura decide el
  Gerente de desarrollo, y en entorno/entrega decide el Líder de equipo.
- Cualquier bloqueo técnico se reporta de inmediato en el canal oficial.

## 3. Convenciones de código y Git
- Python 3.11+, estilo PEP 8, líneas <= 79 caracteres.
- Rama main protegida mediante Pull Requests; ramas de trabajo con formato
  feat/CU-XX-descripcion o feat/adaptadores-descripcion.
- Un commit por tarea con formato T-XX-YY verbo objeto.

## 4. Pull Requests y Definición de Terminado (DoD)
- Todo PR incluye Closes #<issue> en su descripción y es revisado por el
  otro integrante.
- **Lista de verificación obligatoria:**
  1. python -m scripts.verificar_dependencias ejecutado sin errores.
  2. Cambio de adaptadores funcional solo editando .env.
  3. Documentación SDD (spec.md, plan.md, tasks.md, validacion.md)
     coherente con el código.

## Firmas de acuerdo
- Luis Miguel Arias (@NaikerWins) — Gerente de desarrollo y planeación
- Ivan Alexander Tobar (@ivantobar) — Líder de equipo y Gerente de soporte
