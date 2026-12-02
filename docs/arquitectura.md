# Arquitectura del sistema de boletería

## 1. Resumen
MVP en Python 3.11 + FastAPI, con arquitectura hexagonal (ADR-0001, Propuesto → Aceptado en iteración 1). Núcleo sin frameworks; adaptadores intercambiables por .env. Base de datos relacional (SQLite por defecto, PostgreSQL por configuración).

## 2. Contexto
Sistema de boletería para eventos culturales de la universidad. Actores: comprador, organizador y tres sistemas externos simulados (pasarela de pago, SIA, mensajería). Reglas de negocio en docs/vision.md y docs/drivers.md.

## 3. Restricciones
Ver docs/vision.md §4. Todas provienen del docente.

## 4. Decisiones (ADRs)
- ADR-0001 Estilo hexagonal (Propuesto)
- ADR-0002 Backend Python + FastAPI
- ADR-0003 Frontend Jinja2 server-side
- ADR-0004 BD relacional con SQLite/PostgreSQL
- ADR-0005 Modelo de integración con pasarelas
- ADR-0006 Persistencia tras repositorios
- ADR-0007 Puertos externos (reloj, mensajería, SIA, QR, códigos)

## 5. Vista lógica
Ver docs/vistas/logica.md.

## 6. Vista de desarrollo
Ver docs/vistas/desarrollo.md.

## 7. Vista de procesos
Ver docs/vistas/procesos.md (secuencias de Reservar, Pagar, Confirmar tardío y Cancelar).

## 8. Vista física
Ver docs/vistas/fisica.md.

## 9. Deuda técnica aceptada
| # | Deuda | Motivo | Impacto |
|---|---|---|---|
| D-01 | El cupo no tiene control de concurrencia | MVP en SQLite, dos usuarios a la vez como máximo en la sustentación | Riesgo de sobreventa bajo carga real |
| D-02 | El organizador entra solo con su correo | No se pide autenticación en el enunciado | Acceso no verificado criptográficamente |
| D-03 | SIA, pasarela y mensajería simulados | Exigencia del docente (cambio por configuración) | No sirve en producción sin reescribir adaptadores |
| D-04 | Sin pruebas automatizadas | El docente no las pide | Validación manual con validacion.md |
| D-05 | QR guardado como BLOB o archivo, no en CDN | MVP local | No escala a muchos usuarios |
| D-06 | Sin tarea programada que libere reservas vencidas en background | El vencimiento se evalúa al consultar | Cálculo perezoso, no proactivo |
| D-07 | Configuración de adaptadores solo por .env (sin perfiles) | Simplicidad | El cambio requiere reiniciar el proceso |