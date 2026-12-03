"""Rutas del editor de avatar."""
from flask import jsonify, render_template, request

from app.utilidades import login_requerido, usuario_actual
from . import avatar
from .opciones import OPCIONES, cargar_configuracion, guardar_configuracion, validar


@avatar.route("/")
@login_requerido
def editor():
    """Muestra el editor con el avatar actual y las opciones disponibles."""
    usuario = usuario_actual()
    return render_template(
        "avatar/avatar.html",
        opciones=OPCIONES,
        actual=cargar_configuracion(usuario.id, usuario.sexo),
    )


@avatar.route("/guardar", methods=["POST"])
@login_requerido
def guardar():
    """
    Recibe el avatar en JSON (desde avatar.js), lo valida y lo guarda en la BD.
    La protección CSRF se verifica con la cabecera X-CSRFToken.
    """
    configuracion = validar(request.get_json(silent=True))
    if configuracion is None:
        return jsonify({"ok": False, "mensaje": "Configuración de avatar no válida."}), 400
    guardar_configuracion(usuario_actual().id, configuracion)
    return jsonify({"ok": True, "mensaje": "Avatar guardado."})
