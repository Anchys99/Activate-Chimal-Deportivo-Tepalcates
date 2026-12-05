"""
Compatibilidad con bases de datos de versiones anteriores.

Si la tabla `usuarios` se creó antes de agregar el campo `sexo` (versión 2.1) y no se
ejecutó la migración, cualquier consulta a usuarios fallaba y NO se podía iniciar sesión.
Al arrancar, esta función agrega la columna faltante para que la app funcione.
Es segura de repetir: si la columna ya existe no hace nada.
"""
from sqlalchemy import inspect, text


def asegurar_columnas(db):
    """Agrega `usuarios.sexo` si falta. Nunca detiene el arranque de la aplicación."""
    try:
        inspector = inspect(db.engine)
        if not inspector.has_table("usuarios"):
            return   # base vacía: la creará `flask db upgrade`
        columnas = {c["name"] for c in inspector.get_columns("usuarios")}
        if "sexo" not in columnas:
            with db.engine.begin() as conexion:
                conexion.execute(text("ALTER TABLE usuarios ADD COLUMN sexo VARCHAR(10) NOT NULL DEFAULT 'neutro'"))
    except Exception:   # noqa: BLE001 - p. ej. dos procesos a la vez; no debe romper el arranque
        pass
