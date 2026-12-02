# Acta de retrospectiva — Iteración 1

- **Fecha:** 27/11/2026
- **Moderadores:** Luis Miguel Arias e Ivan Alexander Tobar

## Qué salió bien
- La regla de dependencia se mantuvo intacta
  (scripts/verificar_dependencias.py en verde en cada commit).
- RelojControlable permitió probar el vencimiento de 10 minutos y el
  cierre de venta sin esperas reales.

## Qué se puede mejorar
- Ajustar la estimación de los adaptadores de integración y persistencia SQL.
- Actualizar los archivos validacion.md inmediatamente al cerrar cada caso
  de uso en lugar de acumularlos al final.

## Acciones de mejora (creadas como issues con etiqueta mejora)
1. **Issue #M1:** Sumar un margen del 20 % a tareas de adaptadores externos.
   Responsable: Luis Miguel Arias.
2. **Issue #M2:** Incluir la actualización de validacion.md como criterio
   obligatorio antes de aprobar cualquier PR. Responsable: Ivan Alexander Tobar.
