"""Rutas del módulo de personal (login, panel, novedades y mensajes)."""
from flask import flash, redirect, render_template, request, session

from app.extensions import db
from app.models import Mensaje, Usuario
from . import novedades_admin as admin
from . import personal
from .acceso import cerrar_sesion, iniciar_sesion, personal_requerido
from app.utilidades import avisar_csrf
from .forms import LoginPersonalForm, NovedadForm


@personal.route("/login", methods=["GET", "POST"])
def login():
    """Función 19: acceso del personal autorizado."""
    form = LoginPersonalForm()
    if form.validate_on_submit():
        ok, mensaje = iniciar_sesion(form.usuario.data, form.contrasena.data)
        if ok:
            return redirect("/personal/")
        flash(mensaje, "error")
    avisar_csrf(form)
    return render_template("personal/login.html", form=form)


@personal.route("/logout")
def logout():
    """Cierra la sesión del personal."""
    cerrar_sesion()
    flash("Sesión del personal cerrada.", "ok")
    return redirect("/personal/login")


@personal.route("/")
@personal_requerido
def panel():
    """Panel con conteo de novedades, mensajes sin leer y usuarios registrados."""
    return render_template(
        "personal/panel.html", conteo=admin.contar_por_estado(),
        sin_leer=Mensaje.query.filter_by(leido=False).count(),
        total_usuarios=Usuario.query.count())


@personal.route("/novedades")
@personal_requerido
def lista_novedades():
    """Función 21: administración general de lo publicado (con filtro por estado)."""
    estado = request.args.get("estado", "")
    return render_template("personal/novedades_lista.html", novedades=admin.listar(estado),
                           estados=admin.ESTADOS, estado=estado)


@personal.route("/novedades/nueva", methods=["GET", "POST"])
@personal_requerido
def nueva_novedad():
    """Función 20: crear y publicar una novedad."""
    form = NovedadForm()
    if form.validate_on_submit():
        admin.guardar(form)
        flash("Novedad guardada.", "ok")
        return redirect("/personal/novedades")
    return render_template("personal/novedad_form.html", form=form, editando=False)


@personal.route("/novedades/<int:novedad_id>/editar", methods=["GET", "POST"])
@personal_requerido
def editar_novedad(novedad_id):
    """Función 20: editar una novedad existente."""
    novedad = admin.obtener(novedad_id)
    if novedad is None:
        return redirect("/personal/novedades")
    form = NovedadForm(obj=novedad)
    if form.validate_on_submit():
        admin.guardar(form, novedad)
        flash("Novedad actualizada.", "ok")
        return redirect("/personal/novedades")
    return render_template("personal/novedad_form.html", form=form, editando=True)


@personal.route("/novedades/<int:novedad_id>/estado", methods=["POST"])
@personal_requerido
def estado_novedad(novedad_id):
    """Cambia el estado (publicada / borrador / archivada)."""
    novedad = admin.obtener(novedad_id)
    if novedad:
        admin.cambiar_estado(novedad, request.form.get("estado", ""))
        flash("Estado actualizado.", "ok")
    return redirect("/personal/novedades")


@personal.route("/novedades/<int:novedad_id>/eliminar", methods=["POST"])
@personal_requerido
def eliminar_novedad(novedad_id):
    """Elimina una novedad."""
    novedad = admin.obtener(novedad_id)
    if novedad:
        admin.eliminar(novedad)
        flash("Novedad eliminada.", "ok")
    return redirect("/personal/novedades")


@personal.route("/mensajes")
@personal_requerido
def mensajes():
    """Bandeja de mensajes recibidos desde el formulario de contacto."""
    lista = Mensaje.query.order_by(Mensaje.fecha.desc()).all()
    return render_template("personal/mensajes.html", mensajes=lista)


@personal.route("/mensajes/<int:mensaje_id>/leido", methods=["POST"])
@personal_requerido
def marcar_leido(mensaje_id):
    """Marca un mensaje como leído."""
    mensaje = db.session.get(Mensaje, mensaje_id)
    if mensaje:
        mensaje.leido = True
        db.session.commit()
    return redirect("/personal/mensajes")
