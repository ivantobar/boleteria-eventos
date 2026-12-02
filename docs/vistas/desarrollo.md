# Vista de desarrollo

## Estructura de carpetas (coincide con el código)

src/
├── nucleo/                       ← NÚCLEO (sin frameworks)
│   ├── dominio/
│   │   ├── entidades/
│   │   │   ├── evento.py
│   │   │   ├── localidad.py
│   │   │   ├── reserva.py
│   │   │   ├── pago.py
│   │   │   ├── boleta.py
│   │   │   ├── comprador.py
│   │   │   ├── organizador.py
│   │   │   └── vinculo.py
│   │   ├── servicios/
│   │   │   └── politica_tarifas.py
│   │   ├── reglas.py
│   │   └── excepciones.py
│   ├── casos_uso/
│   │   ├── crear_evento.py
│   │   ├── agregar_localidad.py
│   │   ├── publicar_evento.py
│   │   ├── consultar_cartelera.py
│   │   ├── consultar_evento.py
│   │   ├── reservar_boletas.py
│   │   ├── consultar_reserva.py
│   │   ├── pagar_reserva.py
│   │   ├── confirmar_pago.py
│   │   ├── consultar_boletas.py
│   │   ├── cancelar_evento.py
│   │   ├── ingresar_organizador.py
│   │   ├── listar_eventos.py
│   │   ├── listar_pagos_pendientes.py
│   │   ├── dtos.py
│   │   └── comunes/
│   │       ├── emisor_boletas.py
│   │       ├── exigir.py
│   │       ├── mensajes.py
│   │       ├── procesador_resultado_pago.py
│   │       ├── servicio_cupo.py
│   │       └── servicio_reembolso.py
│   └── puertos/salida/
│       ├── repositorios.py
│       ├── pasarela_pago.py
│       ├── servicio_mensajeria.py
│       ├── consulta_sia.py
│       ├── reloj.py
│       ├── generador_qr.py
│       └── generador_codigos.py
├── adaptadores/
│   ├── entrada/web/             ← FastAPI + Jinja2
│   └── salida/                  ← persistencia, pasarelas, etc.
├── contenedor.py
├── fabrica_adaptadores.py
└── configuracion.py

## Regla de dependencia
Ningún archivo dentro de src/nucleo/ importa nada de src/adaptadores/ ni de frameworks. Se verifica automáticamente con python -m scripts.verificar_dependencias.

## Mapeo exigencia → archivo
| Exigencia | Dónde se cumple |
|---|---|
| Núcleo sin frameworks | src/nucleo/* + scripts/verificar_dependencias.py |
| BD relacional | src/adaptadores/salida/persistencia/ + ADR-0004 |
| Reloj como puerto | src/nucleo/puertos/salida/reloj.py + ADR-0007 |
| Intercambiabilidad pasarela | src/fabrica_adaptadores.py + .env + ADR-0005 |
| Intercambiabilidad mensajería | idem + ADR-0007 |
| Descuentos por tipo | src/nucleo/dominio/servicios/politica_tarifas.py |
| Cupo | src/nucleo/casos_uso/comunes/servicio_cupo.py |
| Confirmación tardía | src/nucleo/casos_uso/comunes/procesador_resultado_pago.py |