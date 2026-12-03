"""Módulo Estadísticas y seguimiento (Funciones 10 y 11)."""
from flask import Blueprint

estadisticas = Blueprint("estadisticas", __name__, url_prefix="/estadisticas")

from . import routes  # noqa: E402,F401
