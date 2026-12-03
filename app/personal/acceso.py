"""
Acceso exclusivo para el personal autorizado (Función 19).
Las sesiones del personal son independientes de las de los usuarios.
"""
from functools import wraps

from flask import redirect, session
from werkzeug.security import check_password_hash

from app.models import Personal
from app.servicios import limite_intentos


def personal_requerido(vista):
    """Decorador: solo permite el paso a personal con sesión iniciada."""
    @wraps(vista)
    def envoltura(*args, **kwargs):
        if "personal_id" not in session:
            return redirect("/personal/login")
        return vista(*args, **kwargs)
    return envoltura


def iniciar_sesion(usuario, contrasena):
    """
    Valida usuario y contraseña. Devuelve (ok, mensaje_error).
    Aplica el límite de intentos para frenar adivinanzas de contraseña.
    """
    clave = "p:" + usuario.strip().lower()
    espera = limite_intentos.minutos_restantes(clave)
    if espera:
        return False, f"Demasiados intentos. Intenta de nuevo en {espera} min."

    miembro = Personal.query.filter_by(usuario=usuario.strip()).first()
    if miembro and miembro.activo and check_password_hash(miembro.contrasena_hash, contrasena):
        limite_intentos.limpiar(clave)
        session["personal_id"] = miembro.id
        session["personal_usuario"] = miembro.usuario
        session["personal_rol"] = miembro.rol or "Personal"
        return True, ""

    limite_intentos.registrar_fallo(clave)
    return False, "Usuario o contraseña incorrectos."


def cerrar_sesion():
    """Cierra solo la sesión del personal."""
    for llave in ("personal_id", "personal_usuario", "personal_rol"):
        session.pop(llave, None)
