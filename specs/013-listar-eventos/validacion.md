# Validación — CU-13: Listar eventos (admin)

- **Iteración:** Iteración 2
- **Ejecutado por:** Ivan Alexander Tobar
- **Revisado por (Calidad y Proceso):** Luis Miguel Arias
- **Verificación de arquitectura:** `python -m scripts.verificar_dependencias` → `OK: el núcleo no depende de adaptadores.`

## Escenarios probados

### Escenario 1 — Flujo principal y reglas de negocio
- **Entrada:** GET /admin/eventos tras ingresar con organizador@demo.co.
- **Resultado esperado:** Muestra al organizador autenticado todos sus eventos (borradores, publicados y cancelados) con acceso a su gestión.
- **Resultado obtenido:** Lista los 5 eventos de demostración (4 publicados y 1 borrador) con su estado y botón Gestionar.
- **Estado:** APROBADO
