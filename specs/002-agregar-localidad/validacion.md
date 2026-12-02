# Validación — CU-02: Agregar localidad

- **Iteración:** Iteración 1
- **Ejecutado por:** Luis Miguel Arias
- **Revisado por (Calidad y Proceso):** Ivan Alexander Tobar
- **Verificación de arquitectura:** `python -m scripts.verificar_dependencias` → `OK: el núcleo no depende de adaptadores.`

## Escenarios probados

### Escenario 1 — Flujo principal y reglas de negocio
- **Entrada:** POST /admin/eventos/{id}/localidades con nombre='Preferencial', aforo=50, precio=40000 en evento BORRADOR y luego intento en evento PUBLICADO.
- **Resultado esperado:** Mientras el evento esté en BORRADOR, el organizador agrega localidades con nombre, aforo > 0 y precio > 0 en pesos colombianos. Si el evento ya está PUBLICADO, se rechaza la modificación.
- **Resultado obtenido:** Localidad creada en BORRADOR; error de negocio HTTP 400 al intentar agregar localidad en evento PUBLICADO.
- **Estado:** APROBADO
