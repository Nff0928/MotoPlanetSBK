-- ════════════════════════════════════════════════════════════
-- Esquema de base de datos para MotoPlanetSBK (Supabase / Postgres)
-- Ejecutar en: Supabase Dashboard → SQL Editor
-- ════════════════════════════════════════════════════════════

create extension if not exists pgcrypto;

-- ─── Tabla: servicios ───
create table if not exists servicios (
  id uuid primary key default gen_random_uuid(),
  nombre text not null,
  descripcion text,
  precio_desde numeric,
  categoria text not null,  -- 'mantenimiento', 'repuestos', 'personalizacion'
  imagen_url text,
  activo boolean default true,
  created_at timestamptz default now()
);

-- ─── Tabla: repuestos ───
create table if not exists repuestos (
  id uuid primary key default gen_random_uuid(),
  nombre text not null,
  descripcion text,
  precio numeric,
  stock integer default 0,
  imagen_url text,
  marca text,
  activo boolean default true,
  created_at timestamptz default now()
);

-- ─── Tabla: contactos ───
create table if not exists contactos (
  id uuid primary key default gen_random_uuid(),
  nombre text not null,
  email text not null,
  telefono text,
  mensaje text not null,
  servicio_interes text,
  created_at timestamptz default now()
);

-- ─── Seguridad: Row Level Security ───
alter table servicios enable row level security;
alter table repuestos enable row level security;
alter table contactos enable row level security;

-- Lectura pública de servicios y repuestos activos (usados con la anon key)
create policy "Lectura publica de servicios activos"
  on servicios for select
  using (activo = true);

create policy "Lectura publica de repuestos activos"
  on repuestos for select
  using (activo = true);

-- Cualquiera puede enviar el formulario de contacto (solo inserción)
create policy "Insercion publica de contactos"
  on contactos for insert
  with check (true);
