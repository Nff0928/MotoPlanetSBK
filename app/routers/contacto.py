"""Ruta de contacto: muestra el formulario y guarda los mensajes en Supabase."""
from fastapi import APIRouter, Form, Request
from pydantic import ValidationError

from app.database import get_supabase
from app.models import ContactoForm
from app.templating import templates

router = APIRouter()


@router.get("/contacto")
def mostrar_formulario(request: Request):
    """Renderiza el formulario de contacto."""
    return templates.TemplateResponse(request, "contacto.html")


@router.post("/contacto")
def enviar_formulario(
    request: Request,
    nombre: str = Form(...),
    email: str = Form(...),
    telefono: str = Form(""),
    mensaje: str = Form(...),
    servicio_interes: str = Form(""),
):
    """Valida el formulario y guarda el mensaje en la tabla 'contactos' de Supabase."""
    enviado = False
    errores = None
    try:
        datos = ContactoForm(
            nombre=nombre,
            email=email,
            telefono=telefono or None,
            mensaje=mensaje,
            servicio_interes=servicio_interes or None,
        )
        cliente = get_supabase()
        cliente.table("contactos").insert(datos.model_dump(exclude_none=True)).execute()
        enviado = True
    except ValidationError as exc:
        errores = exc.errors()

    return templates.TemplateResponse(
        request,
        "contacto.html",
        {"enviado": enviado, "errores": errores},
    )
