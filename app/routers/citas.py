"""Detalle de servicios con agenda de citas, y dashboards de admin/trabajador."""
from typing import Optional

from fastapi import APIRouter, Depends, Form, HTTPException, Request, WebSocket, WebSocketDisconnect
from fastapi.responses import RedirectResponse
from pydantic import ValidationError
from starlette.status import HTTP_303_SEE_OTHER

from app.auth import requerir_rol
from app.database import get_supabase, get_supabase_admin
from app.models import CitaForm
from app.templating import templates
from app.websocket_manager import gestor_conexiones

router = APIRouter()


def _obtener_servicio_por_slug(slug: str) -> Optional[dict]:
    """Busca un servicio activo por su slug (URL amigable)."""
    cliente = get_supabase()
    try:
        respuesta = (
            cliente.table("servicios").select("*").eq("slug", slug).eq("activo", True).single().execute()
        )
        return respuesta.data
    except Exception:
        return None


def _obtener_trabajadores() -> list[dict]:
    admin = get_supabase_admin()
    respuesta = admin.table("perfiles").select("*").eq("rol", "trabajador").order("nombre").execute()
    return respuesta.data or []


def _obtener_citas(trabajador_id: Optional[str] = None) -> list[dict]:
    """Lista las citas con el nombre del servicio y del trabajador embebidos."""
    admin = get_supabase_admin()
    consulta = (
        admin.table("citas")
        .select("*, servicio:servicios(nombre, slug), trabajador:perfiles(nombre)")
    )
    if trabajador_id:
        consulta = consulta.eq("trabajador_id", trabajador_id)
    respuesta = consulta.order("fecha").order("hora").execute()
    return respuesta.data or []


# ─── Página informativa + agenda pública ───

@router.get("/servicios/{slug}")
def detalle_servicio(slug: str, request: Request):
    """Página informativa de un servicio, con formulario para agendar cita."""
    servicio = _obtener_servicio_por_slug(slug)
    if not servicio:
        raise HTTPException(status_code=404)
    return templates.TemplateResponse(request, "servicio_detalle.html", {"servicio": servicio})


@router.post("/servicios/{slug}/agendar")
async def agendar_cita(
    slug: str,
    request: Request,
    cliente_nombre: str = Form(...),
    cliente_email: str = Form(...),
    cliente_telefono: str = Form(""),
    fecha: str = Form(...),
    hora: str = Form(...),
    notas: str = Form(""),
):
    """Valida y guarda una nueva cita asociada al servicio, sin necesidad de iniciar sesión."""
    servicio = _obtener_servicio_por_slug(slug)
    if not servicio:
        raise HTTPException(status_code=404)

    agendada = False
    errores = None
    try:
        datos = CitaForm(
            cliente_nombre=cliente_nombre,
            cliente_email=cliente_email,
            cliente_telefono=cliente_telefono or None,
            fecha=fecha,
            hora=hora,
            notas=notas or None,
        )
        cliente = get_supabase()
        creada = (
            cliente.table("citas")
            .insert(
                {
                    "servicio_id": str(servicio["id"]),
                    "cliente_nombre": datos.cliente_nombre,
                    "cliente_email": datos.cliente_email,
                    "cliente_telefono": datos.cliente_telefono,
                    "fecha": datos.fecha.isoformat(),
                    "hora": datos.hora.isoformat(),
                    "notas": datos.notas,
                }
            )
            .execute()
        )
        agendada = True
        if creada.data:
            await gestor_conexiones.difundir({"tipo": "nueva_cita", "cita": creada.data[0]})
    except ValidationError as exc:
        errores = exc.errors()

    return templates.TemplateResponse(
        request,
        "servicio_detalle.html",
        {"servicio": servicio, "agendada": agendada, "errores": errores},
    )


# ─── Dashboard admin: ve y gestiona todas las citas ───

@router.get("/admin/citas")
def panel_admin(request: Request, usuario: dict = Depends(requerir_rol(["admin"]))):
    citas = _obtener_citas()
    trabajadores = _obtener_trabajadores()
    return templates.TemplateResponse(
        request, "admin/citas.html", {"citas": citas, "trabajadores": trabajadores}
    )


@router.post("/admin/citas/{cita_id}/asignar")
async def asignar_trabajador(
    cita_id: str,
    request: Request,
    trabajador_id: str = Form(...),
    usuario: dict = Depends(requerir_rol(["admin"])),
):
    admin = get_supabase_admin()
    respuesta = (
        admin.table("citas")
        .update({"trabajador_id": trabajador_id, "estado": "asignada"})
        .eq("id", cita_id)
        .execute()
    )
    if respuesta.data:
        await gestor_conexiones.difundir({"tipo": "actualizacion_cita", "cita": respuesta.data[0]})
    return RedirectResponse("/admin/citas", status_code=HTTP_303_SEE_OTHER)


@router.post("/admin/citas/{cita_id}/estado")
async def cambiar_estado_admin(
    cita_id: str,
    request: Request,
    estado: str = Form(...),
    usuario: dict = Depends(requerir_rol(["admin"])),
):
    admin = get_supabase_admin()
    respuesta = admin.table("citas").update({"estado": estado}).eq("id", cita_id).execute()
    if respuesta.data:
        await gestor_conexiones.difundir({"tipo": "actualizacion_cita", "cita": respuesta.data[0]})
    return RedirectResponse("/admin/citas", status_code=HTTP_303_SEE_OTHER)


# ─── Dashboard trabajador: solo ve y actualiza sus propias citas ───

@router.get("/trabajador/citas")
def panel_trabajador(request: Request, usuario: dict = Depends(requerir_rol(["trabajador"]))):
    citas = _obtener_citas(trabajador_id=usuario["id"])
    return templates.TemplateResponse(request, "trabajador/citas.html", {"citas": citas})


@router.post("/trabajador/citas/{cita_id}/estado")
async def cambiar_estado_trabajador(
    cita_id: str,
    request: Request,
    estado: str = Form(...),
    usuario: dict = Depends(requerir_rol(["trabajador"])),
):
    if estado not in ("comenzada", "terminada"):
        raise HTTPException(status_code=400, detail="Estado no permitido")

    admin = get_supabase_admin()
    actual = admin.table("citas").select("trabajador_id").eq("id", cita_id).single().execute()
    if not actual.data or str(actual.data.get("trabajador_id")) != str(usuario["id"]):
        raise HTTPException(status_code=403, detail="Esta cita no está asignada a ti")

    respuesta = admin.table("citas").update({"estado": estado}).eq("id", cita_id).execute()
    if respuesta.data:
        await gestor_conexiones.difundir({"tipo": "actualizacion_cita", "cita": respuesta.data[0]})
    return RedirectResponse("/trabajador/citas", status_code=HTTP_303_SEE_OTHER)


# ─── WebSocket de tiempo real (solo admin/trabajador autenticados) ───

@router.websocket("/ws/citas")
async def ws_citas(websocket: WebSocket):
    usuario = websocket.session.get("usuario")
    if not usuario or usuario.get("rol") not in ("admin", "trabajador"):
        await websocket.close(code=4401)
        return

    await gestor_conexiones.conectar(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        gestor_conexiones.desconectar(websocket)
