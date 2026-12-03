"""Módulo Avatar (Función 14): personaje con capas dibujado en <canvas>."""
from flask import Blueprint

avatar = Blueprint("avatar", __name__, url_prefix="/avatar")

from . import routes  # noqa: E402,F401
