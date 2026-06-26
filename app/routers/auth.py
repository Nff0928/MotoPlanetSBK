"""Rutas de autenticación: inicio y cierre de sesión para admins y trabajadores."""
from fastapi import APIRouter, Form, Request
from fastapi.responses import RedirectResponse
from starlette.status import HTTP_303_SEE_OTHER

from app.auth import cerrar_sesion, iniciar_sesion, usuario_actual
from app.templating import templates

router = APIRouter()


def _redireccion_segun_rol(rol: str) -> str:
    return "/admin/citas" if rol == "admin" else "/trabajador/citas"


@router.get("/login")
def mostrar_login(request: Request):
    """Renderiza el formulario de inicio de sesión."""
    usuario = usuario_actual(request)
    if usuario:
        return RedirectResponse(_redireccion_segun_rol(usuario["rol"]), status_code=HTTP_303_SEE_OTHER)
    return templates.TemplateResponse(request, "login.html")


@router.post("/login")
def procesar_login(request: Request, email: str = Form(...), password: str = Form(...)):
    """Valida las credenciales y redirige al dashboard según el rol."""
    try:
        usuario = iniciar_sesion(request, email, password)
    except ValueError as exc:
        return templates.TemplateResponse(
            request, "login.html", {"error": str(exc)}, status_code=401
        )
    return RedirectResponse(_redireccion_segun_rol(usuario["rol"]), status_code=HTTP_303_SEE_OTHER)


@router.get("/logout")
def logout(request: Request):
    """Cierra la sesión actual y vuelve al inicio."""
    cerrar_sesion(request)
    return RedirectResponse("/", status_code=HTTP_303_SEE_OTHER)
