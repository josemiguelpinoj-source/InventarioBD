from django.db import migrations, models


class Migration(migrations.Migration):
    """Paso 2 del curso: `valor` vuelve a ser un número entero.

    Solo cambia el tipo de la columna (VARCHAR -> INT). Los 11 valores
    existentes son todos numéricos, así que la conversión no pierde nada.

    A propósito NO se eliminan las columnas `stock`, `fecha_ingreso` y `activo`
    ni la tabla `producto`: eso es exactamente lo que propondría
    `makemigrations` (ver el --dry-run) y borraría datos de TiDB.
    El proyecto eligió mantener la BD sin destruir datos: esas columnas siguen
    ahí con valores por defecto (migración 0004) y el modelo no las usa.
    """

    dependencies = [
        ("InventarioBD", "0004_valores_por_defecto_columnas_extra"),
    ]

    operations = [
        migrations.AlterField(
            model_name="dato",
            name="valor",
            field=models.IntegerField(),
        ),
    ]
