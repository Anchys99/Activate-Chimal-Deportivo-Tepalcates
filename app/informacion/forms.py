"""Formulario de contacto (Función 16)."""
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Email, Length


class ContactoForm(FlaskForm):
    """Mensajes o consultas enviados al equipo."""
    nombre = StringField("Nombre", validators=[DataRequired("Escribe tu nombre."), Length(max=100)])
    correo = StringField("Correo electrónico", validators=[
        DataRequired("Escribe tu correo."), Email("Correo no válido."), Length(max=150)])
    asunto = StringField("Asunto", validators=[DataRequired("Escribe el asunto."), Length(max=150)])
    mensaje = TextAreaField("Mensaje", validators=[
        DataRequired("Escribe tu mensaje."), Length(min=10, max=2000, message="Entre 10 y 2000 caracteres.")])
    enviar = SubmitField("Enviar mensaje")
