from django.db import migrations, models


class Migration(migrations.Migration):
    """Deja la base de datos igual al modelo: `nombre`, `valor` y `stock`.

    - `stock` pasa a tener valor por defecto 0: así un POST a la API sin
      `stock` no falla con "Field doesn't have a default value".
    - Se retiran las columnas `fecha_ingreso` y `activo` y la tabla `producto`,
      que eran de una versión anterior del proyecto y ya no están en models.py.

    Con esto `makemigrations` no propone nada: no hay cambios pendientes.
    """

    dependencies = [
        ("InventarioBD", "0005_alter_dato_valor_entero"),
    ]

    operations = [
        migrations.AlterField(
            model_name="dato",
            name="stock",
            field=models.IntegerField(default=0),
        ),
        migrations.RemoveField(model_name="dato", name="fecha_ingreso"),
        migrations.RemoveField(model_name="dato", name="activo"),
        migrations.DeleteModel(name="Producto"),
    ]
