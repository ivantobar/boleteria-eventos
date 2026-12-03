# Validación — CU-12: Ingresar organizador

- **Iteración:** Iteración 2
- **Ejecutado por:** Ivan Alexander Tobar
- **Revisado por (Calidad y Proceso):** Luis Miguel Arias
- **Verificación de arquitectura:** `python -m scripts.verificar_dependencias` → `OK: el núcleo no depende de adaptadores.`

## Escenarios probados

### Escenario 1 — Flujo principal y reglas de negocio
- **Entrada:** POST /admin/ingresar con correo=organizador@demo.co y con un correo inexistente.
- **Resultado esperado:** Valida el correo del organizador registrado e inicia su sesión administrativa mediante cookie org_id para gestionar sus eventos.
- **Resultado obtenido:** Correo válido redirige a /admin/eventos; correo no registrado muestra error controlado.
- **Estado:** APROBADO
