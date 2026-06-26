# MotoPlanetSBK — Sitio web full-stack

Sitio web del negocio de motos **MotoPlanetSBK**, migrado desde HTML estático a una aplicación **FastAPI + Jinja2** con base de datos en **Supabase**, agenda de citas con roles (admin / trabajador) y actualizaciones en tiempo real por WebSocket, lista para desplegar en **Fly.io**.

## Estructura del proyecto

```
Motoplanet/
├── app/
│   ├── main.py               # App FastAPI, middleware de sesión, routers
│   ├── database.py           # Clientes Supabase (anon + service role)
│   ├── auth.py                # Sesión, login/logout, control de acceso por rol
│   ├── models.py              # Modelos Pydantic
│   ├── templating.py          # Instancia compartida de Jinja2Templates
│   ├── websocket_manager.py   # Difusión en tiempo real de cambios de citas
│   ├── routers/
│   │   ├── servicios.py      # /servicios, /mantenimiento, /repuestos, /personalizacion
│   │   ├── contacto.py       # /contacto (GET y POST)
│   │   ├── auth.py            # /login, /logout
│   │   └── citas.py           # /servicios/{slug}, agenda, dashboards admin/trabajador, /ws/citas
│   └── templates/             # Plantillas Jinja2 (base, index, admin/, trabajador/, etc.)
├── static/
│   ├── css/style.css          # Estilos originales + tablas/badges de citas
│   ├── js/main.js             # Scripts originales (nav, reveal, contador)
│   └── img/motoplanetsbk/     # Coloca aquí las imágenes reales del Instagram
├── scripts/
│   └── crear_usuario_staff.py # Crea cuentas de admin/trabajador (Supabase Auth + perfiles)
├── sql/
│   ├── 01_schema.sql           # Tablas servicios/repuestos/contactos + RLS
│   ├── 02_seed.sql             # Datos de ejemplo (repuestos, contactos)
│   ├── 03_roles_citas.sql      # Tablas perfiles/citas, función is_admin(), RLS
│   └── 04_seed_servicios_detalle.sql  # Servicios reales agendables (con slug y descripción)
├── .env.example
├── requirements.txt
├── Dockerfile
├── fly.toml
└── README.md
```

## 1. Configurar Supabase

