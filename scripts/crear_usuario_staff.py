"""Crea un usuario admin o trabajador: cuenta en Supabase Auth + fila en 'perfiles'.

Uso:
    python scripts/crear_usuario_staff.py correo@ejemplo.com contraseñaSegura "Nombre Apellido" admin
    python scripts/crear_usuario_staff.py mecanico@ejemplo.com otraClave123 "Juan Mecánico" trabajador

Requiere SUPABASE_URL y SUPABASE_SERVICE_KEY definidos en el archivo .env
(la service_role key, no la anon key — la encuentras en Supabase:
Project Settings → API → service_role).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.database import get_supabase_admin  # noqa: E402


def crear_usuario(email: str, password: str, nombre: str, rol: str) -> None:
    if rol not in ("admin", "trabajador"):
        raise ValueError("El rol debe ser 'admin' o 'trabajador'")

    admin = get_supabase_admin()
    resultado = admin.auth.admin.create_user(
        {"email": email, "password": password, "email_confirm": True}
    )
    usuario_id = resultado.user.id
    admin.table("perfiles").insert({"id": usuario_id, "nombre": nombre, "rol": rol}).execute()
    print(f"Usuario creado: {email} (rol: {rol}, id: {usuario_id})")


if __name__ == "__main__":
    if len(sys.argv) != 5:
        print('Uso: python scripts/crear_usuario_staff.py <email> <password> "<nombre>" <admin|trabajador>')
        sys.exit(1)
    crear_usuario(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])
