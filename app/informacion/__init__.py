"""Módulo Información y apoyo (Funciones 15 a 17): prevención, contacto y tutorial."""
from flask import Blueprint

informacion = Blueprint("informacion", __name__, url_prefix="/informacion")

from . import routes  # noqa: E402,F401
