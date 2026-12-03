"""Módulo Comunidad: clasificación de participantes (Función 13)."""
from flask import Blueprint

comunidad = Blueprint("comunidad", __name__, url_prefix="/comunidad")

from . import routes  # noqa: E402,F401
