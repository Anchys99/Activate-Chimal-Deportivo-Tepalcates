"""Módulo de personal autorizado (Funciones 19 a 21)."""
from flask import Blueprint

personal = Blueprint(
    "personal",
    __name__,
    url_prefix="/personal"
)

from . import routes  # noqa: E402,F401
