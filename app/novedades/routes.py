"""Consulta pública de novedades deportivas (Función 12)."""
from flask import render_template, request

from app.models import Novedad
from app.personal.novedades_admin import TIPOS
from . import novedades


@novedades.route("/")
def index():
    """Lista las novedades publicadas, con filtro opcional por tipo."""
    tipo = request.args.get("tipo", "")
    consulta = Novedad.query.filter_by(estado="publicada")
    if tipo in TIPOS:
        consulta = consulta.filter_by(tipo=tipo)
    lista = consulta.order_by(Novedad.fecha_publicacion.desc()).all()
    return render_template("novedades/index.html", novedades=lista, tipos=TIPOS, tipo=tipo)
