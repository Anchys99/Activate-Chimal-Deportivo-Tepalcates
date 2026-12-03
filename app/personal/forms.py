"""Formularios (Flask-WTF) del módulo de personal."""
from flask_wtf import FlaskForm
from wtforms import PasswordField, SelectField, StringField, SubmitField, TextAreaField
from wtforms.fields import DateTimeLocalField
from wtforms.validators import DataRequired, Length, Optional

from .novedades_admin import ESTADOS, TIPOS


class LoginPersonalForm(FlaskForm):
    """Función 19: acceso exclusivo del personal."""
    usuario = StringField("Usuario", validators=[DataRequired("Escribe tu usuario.")])
    contrasena = PasswordField("Contraseña", validators=[DataRequired("Escribe tu contraseña.")])
    enviar = SubmitField("Entrar")


class NovedadForm(FlaskForm):
    """Funciones 20 y 21: crear y editar novedades deportivas."""
    titulo = StringField("Título", validators=[DataRequired("Escribe un título."), Length(max=150)])
    descripcion = TextAreaField("Descripción", validators=[DataRequired("Escribe la descripción.")])
    tipo = SelectField("Tipo", choices=[(t, t.capitalize()) for t in TIPOS])
    estado = SelectField("Estado", choices=[(e, e.capitalize()) for e in ESTADOS], default="publicada")
    lugar = StringField("Lugar (opcional)", validators=[Optional(), Length(max=150)])
    fecha_evento = DateTimeLocalField("Fecha del evento (opcional)", format="%Y-%m-%dT%H:%M",
                                      validators=[Optional()])
    enviar = SubmitField("Guardar")
