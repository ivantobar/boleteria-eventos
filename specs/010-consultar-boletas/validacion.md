# Validación — CU-10: Consultar boletas

- **Iteración:** Iteración 2
- **Ejecutado por:** Ivan Alexander Tobar
- **Revisado por (Calidad y Proceso):** Luis Miguel Arias
- **Verificación de arquitectura:** `python -m scripts.verificar_dependencias` → `OK: el núcleo no depende de adaptadores.`

## Escenarios probados

### Escenario 1 — Flujo principal y reglas de negocio
- **Entrada:** POST /mis-boletas con documento=1053000001 y correo=estudiante@demo.co tras completar un pago aprobado.
- **Resultado esperado:** El comprador ingresa su documento y correo (sin contraseña) y visualiza todas sus boletas emitidas con código único aleatorio y su imagen QR.
- **Resultado obtenido:** Despliega las boletas con código BOL-XXXXXXXX, estado ACTIVA e imagen QR PNG renderizada.
- **Estado:** APROBADO
