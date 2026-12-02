# Normas del equipo

## Convenciones de código
- Python 3.11+, PEP 8, líneas ≤ 79 caracteres (formatear con black/ruff).
- Nombres de archivo en snake_case; clases en PascalCase.
- Cada archivo del núcleo empieza con un docstring de una línea.

## Ramas y commits
- main protegida; no se hace push directo.
- Ramas: feat/CU-XX-descripcion-corta.
- Formato de commit: T-XX-YY verbo objeto (ej. T-09-04 implementa ReservarBoletas).
- Un commit por tarea, sin commits "de limpieza" mezclados.

## Pull requests
- Descripción con Closes #<issue>.
- Revisión obligatoria por alguien distinto del autor.
- Lista de verificación incluye: "el núcleo no importa adaptadores" y "corre verificar_dependencias".

## Definición de terminado (DoD)
1. Código en la rama y formateado.
2. python -m scripts.verificar_dependencias en verde.
3. spec.md, plan.md, tasks.md y validacion.md actualizados.
4. PR aprobado y fusionado.
5. Issue cerrado automáticamente.

## Reuniones
- Planeación (lunes), seguimiento diario asíncrono por chat, revisión y retrospectiva (viernes).
- Actas en docs/ceremonias/iteracion-0X/.