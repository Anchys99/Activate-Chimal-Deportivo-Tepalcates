"""Rutas del módulo Actividad física y objetivos."""
from flask import flash, redirect, render_template

from app.extensions import db
from app.utilidades import login_requerido, marcar_avance, usuario_actual
from . import actividad
from .deportes import AREAS, listar_deportes, obtener_deporte
from .forms import FrecuenciaForm, PasosForm, RetoForm
from .objetivos import (ETIQUETAS_FRECUENCIA, OBJETIVOS, ejercicios_por_grupos,
                        grupo_de_edad, normalizar_objetivo)
from .pasos import meta_pasos, pasos_de_hoy, porcentaje_meta, sumar_pasos
from .retos import progreso_del_dia, rutina_del_dia, sumar_repeticiones


# ---------- Deportes (Función 5) ----------
@actividad.route("/deportes")
@login_requerido
def deportes():
    """Lista los seis deportes y las áreas deportivas disponibles."""
    return render_template("actividad/deportes.html", deportes=listar_deportes(),
                           areas=AREAS, deporte=None)


@actividad.route("/deportes/<clave>")
@login_requerido
def detalle_deporte(clave):
    """Muestra la información de un deporte."""
    deporte = obtener_deporte(clave)
    if deporte is None:
        return redirect("/actividad/deportes")
    return render_template("actividad/deportes.html", deportes=listar_deportes(),
                           areas=AREAS, deporte=deporte, clave=clave)


# ---------- Objetivos (Función 6) ----------
@actividad.route("/objetivos")
@login_requerido
def objetivos():
    """Muestra los tres objetivos personales."""
    usuario = usuario_actual()
    return render_template("actividad/objetivos.html", objetivos=OBJETIVOS, objetivo=None,
                           elegido=normalizar_objetivo(usuario.objetivo), form=RetoForm())


@actividad.route("/objetivos/<clave>")
@login_requerido
def detalle_objetivo(clave):
    """Muestra los ejercicios del objetivo por los 7 grupos de edad."""
    if clave not in OBJETIVOS:
        return redirect("/actividad/objetivos")
    usuario = usuario_actual()
    return render_template(
        "actividad/objetivos.html", objetivos=OBJETIVOS, objetivo=OBJETIVOS[clave], clave=clave,
        grupos=ejercicios_por_grupos(clave, usuario.frecuencia or "media"),
        mi_grupo=grupo_de_edad(usuario.edad)["clave"],
        elegido=normalizar_objetivo(usuario.objetivo), form=RetoForm())


@actividad.route("/objetivos/<clave>/elegir", methods=["POST"])
@login_requerido
def elegir_objetivo(clave):
    """Guarda el objetivo elegido en el perfil. (El token CSRF lo valida CSRFProtect.)"""
    if clave in OBJETIVOS:
        usuario = usuario_actual()
        usuario.objetivo = clave
        db.session.commit()
        flash("Objetivo actualizado: " + OBJETIVOS[clave]["nombre"], "ok")
    return redirect("/actividad/reto")


# ---------- Reto diario (Función 7) ----------
@actividad.route("/reto")
@login_requerido
def reto_diario():
    """Muestra el reto del día con su porcentaje de avance."""
    usuario = usuario_actual()
    grupo, rutina = rutina_del_dia(usuario)
    detalle, porcentaje = progreso_del_dia(usuario.id, rutina)
    return render_template("actividad/reto_diario.html", grupo=grupo["clave"], ejercicios=detalle,
                           porcentaje=porcentaje, frecuencia=ETIQUETAS_FRECUENCIA[usuario.frecuencia or "media"],
                           objetivo=OBJETIVOS[normalizar_objetivo(usuario.objetivo)]["nombre"])


@actividad.route("/reto/sumar", methods=["POST"])
@login_requerido
def sumar_reto():
    """Suma repeticiones a un ejercicio y activa la celebración del avatar."""
    usuario = usuario_actual()
    form = RetoForm()
    if form.validate_on_submit():
        _, rutina = rutina_del_dia(usuario)
        if form.ejercicio.data in [e["nombre"] for e in rutina]:
            sumar_repeticiones(usuario.id, form.ejercicio.data, form.cantidad.data)
            marcar_avance()
            flash("¡Repeticiones sumadas!", "ok")
    else:
        flash("Escribe una cantidad válida (1 a 500).", "error")
    return redirect("/actividad/reto")


# ---------- Mi rutina (Función 7 / navegación) ----------
@actividad.route("/rutina", methods=["GET", "POST"])
@login_requerido
def mi_rutina():
    """Muestra la rutina y permite cambiar la frecuencia de ejercicio."""
    usuario = usuario_actual()
    form = FrecuenciaForm(frecuencia=usuario.frecuencia or "media")
    if form.validate_on_submit():
        usuario.frecuencia = form.frecuencia.data
        db.session.commit()
        flash("Rutina actualizada.", "ok")
        return redirect("/actividad/rutina")
    grupo, rutina = rutina_del_dia(usuario)
    return render_template("actividad/mi_rutina.html", usuario=usuario, grupo=grupo["clave"],
                           ejercicios=rutina, form=form,
                           objetivo=OBJETIVOS[normalizar_objetivo(usuario.objetivo)]["nombre"])


# ---------- Pasos (Función 9) ----------
@actividad.route("/pasos", methods=["GET", "POST"])
@login_requerido
def pasos():
    """Captura manual de pasos con meta diaria de 6,000."""
    usuario = usuario_actual()
    form = PasosForm()
    if form.validate_on_submit():
        sumar_pasos(usuario.id, form.cantidad.data)
        marcar_avance()
        flash("Pasos registrados correctamente.", "ok")
        return redirect("/actividad/pasos")
    total = pasos_de_hoy(usuario.id)
    return render_template("actividad/pasos.html", form=form, total=total, meta=meta_pasos(),
                           porcentaje=porcentaje_meta(total))
