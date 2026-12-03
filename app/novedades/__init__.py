"""Módulo Novedades deportivas (Función 12): noticias, eventos y consejos publicados."""
from flask import Blueprint

novedades = Blueprint("novedades", __name__, url_prefix="/novedades")

from . import routes  # noqa: E402,F401
