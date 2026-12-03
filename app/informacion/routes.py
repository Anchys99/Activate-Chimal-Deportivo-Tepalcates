"""Rutas de información y apoyo."""
from flask import flash, redirect, render_template

from app.extensions import db
from app.models import Mensaje
from app.utilidades import login_requerido, usuario_actual
from . import informacion
from .forms import ContactoForm
from .fuentes import CITA, fuentes_por_ids


@informacion.route("/prevencion")
@login_requerido
def prevencion():
    """Función 15: contenidos educativos sobre prevención de adicciones, con citas oficiales."""
    return render_template("informacion/prevencion.html", fuentes=fuentes_por_ids([1, 2, 3, 4, 5, 6]), cita=CITA)


@informacion.route("/vida-saludable")
@login_requerido
def vida_saludable():
    """Guía de vida saludable: beneficios y hábitos con fuentes oficiales y consejo de acudir a un profesional."""
    return render_template("informacion/vida_saludable.html", fuentes=fuentes_por_ids([1, 2, 3, 4, 7, 8, 9, 10]))


@informacion.route("/contacto", methods=["GET", "POST"])
@login_requerido
def contacto():
    """Función 16: formulario para enviar mensajes o consultas."""
    usuario = usuario_actual()
    form = ContactoForm(nombre=f"{usuario.nombre} {usuario.apellidos}", correo=usuario.correo)
    if form.validate_on_submit():
        db.session.add(Mensaje(nombre=form.nombre.data.strip(), correo=form.correo.data.strip(),
                               asunto=form.asunto.data.strip(), mensaje=form.mensaje.data.strip()))
        db.session.commit()
        flash("Mensaje enviado. ¡Gracias por escribirnos!", "ok")
        return redirect("/informacion/contacto")
    return render_template("informacion/contacto.html", form=form)


@informacion.route("/tutorial")
@login_requerido
def tutorial():
    """Función 17: guía de uso de la aplicación."""
    return render_template("informacion/tutorial.html")