1. Crea un proyecto en [supabase.com](https://supabase.com).
2. Ve a **SQL Editor** y ejecuta, en este orden exacto:
   - `sql/01_schema.sql`
   - `sql/02_seed.sql`
   - `sql/03_roles_citas.sql`
   - `sql/04_seed_servicios_detalle.sql`
3. Ve a **Authentication → Providers** y confirma que "Email" esté habilitado (es el método de login del staff).
4. Copia desde *Project Settings → API*:
   - **URL** del proyecto
   - **anon key**
   - **service_role key** (¡secreta! nunca se expone al navegador)

## 2. Configurar variables de entorno

```bash
cp .env.example .env
```

```env
SUPABASE_URL=https://tu-proyecto.supabase.co
SUPABASE_KEY=tu-anon-key
SUPABASE_SERVICE_KEY=tu-service-role-key
APP_ENV=development
SECRET_KEY=cambia-esto-por-una-clave-segura
```

⚠️ **Nunca subas `.env` a git** — ya está excluido en `.gitignore`. `SECRET_KEY` firma la cookie de sesión: usa una clave larga y aleatoria en producción.

## 3. Crear el primer admin y trabajadores

No hay registro público — el staff se crea desde la terminal con `service_role key`:

```bash
.venv\Scripts\activate
python scripts/crear_usuario_staff.py admin@motoplanetsbk.com "ClaveSegura123" "Nombre Admin" admin
python scripts/crear_usuario_staff.py mecanico@motoplanetsbk.com "OtraClave456" "Juan Mecánico" trabajador
```

Esto crea el usuario en Supabase Auth y su fila correspondiente en la tabla `perfiles` con el rol indicado.

## 4. Correr en local

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Abre [http://localhost:8000](http://localhost:8000).

Rutas disponibles:

| Ruta                  | Descripción                                          | Acceso |
|------------------------|-------------------------------------------------------|--------|
| `/`                    | Página principal (idéntica al HTML original)          | Público |
| `/servicios`           | Resumen de servicios, enlaza al detalle de cada uno   | Público |
| `/servicios/{slug}`    | Detalle del servicio + formulario para agendar cita   | Público |
| `/mantenimiento` `/repuestos` `/personalizacion` | Catálogos por categoría        | Público |
| `/contacto`            | Formulario de contacto general (GET/POST)              | Público |
| `/login`               | Inicio de sesión del staff                             | Público |
| `/admin/citas`         | Asigna trabajador y cambia el estado de cualquier cita | Admin |
| `/trabajador/citas`    | Ve sus citas asignadas y marca "Comenzar"/"Terminar"   | Trabajador |
| `/ws/citas`            | WebSocket: difunde cambios de estado en tiempo real    | Admin/Trabajador autenticados |

## 5. Cómo funciona la agenda de citas

1. Un visitante entra a `/servicios/{slug}` y llena el formulario → se crea una cita con estado `pendiente` (sin trabajador asignado).
2. El **admin**, desde `/admin/citas`, asigna un trabajador (la cita pasa a `asignada`) y puede cambiar el estado manualmente en cualquier momento (incluido `cancelada`).
3. El **trabajador**, desde `/trabajador/citas`, solo ve las citas que tiene asignadas y puede marcarlas como `comenzada` y luego `terminada`. No puede ver ni tocar las citas de otros.
4. Cada cambio de estado se difunde por el WebSocket `/ws/citas`: el panel del admin y el del trabajador correspondiente actualizan el badge de estado al instante, sin recargar la página.

La autorización de cada acción se valida en el backend (no solo en la UI): el admin usa la `service_role key` con verificación de rol en Python, y los trabajadores solo pueden actualizar citas donde `trabajador_id` coincide con su propio id de sesión.

## 6. Imágenes

El HTML original referenciaba imágenes en `assets/motoplanetsbk/`. En esta versión deben colocarse en:

```
static/img/motoplanetsbk/profile.jpg
static/img/motoplanetsbk/post-1.jpg ... post-8.jpg
```

## 7. Construir la imagen Docker

```bash
docker build -t moto-web .
docker run -p 8000:8000 --env-file .env moto-web
```

## 8. Desplegar en Fly.io

```bash
# 1. Instalar flyctl
# Windows (PowerShell):
iwr https://fly.io/install.ps1 -useb | iex

# 2. Iniciar sesión
fly auth login

# 3. Inicializar la app (usa el fly.toml ya incluido, sin desplegar todavía)
fly launch --no-deploy

# 4. Configurar las variables sensibles como secrets (no se escriben en fly.toml)
fly secrets set SUPABASE_URL=https://tu-proyecto.supabase.co SUPABASE_KEY=tu-anon-key SUPABASE_SERVICE_KEY=tu-service-role-key SECRET_KEY=tu-clave-secreta

# 5. Desplegar
fly deploy

# (Opcional) Escalar a un máximo de 2 máquinas para auto-scaling básico
fly scale count 2 --max-per-region=2
```

## Notas

- El diseño visual original se conservó sin cambios; solo se migró a plantillas Jinja2 (`base.html` con header/footer compartido + bloques `{% block content %}`).
- La conexión a datos usa exclusivamente `supabase-py` (sin SQLAlchemy). El backend usa dos clientes: uno con la `anon key` (lecturas públicas y login) y otro con la `service_role key` (operaciones de staff, que el propio backend autoriza por rol).
- El login de staff usa Supabase Auth; la sesión se guarda en una cookie firmada (`SessionMiddleware` + `SECRET_KEY`), no se reexpone ningún token de Supabase al navegador.
- Las páginas públicas que consultan Supabase muestran un mensaje en vez de fallar si las tablas están vacías.
