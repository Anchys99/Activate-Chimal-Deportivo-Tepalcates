"""
Cálculos estadísticos con REGLA DE TRES (Función 10).

Regla de tres simple directa:
    si  A  corresponde a  B,
    entonces  C  corresponde a  x     ->     x = (B × C) ÷ A

Ejemplos del proyecto:
    150 min semanales = 100 %  ->  90 min = (100 × 90) ÷ 150 = 60 %
    6,000 pasos       = 100 %  ->  4,500 pasos = 75 %
    total de minutos  = 100 %  ->  minutos del área = su porcentaje
"""
from datetime import datetime, timedelta

from flask import current_app

from app.actividad.deportes import AREAS, area_de
from app.actividad.pasos import meta_pasos, pasos_de_hoy
from app.actividad.retos import progreso_del_dia, rutina_del_dia
from app.models import Actividad, Pasos, ProgresoReto
from app.utilidades import hoy


def regla_de_tres(a, b, c):
    """Devuelve x en 'si a es a b, c es a x'. Si a es 0 devuelve 0 (evita dividir entre cero)."""
    if not a:
        return 0.0
    return (b * c) / a


def porcentaje(valor, meta):
    """Porcentaje de `valor` respecto a `meta` usando regla de tres, redondeado a 1 decimal."""
    return round(regla_de_tres(meta, 100, valor), 1)


def texto_regla(meta, valor, unidad):
    """Explicación legible de la operación, para mostrarla en pantalla."""
    x = porcentaje(valor, meta)
    return f"Si {meta:g} {unidad} = 100 %, entonces {valor:g} {unidad} = ({100} × {valor:g}) ÷ {meta:g} = {x:g} %"


def racha_de_dias(usuario_id):
    """Cuenta los días seguidos (hasta hoy o ayer) con alguna actividad, pasos o reto."""
    inicio = hoy() - timedelta(days=60)
    dias = set()
    for a in Actividad.query.filter(Actividad.usuario_id == usuario_id,
                                    Actividad.fecha >= datetime.combine(inicio, datetime.min.time())):
        dias.add(a.fecha.date())
    for p in Pasos.query.filter(Pasos.usuario_id == usuario_id, Pasos.fecha >= inicio, Pasos.cantidad > 0):
        dias.add(p.fecha)
    for r in ProgresoReto.query.filter(ProgresoReto.usuario_id == usuario_id, ProgresoReto.fecha >= inicio,
                                       ProgresoReto.repeticiones > 0):
        dias.add(r.fecha)

    dia = hoy() if hoy() in dias else hoy() - timedelta(days=1)
    racha = 0
    while dia in dias:
        racha += 1
        dia -= timedelta(days=1)
    return racha


def resumen(usuario):
    """Reúne todas las estadísticas de los últimos 7 días para la pantalla."""
    inicio = hoy() - timedelta(days=6)
    desde = datetime.combine(inicio, datetime.min.time())
    actividades = Actividad.query.filter(Actividad.usuario_id == usuario.id, Actividad.fecha >= desde).all()

    total_min = sum(a.tiempo for a in actividades)
    meta_min = current_app.config["META_MINUTOS_SEMANALES"]

    # --- Minutos por área deportiva (regla de tres sobre el total) ---
    minutos_area = {clave: 0 for clave in AREAS}
    por_disciplina = {}
    for a in actividades:
        minutos_area[area_de(a.actividad)] += a.tiempo
        datos = por_disciplina.setdefault(a.actividad, {"nombre": a.actividad, "minutos": 0, "sesiones": 0})
        datos["minutos"] += a.tiempo
        datos["sesiones"] += 1

    por_area = [{
        "nombre": AREAS[clave]["nombre"], "minutos": minutos,
        "porcentaje": porcentaje(minutos, total_min),
        "regla": texto_regla(total_min, minutos, "min"),
    } for clave, minutos in minutos_area.items()]

    # --- Pasos de los últimos 7 días ---
    filas = {p.fecha: p.cantidad for p in
             Pasos.query.filter(Pasos.usuario_id == usuario.id, Pasos.fecha >= inicio).all()}
    pasos_dias = []
    for i in range(7):
        dia = inicio + timedelta(days=i)
        cantidad = filas.get(dia, 0)
        pasos_dias.append({"fecha": dia, "pasos": cantidad, "porcentaje": min(100, porcentaje(cantidad, meta_pasos()))})

    # --- Reto de hoy ---
    _, rutina = rutina_del_dia(usuario)
    _, porcentaje_reto = progreso_del_dia(usuario.id, rutina)

    return {
        "total_min": total_min, "meta_min": meta_min,
        "pct_min": min(100, porcentaje(total_min, meta_min)),
        "regla_min": texto_regla(meta_min, total_min, "min"),
        "calorias": round(sum(a.calorias or 0 for a in actividades), 1),
        "distancia": round(sum(a.distancia or 0 for a in actividades), 1),
        "por_area": por_area,
        "por_disciplina": sorted(por_disciplina.values(), key=lambda d: -d["minutos"]),
        "pasos_dias": pasos_dias, "pasos_hoy": pasos_de_hoy(usuario.id), "meta_pasos": meta_pasos(),
        "pct_reto": porcentaje_reto, "racha": racha_de_dias(usuario.id),
    }
