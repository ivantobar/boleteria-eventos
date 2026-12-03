# Roles TSPi del equipo

Equipo de 2 personas con doble asignación obligatoria: según las reglas del
proyecto, cuando el equipo tiene menos de 5 integrantes, una persona asume
el rol que elija y adicionalmente el de **Gerente de soporte**.

## Asignación actual

| Integrante | Usuario GitHub | Rol principal | Rol adicional | Evidencia en el repositorio |
|---|---|---|---|---|
| Luis Miguel Arias | @NaikerWins | Gerente de desarrollo | Gerente de planeación | docs/vision.md, docs/drivers.md, docs/advr/, docs/arquitectura.md, núcleo hexagonal (src/nucleo/), aprobación de plan.md, tablero de GitHub Projects |
| Ivan Alexander Tobar | @ivantobar | Líder de equipo | Gerente de soporte | Convocatoria de ceremonias, actas en docs/ceremonias/, administración del repositorio y ramas, .github/, README.md, .env.example, adaptadores (src/adaptadores/) y src/main.py |

**Gerente de calidad y proceso:** rol compartido explícitamente entre
**Luis Miguel Arias** e **Ivan Alexander Tobar** (revisión cruzada de Pull
Requests, ejecución de scripts/verificar_dependencias.py, validación de
validacion.md y moderación de retrospectivas).

## Justificación del reparto
- **Gerente de desarrollo y planeación (Luis Miguel Arias):** custodia la
  arquitectura hexagonal, el núcleo del dominio/casos de uso y la coherencia
  entre drivers, ADRs y vistas.
- **Líder de equipo y Gerente de soporte (Ivan Alexander Tobar):** asume la
  doble asignación obligatoria de soporte técnico (entorno reproducible,
  configuración .env, adaptadores e integración web) junto con la
  coordinación de entregas y ceremonias.
