import base64
from datetime import datetime
from pathlib import Path

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from src.adaptadores.salida.reloj.reloj_controlable import RelojControlable
from src.contenedor import Contenedor
from src.nucleo.dominio.entidades.pago import EstadoPago
from src.nucleo.dominio.excepciones import (
    DatoInvalido,
    ErrorDeNegocio,
    NoEncontrado,
)

PLANTILLAS = Path(__file__).resolve().parent / "plantillas"


def _a_base64(datos: bytes) -> str:
    return base64.b64encode(datos).decode("ascii")


def _parsear_fecha(valor: str) -> datetime:
    try:
        return datetime.fromisoformat(valor)
    except ValueError as exc:
        raise DatoInvalido("Formato de fecha y hora invalido") from exc


def crear_aplicacion(c: Contenedor) -> FastAPI:
    app = FastAPI(title="Sistema de Boleteria")
    templates = Jinja2Templates(directory=str(PLANTILLAS))
    templates.env.filters["b64"] = _a_base64

    @app.exception_handler(ErrorDeNegocio)
    async def manejar_error_negocio(request: Request, exc: ErrorDeNegocio):
        codigo = 404 if isinstance(exc, NoEncontrado) else 400
        return templates.TemplateResponse(
            request=request,
            name="error.html",
            context={"codigo": codigo, "mensaje": str(exc)},
            status_code=codigo,
        )

    @app.get("/", response_class=HTMLResponse)
    def cartelera(request: Request):
        eventos = c.consultar_cartelera.ejecutar()
        return templates.TemplateResponse(
            request=request,
            name="cartelera.html",
            context={"eventos": eventos},
        )

    @app.get("/eventos/{evento_id}", response_class=HTMLResponse)
    def detalle_evento(request: Request, evento_id: int):
        vista = c.consultar_evento.ejecutar(evento_id)
        return templates.TemplateResponse(
            request=request,
            name="evento.html",
            context={"vista": vista},
        )

    @app.post("/eventos/{evento_id}/reservas")
    def reservar(
        evento_id: int,
        localidad_id: int = Form(...),
        cantidad: int = Form(...),
        documento: str = Form(...),
        correo: str = Form(...),
        celular: str = Form(...),
    ):
        reserva = c.reservar_boletas.ejecutar(
            evento_id, localidad_id, cantidad, documento, correo, celular
        )
        return RedirectResponse(f"/reservas/{reserva.id}", status_code=303)

    @app.get("/reservas/{reserva_id}", response_class=HTMLResponse)
    def ver_reserva(request: Request, reserva_id: int):
        vista = c.consultar_reserva.ejecutar(reserva_id)
        return templates.TemplateResponse(
            request=request,
            name="reserva.html",
            context={"vista": vista},
        )

    @app.post("/reservas/{reserva_id}/pagos")
    def pagar(reserva_id: int, medio_pago: str = Form(...)):
        c.pagar_reserva.ejecutar(reserva_id, medio_pago)
        return RedirectResponse(f"/reservas/{reserva_id}", status_code=303)

    @app.get("/mis-boletas", response_class=HTMLResponse)
    def form_mis_boletas(request: Request):
        return templates.TemplateResponse(
            request=request,
            name="mis_boletas.html",
            context={"boletas": None, "documento": "", "correo": ""},
        )

    @app.post("/mis-boletas", response_class=HTMLResponse)
    def consultar_mis_boletas(
        request: Request,
        documento: str = Form(...),
        correo: str = Form(...),
    ):
        boletas = c.consultar_boletas.ejecutar(documento, correo)
        return templates.TemplateResponse(
            request=request,
            name="mis_boletas.html",
            context={
                "boletas": boletas,
                "documento": documento,
                "correo": correo,
            },
        )

    @app.get("/admin/ingresar", response_class=HTMLResponse)
    def form_ingresar_admin(request: Request):
        return templates.TemplateResponse(
            request=request,
            name="admin_ingresar.html",
            context={},
        )

    @app.post("/admin/ingresar")
    def ingresar_admin(correo: str = Form(...)):
        organizador = c.ingresar_organizador.ejecutar(correo)
        resp = RedirectResponse("/admin/eventos", status_code=303)
        resp.set_cookie("org_id", str(organizador.id))
        return resp

    @app.get("/admin/eventos", response_class=HTMLResponse)
    def admin_eventos(request: Request):
        org_id = request.cookies.get("org_id")
        if not org_id:
            return RedirectResponse("/admin/ingresar", status_code=303)
        eventos = c.listar_eventos.ejecutar(int(org_id))
        return templates.TemplateResponse(
            request=request,
            name="admin_eventos.html",
            context={"eventos": eventos},
        )

    @app.post("/admin/eventos")
    def admin_crear_evento(
        request: Request,
        nombre: str = Form(...),
        inicio: str = Form(...),
        lugar: str = Form(...),
    ):
        org_id = request.cookies.get("org_id")
        if not org_id:
            return RedirectResponse("/admin/ingresar", status_code=303)
        fecha = _parsear_fecha(inicio)
        evento = c.crear_evento.ejecutar(int(org_id), nombre, fecha, lugar)
        return RedirectResponse(f"/admin/eventos/{evento.id}", status_code=303)

    @app.get("/admin/eventos/{evento_id}", response_class=HTMLResponse)
    def admin_detalle_evento(request: Request, evento_id: int):
        if not request.cookies.get("org_id"):
            return RedirectResponse("/admin/ingresar", status_code=303)
        vista = c.consultar_evento.ejecutar(evento_id)
        return templates.TemplateResponse(
            request=request,
            name="admin_evento_detalle.html",
            context={"vista": vista},
        )

    @app.post("/admin/eventos/{evento_id}/localidades")
    def admin_agregar_localidad(
        evento_id: int,
        nombre: str = Form(...),
        aforo: int = Form(...),
        precio: int = Form(...),
    ):
        c.agregar_localidad.ejecutar(evento_id, nombre, aforo, precio)
        return RedirectResponse(f"/admin/eventos/{evento_id}", status_code=303)

    @app.post("/admin/eventos/{evento_id}/publicar")
    def admin_publicar_evento(evento_id: int):
        c.publicar_evento.ejecutar(evento_id)
        return RedirectResponse(f"/admin/eventos/{evento_id}", status_code=303)

    @app.post("/admin/eventos/{evento_id}/cancelar")
    def admin_cancelar_evento(evento_id: int):
        c.cancelar_evento.ejecutar(evento_id)
        return RedirectResponse(f"/admin/eventos/{evento_id}", status_code=303)

    @app.get("/simulador", response_class=HTMLResponse)
    def simulador(request: Request):
        pendientes = c.listar_pagos_pendientes.ejecutar()
        es_controlable = isinstance(c.reloj, RelojControlable)
        return templates.TemplateResponse(
            request=request,
            name="simulador.html",
            context={
                "pendientes": pendientes,
                "hora_actual": c.reloj.ahora(),
                "es_controlable": es_controlable,
            },
        )

    @app.post("/simulador/reloj")
    def avanzar_reloj(minutos: int = Form(...)):
        if isinstance(c.reloj, RelojControlable):
            c.reloj.avanzar(minutos)
        return RedirectResponse("/simulador", status_code=303)

    @app.post("/simulador/pagos/{referencia}/confirmar")
    def confirmar_pago_web(referencia: str, decision: str = Form(...)):
        estado = (
            EstadoPago.APROBADO
            if decision == "APROBADO"
            else EstadoPago.RECHAZADO
        )
        c.confirmar_pago.ejecutar(referencia, estado)
        return RedirectResponse("/simulador", status_code=303)

    return app
