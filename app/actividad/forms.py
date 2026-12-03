"""Formularios (Flask-WTF) del módulo de actividad."""
from flask_wtf import FlaskForm
from wtforms import IntegerField, SelectField, StringField, SubmitField
from wtforms.validators import DataRequired, InputRequired, NumberRange

from .objetivos import ETIQUETAS_FRECUENCIA


class RetoForm(FlaskForm):
    """Suma repeticiones a un ejercicio del reto diario."""
    ejercicio = StringField("Ejercicio", validators=[DataRequired()])
    cantidad = IntegerField("Repeticiones", validators=[InputRequired(), NumberRange(min=1, max=500)])


class PasosForm(FlaskForm):
    """Captura manual de pasos."""
    cantidad = IntegerField("Pasos", validators=[
        InputRequired(message="Escribe cuántos pasos diste."),
        NumberRange(min=1, max=100000, message="Ingresa entre 1 y 100,000 pasos."),
    ])
    enviar = SubmitField("Registrar pasos")


class FrecuenciaForm(FlaskForm):
    """Cambia la frecuencia de ejercicio del usuario (ajusta las repeticiones)."""
    frecuencia = SelectField("Frecuencia", choices=list(ETIQUETAS_FRECUENCIA.items()))
    enviar = SubmitField("Actualizar rutina")
