"""Rutas de servicios, mantenimiento, repuestos y personalización."""
from typing import Optional

from fastapi import APIRouter, Request

from app.database import get_supabase
from app.templating import templates

router = APIRouter()


def _obtener_servicios(categoria: Optional[str] = None) -> list[dict]:
    """Consulta la tabla servicios en Supabase, opcionalmente filtrada por categoría."""
    cliente = get_supabase()
    consulta = cliente.table("servicios").select("*").eq("activo", True)
    if categoria:
        consulta = consulta.eq("categoria", categoria)
    respuesta = consulta.order("created_at", desc=True).execute()
    return respuesta.data or []


@router.get("/servicios")
def listar_servicios(request: Request):
    """Página resumen con tarjetas de todos los servicios disponibles."""
    servicios = _obtener_servicios()
    return templates.TemplateResponse(
        request, "servicios.html", {"servicios": servicios}
    )


@router.get("/mantenimiento")
def listar_mantenimiento(request: Request):
    """Servicios de mantenimiento preventivo y correctivo de motos."""
    servicios = _obtener_servicios("mantenimiento")
    return templates.TemplateResponse(
        request, "mantenimiento.html", {"servicios": servicios}
    )


@router.get("/personalizacion")
def listar_personalizacion(request: Request):
    """Servicios de personalización estética y mecánica."""
    servicios = _obtener_servicios("personalizacion")
    return templates.TemplateResponse(
        request, "personalizacion.html", {"servicios": servicios}
    )


@router.get("/repuestos")
def listar_repuestos(request: Request):
    """Catálogo completo de repuestos y accesorios disponibles."""
    cliente = get_supabase()
    respuesta = (
        cliente.table("repuestos")
        .select("*")
        .eq("activo", True)
        .order("created_at", desc=True)
        .execute()
    )
    repuestos = respuesta.data or []
    return templates.TemplateResponse(
        request, "repuestos.html", {"repuestos": repuestos}
    )
