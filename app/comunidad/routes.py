"""Tabla de posiciones de participantes (Función 13)."""
import json

from flask import render_template
from sqlalchemy import func

from app.avatar.opciones import PREDETERMINADO, predeterminado_para, validar
from app.extensions import db
from app.models import Actividad, Avatar, Pasos, ProgresoReto, Usuario
from app.utilidades import login_requerido, usuario_actual
from . import comunidad


def _sumas(columna_suma, columna_usuario):
    """Devuelve {usuario_id: suma} de una columna agrupando por usuario."""
    return dict(db.session.query(columna_usuario, func.sum(columna_suma)).group_by(columna_usuario).all())


@comunidad.route("/clasificacion")
@login_requerido
def clasificacion():
    """
    Ranking por puntos:
        puntos = minutos de actividad + pasos ÷ 100 + repeticiones del reto ÷ 10
    Solo se muestra nombre y la inicial del apellido (privacidad).
    """
    minutos = _sumas(Actividad.tiempo, Actividad.usuario_id)
    pasos = _sumas(Pasos.cantidad, Pasos.usuario_id)
    repeticiones = _sumas(ProgresoReto.repeticiones, ProgresoReto.usuario_id)

    avatares = {}
    for fila in Avatar.query.all():
        try:
            avatares[fila.usuario_id] = validar(json.loads(fila.configuracion)) or PREDETERMINADO
        except ValueError:
            avatares[fila.usuario_id] = PREDETERMINADO

    filas = []
    for u in Usuario.query.all():
        m, p, r = int(minutos.get(u.id, 0)), int(pasos.get(u.id, 0)), int(repeticiones.get(u.id, 0))
        filas.append({
            "id": u.id, "nombre": f"{u.nombre} {u.apellidos[:1]}.",
            "minutos": m, "pasos": p, "repeticiones": r,
            "puntos": m + p // 100 + r // 10,
            "avatar": avatares.get(u.id) or predeterminado_para(u.sexo),
        })

    filas.sort(key=lambda f: (-f["puntos"], f["nombre"]))
    for lugar, fila in enumerate(filas, start=1):
        fila["lugar"] = lugar
    return render_template("comunidad/clasificacion.html", filas=filas[:50], yo=usuario_actual().id)
