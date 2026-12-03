"""Rutas de estadísticas (Función 10) e historial (Función 11)."""
from datetime import datetime, timedelta

from flask import render_template

from app.models import Actividad, Pasos, ProgresoReto
from app.utilidades import hoy, login_requerido, usuario_actual
from . import estadisticas
from .calculos import resumen


@estadisticas.route("/")
@login_requerido
def ver_estadisticas():
    """Progreso, rachas y resultados de los últimos 7 días (con regla de tres)."""
    return render_template("estadisticas/estadisticas.html", datos=resumen(usuario_actual()))


@estadisticas.route("/historial")
@login_requerido
def historial():
    """
    Historial de los últimos 30 días: actividades, repeticiones del reto
    y pasos agrupados por fecha (más reciente primero).
    """
    usuario = usuario_actual()
    inicio = hoy() - timedelta(days=29)
    dias = {}

    def dia(fecha):
        return dias.setdefault(fecha, {"fecha": fecha, "actividades": [], "reto": 0, "pasos": 0})

    desde = datetime.combine(inicio, datetime.min.time())
    for a in Actividad.query.filter(Actividad.usuario_id == usuario.id, Actividad.fecha >= desde):
        dia(a.fecha.date())["actividades"].append(a)
    for r in ProgresoReto.query.filter(ProgresoReto.usuario_id == usuario.id, ProgresoReto.fecha >= inicio):
        dia(r.fecha)["reto"] += r.repeticiones
    for p in Pasos.query.filter(Pasos.usuario_id == usuario.id, Pasos.fecha >= inicio):
        dia(p.fecha)["pasos"] += p.cantidad

    ordenados = sorted(dias.values(), key=lambda d: d["fecha"], reverse=True)
    return render_template("estadisticas/historial.html", dias=ordenados)
