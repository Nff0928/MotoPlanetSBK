"""Modelos Pydantic para servicios, repuestos, citas y mensajes de contacto."""
from datetime import date, datetime, time
from typing import Literal, Optional
from uuid import UUID

from pydantic import BaseModel, EmailStr, Field

RolUsuario = Literal["admin", "trabajador"]
EstadoCita = Literal["pendiente", "asignada", "comenzada", "terminada", "cancelada"]


class Servicio(BaseModel):
    """Representa una fila de la tabla 'servicios' en Supabase."""

    id: Optional[UUID] = None
    nombre: str
    slug: Optional[str] = None
    descripcion: Optional[str] = None
    precio_desde: Optional[float] = None
    duracion_minutos: Optional[int] = None
    categoria: str
    imagen_url: Optional[str] = None
    activo: bool = True
    created_at: Optional[datetime] = None


class Repuesto(BaseModel):
    """Representa una fila de la tabla 'repuestos' en Supabase."""

    id: Optional[UUID] = None
    nombre: str
    descripcion: Optional[str] = None
    precio: Optional[float] = None
    stock: int = 0
    imagen_url: Optional[str] = None
    marca: Optional[str] = None
    activo: bool = True
    created_at: Optional[datetime] = None


class ContactoForm(BaseModel):
    """Datos validados del formulario de contacto antes de guardarlos en Supabase."""

    nombre: str = Field(min_length=2, max_length=120)
    email: EmailStr
    telefono: Optional[str] = None
    mensaje: str = Field(min_length=5)
    servicio_interes: Optional[str] = None


class Perfil(BaseModel):
    """Representa una fila de la tabla 'perfiles' (rol de un usuario de Supabase Auth)."""

    id: UUID
    nombre: str
    rol: RolUsuario
    created_at: Optional[datetime] = None


class CitaForm(BaseModel):
    """Datos validados del formulario público para agendar una cita."""

    cliente_nombre: str = Field(min_length=2, max_length=120)
    cliente_email: EmailStr
    cliente_telefono: Optional[str] = None
    fecha: date
    hora: time
    notas: Optional[str] = None


class Cita(BaseModel):
    """Representa una fila de la tabla 'citas' en Supabase."""

    id: Optional[UUID] = None
    servicio_id: UUID
    trabajador_id: Optional[UUID] = None
    cliente_nombre: str
    cliente_email: str
    cliente_telefono: Optional[str] = None
    fecha: date
    hora: time
    estado: EstadoCita = "pendiente"
    notas: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
