# Inventario BD

Aplicación Django con una página que muestra una tabla y una API REST
(Django REST framework) que devuelve esos datos en JSON y permite crear,
editar y eliminar registros, **solo con el usuario administrador**.

## La aplicación

Tema: **inventario de repuestos de automóvil**.

La tabla está en el modelo `Dato` (`InventarioBD/models.py`) y está registrada
en el admin (`InventarioBD/admin.py`). Tiene tres campos:

| Campo | Tipo | Qué guarda |
|---|---|---|
| `nombre` | texto (máx. 100) | Nombre del repuesto |
| `valor` | entero | Precio en pesos |
| `stock` | entero, por defecto `0` | Unidades disponibles |

La base de datos es **TiDB Cloud** (MySQL compatible), base `InventarioBD`,
con **13 registros de ejemplo** y el usuario de prueba. Las credenciales van
en el archivo `.env` (`TIDB_USER` y `TIDB_PASSWORD`), nunca en el código: ver
`.env.example`. La página de la dirección `/` muestra la tabla con
`{% for %}` en `InventarioBD/templates/InventarioBD/lista.html`, que extiende
`base.html`.

## Cómo ejecutarla

```bash
# 1. Entorno virtual
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux

# 2. Dependencias
pip install -r requirements.txt

# 3. Credenciales de la base de datos (obligatorio)
copy .env.example .env        # Windows
# cp .env.example .env        # macOS / Linux
#   y completa TIDB_USER / TIDB_PASSWORD

# 4. Crear las tablas y cargar los datos
python manage.py migrate

# 5. Levantar el servidor
python manage.py runserver
```

Abrir <http://127.0.0.1:8000/>.

**Usuario y contraseña** (para la página, para la API y para `/admin/`):

La base de datos en TiDB Cloud incluye un usuario de prueba. Si necesitas
crear uno nuevo, ejecuta:

```bash
python manage.py createsuperuser
```

También se puede crear otra cuenta en <http://127.0.0.1:8000/registro/>.

## La API

Direcciones (responden en JSON):

| Dirección | Método | Qué hace | Código |
|---|---|---|---|
| `/api/datos/` | `GET` | Lista todos los datos | 200 |
| `/api/datos/` | `POST` | Crea un dato nuevo (solo administrador) | 201 |
| `/api/datos/<id>/` | `GET` | Muestra un dato por su id | 200 |
| `/api/datos/<id>/` | `PUT` | Edita nombre, valor y stock (solo administrador) | 200 |
| `/api/datos/<id>/` | `DELETE` | Elimina un dato (solo administrador) | 204 |

El `POST` y el `PUT` aceptan, por ejemplo:

```json
{"nombre": "Filtro de aceite", "valor": 4304, "stock": 5}
```

Si falta `nombre` o `valor` responde **400 Bad Request**; si el `id` no existe,
**404 Not Found**.

**Seguridad:** permiso `IsAdminOrReadOnly` en `InventarioBD/views.py`.

- **Ver es libre**: el `GET` de la página `/` y de la API responde **200**
  sin sesión.
- **Escribir es solo del administrador**: `POST`, `PUT` y `DELETE` los acepta
  únicamente el usuario con `is_staff` (el de `/admin/`, creado con
  `python manage.py createsuperuser`). Cualquier otro usuario registrado o
  visitante sin sesión recibe **403 Forbidden**.
- En la vista navegable de <http://127.0.0.1:8000/api/datos/> el formulario
  de escritura (pestañas «Raw data» / «HTML form») **solo aparece cuando
  inicia sesión el administrador**; el resto ve únicamente los datos.

Para iniciar sesión está la página `/login/` (o el botón «Log in» de Django
REST framework en <http://127.0.0.1:8000/api/datos/>).
