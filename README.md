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

# 3. Aplicar las tablas en TiDB Cloud
python manage.py migrate

# 4. Cargar los datos de ejemplo (11 datos + 6 productos)
python manage.py loaddata datos.json

# 5. Levantar el servidor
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
- Las vistas `crear`, `editar` y `eliminar` tienen `@login_required`.
- `base.html` muestra si hay sesión iniciada con
  `{% if user.is_authenticated %}` (usuario + botón de cerrar sesión, o
  botón de iniciar sesión).
- La vista `lista` guarda y muestra un dato propio con `request.session`:
  cuántas veces has visitado la página y la fecha/hora de la última visita.

## Front end

Todas las páginas usan el molde `base.html`, con CSS propio (colores,
tarjetas, tablas con estilo y botones) para que la interfaz se vea ordenada y
profesional en escritorio y móvil.

---

## Uso de IA

Todo el desarrollo contó con apoyo de un agente de IA (MiMo, corriendo en
OpenCode). Los prompts principales fueron:

1. **Prompt de revisión:**
   > «Revisa si falta algo de las condiciones obligatorias de este proyecto.»

   La IA devolvió un checklist con el estado de cada condición.

   - **Se aceptó:** el diagnóstico completo (faltaba el segundo modelo, los
     campos de fecha/booleano, el botón de admin, todo lo de sesiones y
     login, y el README).
   - **Se corrigió de su propuesta:** la IA marcó la condición de TiDB como
     incompleta solo por la captura; en realidad la configuración estaba bien,
     así que solo faltaba la evidencia en el README.
   - **Se descartó:** nada; el checklist resultó acertado.

2. **Prompt de implementación:**
   > «Agregar lo que falta.»

   La IA creó el modelo `Producto`, agregó `fecha_ingreso` y `activo` a
   `Dato`, generó la migración `0003` y la aplicó en TiDB, recargó
   `datos.json`, agregó `LoginView`/`LogoutView`, `login.html`,
   `@login_required`, el uso de `request.session`, el botón de
   «Ir al administrador», el registro de modelos en `admin.py`, el CSS de
   `base.html` y este README.

   - **Se aceptó:** todo lo anterior, probado con `manage.py check`,
     `migrate` y `loaddata datos.json` (17 objetos cargados).
   - **Se corrigió:** se eliminó un campo duplicado `stock` que tenía
     `editar.html`, y las vistas pasaron de `Dato.objects.get()` a
     `get_object_or_404()`.
   - **Se descartó:** la IA propuso en un momento dejar la captura de TiDB
     como texto pendiente; se mantuvo así a propósito para pegar la imagen
     real del SQL Editor antes de entregar.

3. **Prompt de usuario sobre credenciales:**
   > «Crear usuario `admin` (Recomendado)»

   Se creó el superusuario `admin` para poder probar login y administrador.
