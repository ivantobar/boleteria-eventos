# Visión del sistema de boletería

## 1. Objetivos de negocio
- Digitalizar la venta de boletas de eventos culturales de la universidad.
- Cobrar por medios electrónicos con una pasarela intercambiable.
- Eliminar la sobreventa aplicando el cupo disponible por localidad.
- Atender tres tipos de comprador (estudiante, egresado, público general) con descuentos diferenciados.
- Notificar automáticamente al comprador (boletas con QR, reembolsos, cancelaciones).

## 2. Alcance
Incluye:
- Administración: crear evento, agregar localidades, publicar, cancelar, listar eventos y pagos pendientes, ingresar organizador.
- Compra: consultar cartelera, consultar evento, reservar boletas, pagar, confirmar pago, consultar boletas y reserva.
- Integración con pasarela de pago, SIA y servicio de mensajería, todos simulados y sustituibles por configuración.

No incluye:
- Pasarelas reales en producción.
- Autenticación con contraseña (el organizador entra solo con su correo en v1, deuda técnica documentada).
- Diseño visual elaborado (el docente no lo evalúa).
- Pruebas automatizadas (se sustituyen por validacion.md escenario por escenario).

## 3. Interesados
| Interesado | Interés | Cómo lo cubre el sistema |
|---|---|---|
| Comprador (estudiante, egresado, público) | Comprar sin filas y recibir boleta digital | Flujo web + QR |
| Organizador | Publicar eventos y controlar aforo | Panel admin |
| Universidad | Cobrar en línea sin sobreventa | Reglas de negocio + BD relacional |
| Docente | Verificar arquitectura y proceso | Documentación en docs/ y specs/ |

## 4. Restricciones (exigencias arquitectónicas del docente)
Estas no se negocian y se verifican en el código:
1. Estilo arquitectónico elegido con criterio y justificado en un ADR que compare hexagonal vs Clean.
2. El núcleo no depende de frameworks, base de datos, web ni proveedores.
3. Persistencia en base de datos relacional, justificada en un ADR.
4. El tiempo es un puerto: reloj del sistema + reloj controlable.
5. Tecnología (backend, frontend, BD) justificada por drivers, no por preferencia.
6. Script de datos de demostración con organizador, eventos, compradores, estudiantes y egresados del SIA.
7. README que permita instalar y ejecutar desde cero.
8. Entrega funcional en dos partes: administración y comprador.

## 5. Supuestos
- El SIA expone documento → (es_estudiante, es_egresado); aquí se simula con un adaptador.
- La pasarela responde en < 10 min (aunque puede quedar "pendiente" hasta que se consulte).
- El comprador tiene correo y celular válidos.
- El organizador se identifica por correo (v1, sin contraseña).
- Se trabaja en dos iteraciones de una semana.
- Dos personas asumen roles TSPi con doble asignación (una toma el rol de soporte además del suyo).