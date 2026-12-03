"""
Registro de pasos (Función 9): captura manual con meta de 6,000 pasos diarios.
(El contador automático con sensores es la mejora futura 1: static/js/contador_pasos.js.)
"""
from flask import current_app

from app.extensions import db
from app.models import Pasos
from app.utilidades import hoy


def meta_pasos():
    """Meta diaria de pasos (6,000)."""
    return current_app.config["META_PASOS_DIARIOS"]


def pasos_de_hoy(usuario_id):
    """Total de pasos registrados hoy."""
    fila = Pasos.query.filter_by(usuario_id=usuario_id, fecha=hoy()).first()
    return fila.cantidad if fila else 0


def sumar_pasos(usuario_id, cantidad):
    """Suma pasos al total de hoy y devuelve el nuevo total."""
    fila = Pasos.query.filter_by(usuario_id=usuario_id, fecha=hoy()).first()
    if fila:
        fila.cantidad += cantidad
    else:
        fila = Pasos(usuario_id=usuario_id, fecha=hoy(), cantidad=cantidad)
        db.session.add(fila)
    db.session.commit()
    return fila.cantidad


def porcentaje_meta(pasos):
    """Regla de tres: 6,000 pasos -> 100 %, `pasos` -> x %."""
    return min(100, round(pasos * 100 / meta_pasos()))
