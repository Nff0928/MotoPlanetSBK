<div align="center">

# 🏍️ MotoPlanetSBK

### Sitio web + sistema de agenda de citas para talleres de motos

[![Demo en vivo](https://img.shields.io/badge/demo-en%20vivo-39B54A?style=for-the-badge)](https://moto-web.fly.dev/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Supabase](https://img.shields.io/badge/Supabase-3FCF8E?style=flat-square&logo=supabase&logoColor=white)](https://supabase.com/)
[![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)](https://www.docker.com/)
[![Fly.io](https://img.shields.io/badge/Fly.io-8B5CF6?style=flat-square&logo=flydotio&logoColor=white)](https://fly.io/)

**[🌐 Ver demo en vivo](https://moto-web.fly.dev/)**

</div>

---

## ¿Qué es esto?

MotoPlanetSBK nació como una página de presentación inspirada en una cuenta de Instagram, y se convirtió en una **aplicación web completa** que un taller de motos puede usar todos los días: un sitio público que vende el servicio y agenda citas solo, más un panel interno para que el administrador y los mecánicos organicen el trabajo en tiempo real — sin papel, sin grupos de WhatsApp, sin perder citas.

> 💡 No es una maqueta. Es una app en producción, con base de datos real, login real y actualizaciones en tiempo real entre el panel del admin y el de cada mecánico.

## Por qué le sirve a un taller real

| Problema común en un taller | Cómo lo resuelve esta app |
|---|---|
| Los clientes agendan por WhatsApp y se pierden mensajes | Formulario de agenda disponible 24/7 en cada página de servicio |
| No hay claridad de quién hace qué cita | El admin asigna cada cita a un mecánico específico |
| El admin no sabe en qué va cada trabajo hasta que pregunta | El mecánico marca "Comenzar"/"Terminar" y el admin lo ve **al instante**, sin recargar nada |
| Cada empleado podría ver citas que no le corresponden | Permisos verificados en el backend: un mecánico solo puede ver y tocar sus propias citas |
| Presencia online pobre o inexistente | Sitio profesional, responsive, con la identidad visual del negocio |

## Funcionalidades

**Para el cliente (público, sin necesidad de crear cuenta)**
- 🏠 Página principal con la identidad de marca, galería y métricas del negocio
- 🛠️ Catálogo de servicios con descripción, precio y duración estimada
- 📅 Agenda de citas en línea, servicio por servicio
- 📞 Formulario de contacto y enlaces a redes sociales

**Para el administrador**
- 🔑 Login seguro (Supabase Auth)
- 📋 Panel con todas las citas agendadas
- 👷 Asignación de cada cita a un mecánico
- ⚙️ Control total del estado de cualquier cita (pendiente, asignada, comenzada, terminada, cancelada)

**Para cada mecánico**
- 👀 Ve únicamente las citas que el admin le asignó
- ▶️ Marca "Comenzar" y "Terminar" con un clic
- ⚡ Cambios reflejados en tiempo real (WebSocket) en el panel del admin, sin recargar

## Capturas

> 📸 *Agrega aquí capturas de pantalla del sitio (home, catálogo de servicios, panel admin y panel de mecánico) antes de presentarlo a un cliente.*

## Stack técnico

| Capa | Tecnología | Por qué |
|---|---|---|
| Backend | **FastAPI** (Python) | Rápido de desarrollar, tipado, documentación automática |
| Plantillas | **Jinja2** | HTML dinámico reutilizando el diseño original sin frameworks pesados |
| Base de datos | **Supabase** (Postgres) | Base de datos real, gestionada, con seguridad a nivel de fila (RLS) |
| Autenticación | **Supabase Auth** | Login de staff sin manejar contraseñas a mano |
| Tiempo real | **WebSockets** (FastAPI nativo) | Estado de citas sincronizado entre paneles sin recargar |
| Contenedor | **Docker** (multi-stage, usuario no-root) | Imagen liviana y reproducible para cualquier proveedor |
| Despliegue | **Fly.io** | Hosting económico con HTTPS y auto-scaling básico incluidos |

## Seguridad, en corto

- Toda autorización (quién puede ver o editar qué) se valida **en el backend**, no solo ocultando botones en el HTML.
- Row Level Security (RLS) activado en Supabase como defensa adicional, además de la lógica de permisos en Python.
- Las claves sensibles (`service_role key`, `SECRET_KEY`) viven solo en variables de entorno / secrets de Fly — nunca en el código ni en el navegador.
- No hay registro público de staff: las cuentas de admin/mecánico se crean a propósito, desde un script controlado.

## Demo en vivo

🌐 **https://moto-web.fly.dev/**

| Página | Ruta |
|---|---|
| Inicio | `/` |
| Catálogo de servicios | `/servicios` |
| Detalle + agenda de un servicio | `/servicios/cambio-de-aceite` |
| Login de staff | `/login` |

---

## Guía técnica de instalación

<details>
<summary><strong>Estructura del proyecto</strong></summary>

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
│   └── img/motoplanetsbk/     # Imágenes del negocio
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

</details>

<details>
<summary><strong>1. Configurar Supabase</strong></summary>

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

</details>

<details>
<summary><strong>2. Configurar variables de entorno</strong></summary>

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

</details>

<details>
<summary><strong>3. Crear el primer admin y trabajadores</strong></summary>

No hay registro público — el staff se crea desde la terminal con `service_role key`:

```bash
.venv\Scripts\activate
python scripts/crear_usuario_staff.py admin@motoplanetsbk.com "ClaveSegura123" "Nombre Admin" admin
python scripts/crear_usuario_staff.py mecanico@motoplanetsbk.com "OtraClave456" "Juan Mecánico" trabajador
```

Esto crea el usuario en Supabase Auth y su fila correspondiente en la tabla `perfiles` con el rol indicado.

</details>

<details>
<summary><strong>4. Correr en local</strong></summary>

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Abre [http://localhost:8000](http://localhost:8000).

| Ruta | Descripción | Acceso |
|---|---|---|
| `/` | Página principal | Público |
| `/servicios` | Resumen de servicios, enlaza al detalle de cada uno | Público |
| `/servicios/{slug}` | Detalle del servicio + formulario para agendar cita | Público |
| `/mantenimiento` `/repuestos` `/personalizacion` | Catálogos por categoría | Público |
| `/contacto` | Formulario de contacto general (GET/POST) | Público |
| `/login` | Inicio de sesión del staff | Público |
| `/admin/citas` | Asigna trabajador y cambia el estado de cualquier cita | Admin |
| `/trabajador/citas` | Ve sus citas asignadas y marca "Comenzar"/"Terminar" | Trabajador |
| `/ws/citas` | WebSocket: difunde cambios de estado en tiempo real | Admin/Trabajador autenticados |

</details>

<details>
<summary><strong>5. Cómo funciona la agenda de citas</strong></summary>

1. Un visitante entra a `/servicios/{slug}` y llena el formulario → se crea una cita con estado `pendiente` (sin trabajador asignado).
2. El **admin**, desde `/admin/citas`, asigna un trabajador (la cita pasa a `asignada`) y puede cambiar el estado manualmente en cualquier momento (incluido `cancelada`).
3. El **trabajador**, desde `/trabajador/citas`, solo ve las citas que tiene asignadas y puede marcarlas como `comenzada` y luego `terminada`. No puede ver ni tocar las citas de otros.
4. Cada cambio de estado se difunde por el WebSocket `/ws/citas`: el panel del admin y el del trabajador correspondiente actualizan el badge de estado al instante, sin recargar la página.

La autorización de cada acción se valida en el backend (no solo en la UI): el admin usa la `service_role key` con verificación de rol en Python, y los trabajadores solo pueden actualizar citas donde `trabajador_id` coincide con su propio id de sesión.

</details>

<details>
<summary><strong>6. Construir la imagen Docker</strong></summary>

```bash
docker build -t moto-web .
docker run -p 8000:8000 --env-file .env moto-web
```

</details>

<details>
<summary><strong>7. Desplegar en Fly.io</strong></summary>

```bash
# 1. Instalar flyctl
# Windows (PowerShell):
iwr https://fly.io/install.ps1 -useb | iex

# 2. Iniciar sesión
fly auth login

# 3. Crear la app (usa el fly.toml ya incluido)
fly apps create moto-web

# 4. Configurar las variables sensibles como secrets (no se escriben en fly.toml)
fly secrets set SUPABASE_URL=https://tu-proyecto.supabase.co SUPABASE_KEY=tu-anon-key SUPABASE_SERVICE_KEY=tu-service-role-key SECRET_KEY=tu-clave-secreta

# 5. Desplegar
fly deploy

# (Opcional) Escalar a un máximo de 2 máquinas para auto-scaling básico
fly scale count 2 --max-per-region=2
```

</details>

## Notas de implementación

- El diseño visual original se conservó sin cambios; solo se migró a plantillas Jinja2 (`base.html` con header/footer compartido + bloques `{% block content %}`).
- La conexión a datos usa exclusivamente `supabase-py` (sin SQLAlchemy). El backend usa dos clientes: uno con la `anon key` (lecturas públicas y login) y otro con la `service_role key` (operaciones de staff, que el propio backend autoriza por rol).
- El login de staff usa Supabase Auth; la sesión se guarda en una cookie firmada (`SessionMiddleware` + `SECRET_KEY`), no se reexpone ningún token de Supabase al navegador.
- Las páginas públicas que consultan Supabase muestran un mensaje en vez de fallar si las tablas están vacías.

## Posibles próximos pasos

- Notificaciones por correo al cliente cuando su moto queda lista.
- Recordatorios automáticos de citas por WhatsApp/SMS.
- Historial de servicios por cliente/moto.
- Reportes de ingresos y productividad por mecánico.

---

<div align="center">

Hecho con FastAPI, Supabase y mucho ☕ — listo para producción.

</div>
