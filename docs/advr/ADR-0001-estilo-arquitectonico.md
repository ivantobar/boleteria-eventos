# ADR-0001 — Estilo arquitectónico: Hexagonal vs Clean Architecture

- Estado: Propuesto (se acepta en la iteración 1 tras la clase de arquitectura hexagonal)
- Fecha: Semana 0
- Decisores: Persona A (Gerente de desarrollo), Persona B (Líder)
- Relacionado con: QA-01, QA-02, QA-06, restricción "el núcleo no depende del exterior"

## Contexto
El proyecto exige dos cosas simultáneas: (1) que la pasarela de pago y el servicio de mensajería sean intercambiables por configuración, y (2) que el núcleo no dependa de frameworks, BD ni proveedores. Los drivers principales son modificabilidad (QA-01, QA-02) y testabilidad (QA-03, QA-04). El equipo es de dos personas con una semana por iteración.

## Alternativa A — Arquitectura Hexagonal
- Núcleo = dominio + casos de uso.
- Puertos explícitos (interfaces) hacia el exterior (RepositorioX, PasarelaPago, Reloj, …).
- Adaptadores de entrada (web) y salida (BD, pasarelas, mensajería, SIA, reloj, QR).
- Un único contenedor.py inyecta adaptadores en los casos de uso.
- Ventajas: número de puertos acotado, curva de aprendizaje baja, encaja con "cambiar la pasarela sin tocar el dominio".
- Desventajas: no impone capas de aplicación separadas; puede diluirse si el equipo no respeta la regla de dependencia.

## Alternativa B — Clean Architecture
- Capas: Entidades → Casos de uso → Adaptadores de interfaz → Frameworks.
- Puertos con nombre de "gateway" y "presenters" explícitos.
- Ventajas: mayor separación formal; útil en dominios grandes con muchas integraciones.
- Desventajas: introduce "presenters" y "DTO de frontera" que este proyecto no necesita; más ceremonia para 14 casos de uso y 2 personas; sobrediseño para el alcance.

## Decisión
Se elige Arquitectura Hexagonal.

## Consecuencias
- El núcleo vive en src/nucleo/ y no importa nada de src/adaptadores/ (regla verificada por script).
- Toda dependencia externa entra por src/contenedor.py, que la fábrica (fabrica_adaptadores.py) alimenta leyendo .env.
- La pasarela y la mensajería se intercambian cambiando PASARELA= / MENSAJERIA= en .env.
- La estructura de src/ refleja directamente el estilo (vista de desarrollo).
- Estado pasa a Aceptado al finalizar la clase de la iteración 1; si el equipo cambia de opinión, se ajusta la vista de desarrollo.