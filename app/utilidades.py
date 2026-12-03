"""
Funciones de apoyo compartidas por todos los módulos.
"""
from datetime import datetime
from functools import wraps
from zoneinfo import ZoneInfo

from flask import g, redirect, session

# Zona horaria del proyecto (Chimalhuacán, Estado de México).
ZONA = ZoneInfo("America/Mexico_City")


def ahora():
    """Devuelve la fecha y hora actual de México SIN zona (para guardar en la BD)."""
    return datetime.now(ZONA).replace(tzinfo=None)


def hoy():
    """Devuelve la fecha de hoy en México."""
    return ahora().date()


def usuario_actual():
    """
    Devuelve el Usuario con sesión iniciada o None.
    Se guarda en flask.g para consultar la BD una sola vez por petición.
    """
    if "usuario_id" not in session:
        return None
    if not hasattr(g, "_usuario"):
        from .extensions import db
        from .models import Usuario
        g._usuario = db.session.get(Usuario, session["usuario_id"])
    return g._usuario


def login_requerido(vista):
    """Decorador: solo deja pasar a usuarios con sesión iniciada (Función 2)."""
    @wraps(vista)
    def envoltura(*args, **kwargs):
        if usuario_actual() is None:
            session.clear()  # sesión de un usuario que ya no existe
            return redirect("/usuarios/login")
        return vista(*args, **kwargs)
    return envoltura


def marcar_avance():
    """
    Avisa a la siguiente página que se registró un avance.
    Ahí el avatar celebra y dice "¡yei!" (ver static/js/avatar.js).
    """
    session["yei"] = True
