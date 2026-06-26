"""Instancia compartida de Jinja2Templates.

Se centraliza aquí para que todos los routers usen el mismo entorno y para
inyectar 'usuario' (sesión activa) en el contexto de cada plantilla, usado
por base.html para mostrar el nav de login/logout según el rol.
"""
from fastapi.templating import Jinja2Templates

from app.auth import contexto_usuario

templates = Jinja2Templates(directory="app/templates", context_processors=[contexto_usuario])
