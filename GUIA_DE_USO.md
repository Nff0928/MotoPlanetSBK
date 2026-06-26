# Guía de uso — MotoPlanetSBK

## ¿Qué es esta app?

Es el sitio web de **MotoPlanetSBK**, un negocio de motos en Colombia. Empezó como una página HTML estática (inspirada en su perfil de Instagram) y se convirtió en una aplicación web completa que:

- Muestra la página principal, la galería y la información del negocio (igual al diseño original).
- Publica los servicios que ofrece el taller (mantenimiento, frenos, personalización, etc.) con descripción, precio y duración.
- Permite que cualquier visitante agende una cita para un servicio, sin necesidad de crear cuenta.
- Da a los **trabajadores del taller** un panel para ver solo las citas que les asignaron y marcarlas como comenzadas/terminadas.
- Da al **administrador** un panel para ver todas las citas, asignarlas a un trabajador y cambiar su estado.
- Refleja esos cambios de estado **en tiempo real** (sin recargar la página) entre el panel del admin y el del trabajador.

## ¿Cómo se construyó?

| Pieza | Tecnología | Para qué |
|---|---|---|
| Backend | **FastAPI** (Python) | Sirve las páginas y la lógica de negocio |
| Plantillas | **Jinja2** | HTML dinámico, reutilizando el header/footer original en todas las páginas |
| Estilos/JS | CSS y JavaScript del HTML original | Se conservó el diseño visual exacto |
| Base de datos | **Supabase** (Postgres) | Guarda servicios, repuestos, citas, contactos y perfiles de usuario |
| Autenticación | **Supabase Auth** | Login del admin y los trabajadores (no hay registro público) |
| Tiempo real | **WebSockets** (nativo de FastAPI) | Avisa a los paneles cuando una cita cambia de estado |
| Despliegue | **Docker + Fly.io** | Para llevar la app a producción |

La autorización (quién puede ver/editar qué) se valida siempre en el backend con Python, no solo escondiendo botones en el HTML: un trabajador que intente tocar una cita que no es suya recibe un error 403, sin importar lo que muestre la pantalla.

## ¿Cómo se usa?

### Como visitante (cliente del taller)
1. Entra a `/servicios`, elige un servicio.
2. En la página del servicio, llena el formulario "Agendar cita" (nombre, correo, teléfono, fecha y hora).
3. La cita queda registrada con estado `pendiente`, esperando que el admin la asigne a un trabajador.

### Como administrador
1. Entra a `/login` con tu cuenta de admin.
2. En `/admin/citas` ves todas las citas. Para cada una puedes:
   - Asignar un trabajador (el estado pasa a `asignada`).
   - Cambiar el estado manualmente (`pendiente`, `asignada`, `comenzada`, `terminada`, `cancelada`).
3. Cualquier cambio que haga un trabajador en sus citas también lo ves reflejado al instante aquí.

### Como trabajador (mecánico)
1. Entra a `/login` con tu cuenta de trabajador.
2. En `/trabajador/citas` ves **solo** las citas que el admin te asignó.
3. Cuando empiezas a atender una cita, das clic en **"Comenzar"**.
4. Cuando terminas, das clic en **"Terminar"**.
5. No puedes ver ni modificar citas de otros trabajadores.

### Credenciales de acceso

Las credenciales reales del admin y del trabajador de prueba están en **`CREDENCIALES.md`** (no se sube a git, solo existe en tu computador). Si no lo encuentras o quieres crear más cuentas, usa:

```powershell
.venv\Scripts\Activate.ps1
python scripts\crear_usuario_staff.py correo@ejemplo.com "ContraseñaSegura" "Nombre Apellido" admin
python scripts\crear_usuario_staff.py correo@ejemplo.com "ContraseñaSegura" "Nombre Apellido" trabajador
```

## Cómo correr el proyecto

Ver `README.md` para la guía técnica completa (configuración de Supabase, variables de entorno, Docker y despliegue en Fly.io). En resumen:

```powershell
cd c:\Users\nicol\Desktop\autodidacta\Motoplanet
.venv\Scripts\Activate.ps1
uvicorn app.main:app --reload
```

Y abre [http://localhost:8000](http://localhost:8000).
