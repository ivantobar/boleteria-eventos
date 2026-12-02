# ADR-0007 — Puertos externos: reloj, mensajería, SIA, QR y códigos

- Estado: Aceptado
- Fecha: Semana 0

## Contexto
El enunciado exige:
- Reloj como puerto, con reloj del sistema y reloj controlable.
- Mensajería y SIA sustituibles por configuración.
- QR generado por el sistema.
- Código único y no consecutivo para cada boleta.

## Decisión
Cinco puertos en src/nucleo/puertos/salida/:

| Puerto | Método(s) | Adaptadores |
|---|---|---|
| Reloj | ahora() | RelojSistema, RelojControlable |
| ServicioMensajeria | enviar(destinatario, asunto, cuerpo) | MensajeriaConsola, MensajeriaArchivo |
| ConsultaSia | consultar_tipo_publico(documento) | SiaSimulado (lee JSON de estudiantes y egresados) |
| GeneradorQr | generar(texto) -> bytes | QrPng |
| GeneradorCodigos | nuevo_codigo() -> str | CodigoAleatorioNoConsecutivo |

## Consecuencias
- Cambiar de mensajería = MENSAJERIA= en .env.
- Adelantar el reloj = RELOJ=controlable (pantalla /simulador).
- El SIA simulado toma sus datos de datos/sia.json.
- El QR se guarda como bytes en el adaptador de persistencia (columna BLOB o archivo .png referenciado).
- Ninguno de estos puertos importa frameworks en el núcleo.