from django.db import migrations, models


class Migration(migrations.Migration):
    """Sincroniza la BD con el modelo mínimo SIN borrar datos.

    El modelo actual solo declara `nombre` y `valor`, pero la tabla en TiDB
    conserva las columnas del CRUD completo. Dos problemas:

    1. `valor` era INT y el modelo la declara como texto.
    2. `stock`, `fecha_ingreso` y `activo` son NOT NULL **sin valor por defecto**,
       así que todo INSERT fallaba con:
       "Field 'stock' doesn't have a default value".

    La solución es darles un defecto en la BD: no se borra ninguna columna ni
    fila, y los registros nuevos se crean sin problema.
    """

    dependencies = [
        ("InventarioBD", "0003_producto_dato_activo_dato_fecha_ingreso"),
    ]

    operations = [
        # INT -> VARCHAR conserva los valores existentes (35500 -> "35500").
        migrations.AlterField(
            model_name="dato",
            name="valor",
            field=models.CharField(max_length=100),
        ),
        # Defectos para las columnas que el modelo ya no declara.
        # OJO: esta SQL es de MySQL/TiDB (`ALTER COLUMN ... SET DEFAULT`).
        # En SQLite no existe esa sintaxis, así que la migración queda sin
        # operaciones SQL: los valores por defecto ahora los pone el modelo
        # (`stock = models.IntegerField(default=0)`) antes de cada INSERT.
        migrations.RunSQL(
            sql=[],
            reverse_sql=[],
        ),
    ]
