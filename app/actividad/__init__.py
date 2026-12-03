"""
Módulo Actividad física y objetivos (Funciones 5 a 9):
deportes, objetivos, retos diarios, mi rutina y registro de pasos.
"""
from flask import Blueprint

actividad = Blueprint("actividad", __name__, url_prefix="/actividad")

from . import routes  # noqa: E402,F401
