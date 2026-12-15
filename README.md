# Inventario BD

Aplicación web hecha con **Django** para gestionar un inventario de repuestos
automotrices. Los datos se guardan en **TiDB Cloud** (base de datos en la nube)
y la interfaz incluye CRUD completo, administrador de Django y inicio de sesión.

---

## Cómo ejecutar el proyecto

```bash
# 1. Crear y activar el entorno virtual (si no existe)
python -m venv venv
venv\Scripts\activate        # Windows

# 2. Instalar dependencias (Django, django-tidb, PyMySQL, mysqlclient)
pip install -r requirements.txt

# 3. Crear el archivo de credenciales local (NO se sube a Git)
copy .env.example .env
#    → editar .env con tus credenciales reales de TiDB Cloud

# 4. Aplicar las tablas en TiDB Cloud
python manage.py migrate

# 5. Cargar los datos de ejemplo (11 datos + 6 productos)
python manage.py loaddata datos.json

# 6. Levantar el servidor
python manage.py runserver
```

Luego abre <http://127.0.0.1:8000/>.

**Usuario para probar login y administrador:**

| Usuario | Contraseña |
|---|---|
| `admin` | `Inventario2026!` |

> Se recomienda cambiar la contraseña desde `/admin/` antes de entregar.

---

## Base de datos en TiDB Cloud

**Credenciales:** el usuario y la contraseña de TiDB **no están en el código**.
Viven en el archivo local `.env` (ignorado por `.gitignore`), que `settings.py`
carga automáticamente al arrancar:

```env
TIDB_USER=tu_usuario
TIDB_PASSWORD=tu_contraseña
```

Si el archivo falta o está incompleto, el proyecto no arranca y muestra un
error indicando que copies `.env.example` a `.env`.

El bloque `DATABASES` de `config/settings.py` se conecta a TiDB Cloud:

- **Engine:** `django_tidb`
- **Puerto:** `4000`
- **TLS:** contexto SSL verificado (`ssl.create_default_context()`), equivalente
  a `ssl_mode = REQUIRED`, porque PyMySQL no entiende la clave `ssl_mode`.
- **Base de datos propia:** `InventarioBD`

Las tablas se crean con `makemigrations` y `migrate`. Migraciones aplicadas:

- `0001_initial.py` — crea la tabla `dato`
- `0002_dato_stock.py` — agrega el campo `stock`
- `0003_producto_dato_activo_dato_fecha_ingreso.py` — crea la tabla `producto`
  y agrega `fecha_ingreso` y `activo` a `dato`

### Captura de TiDB Cloud (SQL Editor)

> **Pendiente:** pega aquí una captura de pantalla del SQL Editor de TiDB Cloud
> donde se vean las tablas `InventarioBD_dato` y `InventarioBD_producto`
> (o sus datos). Guárdala, por ejemplo, en `docs/tidb-sql-editor.png`
> y reemplaza el texto de abajo por la imagen.

```markdown
![Tablas en TiDB Cloud](docs/tidb-sql-editor.png)
```

---

## Tablas propias

| Modelo | Tabla | Campos |
|---|---|---|
| `Dato` (principal) | `InventarioBD_dato` | `nombre` (texto), `valor` (número), `stock` (número), `fecha_ingreso` (fecha), `activo` (verdadero/falso) |
| `Producto` | `InventarioBD_producto` | `nombre` (texto), `categoria` (texto), `precio` (número decimal), `disponible` (verdadero/falso), `fecha_registro` (fecha) |

Los dos modelos tienen más de 4 campos, de tipos distintos (texto, números,
fecha y booleano). Los datos de ejemplo están en `datos.json`
(11 filas en la tabla principal y 6 en la segunda).

---

## Administrador de Django

- El menú de `base.html` tiene el botón **«Ir al administrador»** que lleva a
  `/admin/` y está visible en todas las páginas.
- Ambos modelos (`Dato` y `Producto`) están registrados en `admin.py` con
  listados, filtros y búsqueda.

## CRUD con páginas propias

Sobre la tabla principal (`Dato`), cuatro vistas propias:

| Acción | Vista | URL | Template |
|---|---|---|---|
| Listar | `lista` | `/` | `lista.html` |
| Crear | `crear` | `/crear/` | `crear.html` |
| Editar | `editar` | `/editar/<id>/` | `editar.html` |
| Eliminar | `eliminar` | `/eliminar/<id>/` | `eliminar.html` |

- Todos los formularios usan `method="post"` y `{% csrf_token %}`.
- Después de guardar o eliminar, la vista hace `redirect("lista")`.
- `eliminar.html` pide confirmación antes de borrar.

## Sesiones y seguridad

- `LoginView` y `LogoutView` en `config/urls.py`, con `login.html`
  (`/login/` y `/logout/`). `LOGIN_URL = "login"` en settings.
- **Las cuatro vistas CRUD** (`lista`, `crear`, `editar` y `eliminar`)
  tienen `@login_required`: sin iniciar sesión, `/` redirige a
  `/login/?next=/` y los datos no se pueden ver.
- Las credenciales de la base de datos están fuera del código (ver `.env`).
- `base.html` muestra si hay sesión iniciada con
  `{% if user.is_authenticated %}` (usuario + botón de cerrar sesión, o
  botón de iniciar sesión).
- La vista `lista` guarda y muestra un dato propio con `request.session`:
  cuántas veces has visitado la página y la fecha/hora de la última visita.

## Front end

Todas las páginas usan el molde `base.html`, con CSS propio diseñado en
**modo oscuro** (tema solicitado explícitamente):

- **Tipografía:** Inter para la interfaz + JetBrains Mono para IDs, precios
  y stock (`font-variant-numeric: tabular-nums`, alineados a la derecha).
- **Paleta:** neutros oscuros propios (no invertidos), bordes *hairline*,
  acento azul `#2563eb` reservado a elementos interactivos y colores
  semánticos (verde/ámbar/rojo) solo para estados.
- **Fondo:** imagen suave de una bodega de vehículos con inventario
  (estática local en `InventarioBD/static/InventarioBD/fondo-bodega.jpg`,
  con capa de degradado encima para que el texto siga siendo legible).
- **Sistema de botones** (inspirado en GoodUI), con clases combinables:
  - *Variantes:* `solid`, `soft`, `outline`, `dashed`, `ghost`, `link`,
    `gradient`, `neo`, `pushable`
  - *Tonos:* `primary`, `neutral`, `success`, `warning`, `danger`, `info`
  - *Animaciones:* `lift`, `shimmer`, `shine`, `ripple`, `pulse`, `arrow`
  - *Extras:* tamaños `sm`/`lg`, forma `pill`, sombras `shadow-sm`/`glow`
    y estado de carga `is-loading` (spinner mientras se envía el formulario)
- Responsive para escritorio y móvil.
