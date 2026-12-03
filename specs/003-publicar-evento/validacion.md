# Validación — CU-03: Publicar evento

- **Iteración:** Iteración 1
- **Ejecutado por:** Luis Miguel Arias
- **Revisado por (Calidad y Proceso):** Ivan Alexander Tobar
- **Verificación de arquitectura:** `python -m scripts.verificar_dependencias` → `OK: el núcleo no depende de adaptadores.`

## Escenarios probados

### Escenario 1 — Flujo principal y reglas de negocio
- **Entrada:** POST /admin/eventos/{id}/publicar sobre evento con localidades y sobre evento sin localidades.
- **Resultado esperado:** Un evento en BORRADOR con al menos una localidad pasa a estado PUBLICADO y queda visible en la cartelera para reservas.
- **Resultado obtenido:** Evento con localidades pasa a PUBLICADO y aparece en /; evento sin localidades retorna error de negocio.
- **Estado:** APROBADO
