# Roles TSPi del equipo

Equipo de 2 personas → doble asignación obligatoria: una persona toma el rol que elija y además el de Gerente de soporte (enunciado, sección "Proceso de desarrollo en equipo").

| Integrante | Rol principal | Rol adicional | Evidencia en el repo |
|---|---|---|---|
| Persona A | Gerente de desarrollo | Gerente de planeación | docs/vision.md, docs/drivers.md, docs/adr/, docs/arquitectura.md, aprueba cada specs/*/plan.md; administra el tablero y la capacidad |
| Persona B | Líder de equipo | Gerente de soporte | Convoca ceremonias, docs/ceremonias/*; administra el repo, ramas, permisos, README.md, .env.example, scripts/cargar_datos_demo.py |

Gerente de calidad y proceso: compartido entre A y B (lista de verificación de PR, regla de dependencia, revisión de validacion.md, retrospectivas). Se anota explícitamente porque el equipo es de 2.

## Justificación
- Gerente de desarrollo recae en A porque es quien custodia la arquitectura y el núcleo.
- Gerente de soporte se asigna a B (obligatorio cuando el equipo < 5) y se combina con Líder para no dejar huecos.