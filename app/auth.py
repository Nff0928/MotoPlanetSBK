"""Sesión, login/logout y control de acceso por rol (admin / trabajador).

La autenticación la resuelve Supabase Auth. Aquí solo guardamos en la
sesión (cookie firmada) el resultado: id, email, nombre y rol del usuario,
para no tener que volver a golpear Supabase en cada request.
"""
from typing import Callable, Optional

from fastapi import HTTPException, Request

from app.database import get_supabase, get_supabase_admin


def iniciar_sesion(request: Request, email: str, password: str) -> dict:
    """Valida credenciales contra Supabase Auth y guarda el usuario en la sesión.

    Lanza ValueError con un mensaje apto para mostrar al usuario si las
    credenciales son inválidas o la cuenta no tiene un rol asignado.
    """
    cliente = get_supabase()
    try:
        respuesta = cliente.auth.sign_in_with_password({"email": email, "password": password})
    except Exception as exc:
        raise ValueError("Correo o contraseña incorrectos") from exc

    if not respuesta.user:
        raise ValueError("Correo o contraseña incorrectos")

    admin = get_supabase_admin()
    try:
        perfil_resp = admin.table("perfiles").select("*").eq("id", respuesta.user.id).single().execute()
        perfil = perfil_resp.data
    except Exception as exc:
        raise ValueError("Tu cuenta no tiene un rol asignado. Contacta al administrador.") from exc

    usuario = {
        "id": perfil["id"],
        "email": respuesta.user.email,
        "nombre": perfil["nombre"],
        "rol": perfil["rol"],
    }
    request.session["usuario"] = usuario
    return usuario


def cerrar_sesion(request: Request) -> None:
    """Elimina al usuario de la sesión actual."""
    request.session.pop("usuario", None)


def usuario_actual(request: Request) -> Optional[dict]:
    """Retorna el usuario en sesión (o None si no hay nadie autenticado)."""
    return request.session.get("usuario")


def contexto_usuario(request: Request) -> dict:
    """Context processor: expone 'usuario' en todas las plantillas."""
    return {"usuario": usuario_actual(request)}


def requerir_rol(roles_permitidos: list[str]) -> Callable[[Request], dict]:
    """Fábrica de dependencias de FastAPI que exige sesión activa con uno
    de los roles indicados. Sin sesión redirige a /login; con sesión pero
    sin el rol adecuado responde 403."""

    def dependencia(request: Request) -> dict:
        usuario = usuario_actual(request)
        if not usuario:
            raise HTTPException(status_code=303, headers={"Location": "/login"})
        if usuario["rol"] not in roles_permitidos:
            raise HTTPException(status_code=403, detail="No tienes permiso para ver esta página")
        return usuario

    return dependencia
