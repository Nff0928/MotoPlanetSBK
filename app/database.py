"""Conexión a Supabase para la aplicación MotoPlanetSBK."""
import os
from functools import lru_cache

from dotenv import load_dotenv
from supabase import create_client, Client

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
SUPABASE_SERVICE_KEY = os.getenv("SUPABASE_SERVICE_KEY")


@lru_cache
def get_supabase() -> Client:
    """Cliente público (anon key).Úsalo para lecturas públicas y para el
    login (auth.sign_in_with_password), que debe hacerse con la anon key."""
    if not SUPABASE_URL or not SUPABASE_KEY:
        raise RuntimeError(
            "Faltan las variables SUPABASE_URL / SUPABASE_KEY. "
            "Defínelas en el archivo .env (ver .env.example)."
        )
    return create_client(SUPABASE_URL, SUPABASE_KEY)


@lru_cache
def get_supabase_admin() -> Client:
    """Cliente con la service role key: omite RLS.

    Solo se usa server-side, nunca se expone al navegador. El backend es
    responsable de validar el rol del usuario (ver app/auth.py) antes de
    ejecutar operaciones privilegiadas con este cliente (gestión de citas,
    perfiles, etc.).
    """
    if not SUPABASE_URL or not SUPABASE_SERVICE_KEY:
        raise RuntimeError(
            "Falta la variable SUPABASE_SERVICE_KEY. "
            "Defínela en el archivo .env (ver .env.example). "
            "La encuentras en Supabase: Project Settings → API → service_role."
        )
    return create_client(SUPABASE_URL, SUPABASE_SERVICE_KEY)
