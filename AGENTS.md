# AGENTS.md

Este archivo se carga manualmente al iniciar cada sesión con el agente.

## Contexto del proyecto
Sistema de boletería en Python 3.11 + FastAPI, arquitectura hexagonal.

## Reglas para el agente
1. No tocar el núcleo para nada relacionado con frameworks, BD o proveedores.
2. Todo cambio debe ir en una rama feat/CU-XX-descripcion.
3. Un commit por tarea con formato T-XX-YY verbo objeto.
4. Si el agente propone romper la regla de dependencia → rechazar y documentar en ADR.
5. No inventar componentes que no estén en docs/vistas/desarrollo.md.
6. Líneas ≤ 79 caracteres.
7. Cada cambio en comportamiento → actualizar spec.md en el mismo commit.

## Comandos de verificación
- python -m scripts.verificar_dependencias
- python -m pytest (no exigido por el docente, se deja como opcional)