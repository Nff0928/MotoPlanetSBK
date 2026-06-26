"""Aplicación principal de MotoPlanetSBK construida con FastAPI."""
import os

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware

from app.routers import auth, citas, contacto, servicios
from app.templating import templates

app = FastAPI(title="MotoPlanetSBK")

app.add_middleware(
    SessionMiddleware,
    secret_key=os.getenv("SECRET_KEY", "dev-secret-key"),
    same_site="lax",
)

app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(servicios.router)
app.include_router(contacto.router)
app.include_router(auth.router)
app.include_router(citas.router)


@app.get("/", response_class=HTMLResponse)
def inicio(request: Request):
    """Sirve la página principal migrada del HTML original."""
    return templates.TemplateResponse(request, "index.html")


@app.exception_handler(404)
async def pagina_no_encontrada(request: Request, exc):
    """Página 404 personalizada manteniendo el diseño del sitio."""
    return templates.TemplateResponse(request, "404.html", status_code=404)


@app.exception_handler(403)
async def acceso_denegado(request: Request, exc):
    """Página 403 personalizada para usuarios sin el rol requerido."""
    return templates.TemplateResponse(request, "acceso_denegado.html", status_code=403)
