-- ════════════════════════════════════════════════════════════
-- Roles (admin / trabajador) y sistema de citas para MotoPlanetSBK
-- Ejecutar después de 01_schema.sql y 02_seed.sql
-- ════════════════════════════════════════════════════════════

-- ─── Columnas nuevas en servicios (para la página informativa y de agenda) ───
alter table servicios add column if not exists slug text unique;
alter table servicios add column if not exists duracion_minutos integer default 60;

-- ─── Tabla: perfiles (rol de cada usuario de Supabase Auth) ───
-- Los usuarios (admin/trabajador) se crean en Supabase Auth (Dashboard o
-- scripts/crear_admin.py) y luego se les asigna un rol aquí, usando el mismo id.
create table if not exists perfiles (
  id uuid primary key references auth.users(id) on delete cascade,
  nombre text not null,
  rol text not null check (rol in ('admin', 'trabajador')),
  created_at timestamptz default now()
);

-- Función auxiliar (security definer) para evitar recursión en las políticas RLS
create or replace function is_admin()
returns boolean
language sql
security definer
set search_path = public
as $$
  select exists (
    select 1 from perfiles where id = auth.uid() and rol = 'admin'
  );
$$;

alter table perfiles enable row level security;

create policy "Un usuario ve su propio perfil"
  on perfiles for select
  using (id = auth.uid());

create policy "Los admins ven todos los perfiles"
  on perfiles for select
  using (is_admin());

create policy "Los admins gestionan los perfiles"
  on perfiles for all
  using (is_admin())
  with check (is_admin());

-- ─── Tabla: citas ───
create table if not exists citas (
  id uuid primary key default gen_random_uuid(),
  servicio_id uuid not null references servicios(id),
  trabajador_id uuid references perfiles(id),
  cliente_nombre text not null,
  cliente_email text not null,
  cliente_telefono text,
  fecha date not null,
  hora time not null,
  estado text not null default 'pendiente'
    check (estado in ('pendiente', 'asignada', 'comenzada', 'terminada', 'cancelada')),
  notas text,
  created_at timestamptz default now(),
  updated_at timestamptz default now()
);

create index if not exists citas_trabajador_idx on citas (trabajador_id);
create index if not exists citas_fecha_idx on citas (fecha, hora);

alter table citas enable row level security;

-- Cualquiera puede agendar una cita (formulario público de cada servicio)
create policy "Insercion publica de citas"
  on citas for insert
  with check (true);

-- Los admins pueden ver y modificar todas las citas
create policy "Admins gestionan todas las citas"
  on citas for all
  using (is_admin())
  with check (is_admin());

-- Los trabajadores solo ven y actualizan las citas que tienen asignadas
create policy "Trabajadores ven sus citas asignadas"
  on citas for select
  using (trabajador_id = auth.uid());

create policy "Trabajadores actualizan sus citas asignadas"
  on citas for update
  using (trabajador_id = auth.uid())
  with check (trabajador_id = auth.uid());

-- ─── Trigger: actualizar updated_at automáticamente ───
create or replace function actualizar_updated_at()
returns trigger
language plpgsql
as $$
begin
  new.updated_at = now();
  return new;
end;
$$;

drop trigger if exists citas_set_updated_at on citas;
create trigger citas_set_updated_at
  before update on citas
  for each row
  execute function actualizar_updated_at();
