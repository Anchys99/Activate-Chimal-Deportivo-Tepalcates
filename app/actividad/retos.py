"""
Retos diarios (Función 7).

El reto del día es la rutina del usuario según su edad, objetivo y frecuencia.
Las repeticiones se acumulan durante el día hasta completar el reto al 100 %.
"""
from app.extensions import db
from app.models import ProgresoReto
from app.utilidades import hoy
from .objetivos import ejercicios_para, grupo_de_edad


def rutina_del_dia(usuario):
    """Devuelve (grupo de edad, lista de ejercicios) del usuario."""
    grupo = grupo_de_edad(usuario.edad)
    return grupo, ejercicios_para(usuario.objetivo, grupo, usuario.frecuencia or "media")


def repeticiones_de_hoy(usuario_id):
    """Diccionario {ejercicio: repeticiones hechas hoy}."""
    filas = ProgresoReto.query.filter_by(usuario_id=usuario_id, fecha=hoy()).all()
    return {fila.ejercicio: fila.repeticiones for fila in filas}


def progreso_del_dia(usuario_id, rutina):
    """
    Calcula el avance del reto con regla de tres:
        meta total de repeticiones  ->  100 %
        repeticiones realizadas     ->  x %
    Cada ejercicio solo cuenta hasta su meta (no se pasa del 100 %).
    Devuelve (detalle por ejercicio, porcentaje).
    """
    hechas = repeticiones_de_hoy(usuario_id)
    meta_total = sum(e["repeticiones"] for e in rutina)
    avance = 0
    detalle = []
    for ejercicio in rutina:
        hecho = hechas.get(ejercicio["nombre"], 0)
        avance += min(hecho, ejercicio["repeticiones"])
        detalle.append({
            "nombre": ejercicio["nombre"],
            "meta": ejercicio["repeticiones"],
            "hechas": hecho,
            "completo": hecho >= ejercicio["repeticiones"],
        })
    porcentaje = round(avance * 100 / meta_total) if meta_total else 0
    return detalle, min(100, porcentaje)


def sumar_repeticiones(usuario_id, ejercicio, cantidad):
    """Suma repeticiones a un ejercicio del día (crea la fila si no existe)."""
    registro = ProgresoReto.query.filter_by(
        usuario_id=usuario_id, fecha=hoy(), ejercicio=ejercicio
    ).first()
    if registro:
        registro.repeticiones += cantidad
    else:
        db.session.add(ProgresoReto(
            usuario_id=usuario_id, fecha=hoy(), ejercicio=ejercicio, repeticiones=cantidad
        ))
    db.session.commit()
