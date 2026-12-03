"""Formularios (Flask-WTF) de cuenta y perfil: registro, login, recuperación, perfil y contacto."""
from flask_wtf import FlaskForm
from wtforms import (BooleanField, FloatField, IntegerField, PasswordField,
                     SelectField, StringField, SubmitField)
from wtforms.validators import (DataRequired, Email, EqualTo, InputRequired, Length,
                                NumberRange, Optional, Regexp, ValidationError)

from app.actividad.objetivos import ETIQUETAS_FRECUENCIA, opciones_objetivo
from app.models import Usuario


# Opciones del campo "sexo" (Función 1): femenino, masculino o neutro.
SEXOS = [("femenino", "Femenino"), ("masculino", "Masculino"), ("neutro", "Neutro")]


class RegistroForm(FlaskForm):
    """Función 1: registro con nombre, correo, edad y frecuencia de ejercicio."""
    nombre = StringField("Nombre", validators=[DataRequired("Escribe tu nombre."), Length(max=100)])
    apellidos = StringField("Apellidos", validators=[DataRequired("Escribe tus apellidos."), Length(max=150)])
    correo = StringField("Correo electrónico", validators=[
        DataRequired("Escribe tu correo."), Email("Correo no válido."), Length(max=150)])
    edad = IntegerField("Edad", validators=[
        InputRequired("Escribe tu edad."), NumberRange(min=10, max=100, message="Edad entre 10 y 100 años.")])
    sexo = SelectField("Sexo", choices=SEXOS, default="neutro")
    peso = FloatField("Peso (kg)", validators=[Optional(), NumberRange(min=20, max=300)])
    estatura = FloatField("Estatura (m)", validators=[Optional(), NumberRange(min=0.8, max=2.5)])
    frecuencia = SelectField("¿Realizas ejercicio con frecuencia?",
                             choices=list(ETIQUETAS_FRECUENCIA.items()), default="media")
    objetivo = SelectField("Mi objetivo", choices=opciones_objetivo())
    contrasena = PasswordField("Contraseña", validators=[
        DataRequired("Crea una contraseña."), Length(min=8, max=64, message="Mínimo 8 caracteres.")])
    confirmar = PasswordField("Confirmar contraseña", validators=[
        DataRequired("Repite la contraseña."), EqualTo("contrasena", message="Las contraseñas no coinciden.")])
    enviar = SubmitField("Crear cuenta")

    def validate_correo(self, campo):
        """Impide registrar dos cuentas con el mismo correo."""
        if Usuario.query.filter_by(correo=campo.data.strip().lower()).first():
            raise ValidationError("Ese correo ya está registrado.")


class LoginForm(FlaskForm):
    """Función 2: inicio de sesión."""
    correo = StringField("Correo electrónico", validators=[DataRequired("Escribe tu correo.")])
    contrasena = PasswordField("Contraseña", validators=[DataRequired("Escribe tu contraseña.")])
    enviar = SubmitField("Entrar")


class RecuperarForm(FlaskForm):
    """Función 3, paso 1: pedir el código de verificación."""
    correo = StringField("Correo registrado", validators=[DataRequired("Escribe tu correo."), Email("Correo no válido.")])
    enviar = SubmitField("Enviar código")


class VerificarForm(FlaskForm):
    """Función 3, paso 2: código de 6 dígitos y nueva contraseña."""
    codigo = StringField("Código de 6 dígitos", validators=[
        DataRequired("Escribe el código."), Regexp(r"^\d{6}$", message="El código tiene 6 números.")])
    contrasena = PasswordField("Nueva contraseña", validators=[
        DataRequired("Crea una contraseña."), Length(min=8, max=64, message="Mínimo 8 caracteres.")])
    confirmar = PasswordField("Confirmar contraseña", validators=[
        DataRequired(), EqualTo("contrasena", message="Las contraseñas no coinciden.")])
    enviar = SubmitField("Cambiar contraseña")


class PerfilForm(FlaskForm):
    """Función 4: editar los datos del perfil."""
    nombre = StringField("Nombre", validators=[DataRequired("Obligatorio."), Length(max=100)])
    apellidos = StringField("Apellidos", validators=[DataRequired("Obligatorio."), Length(max=150)])
    correo = StringField("Correo electrónico", validators=[DataRequired("Obligatorio."), Email("Correo no válido."), Length(max=150)])
    edad = IntegerField("Edad", validators=[Optional(), NumberRange(min=10, max=100)])
    sexo = SelectField("Sexo", choices=SEXOS)
    peso = FloatField("Peso (kg)", validators=[Optional(), NumberRange(min=20, max=300)])
    estatura = FloatField("Estatura (m)", validators=[Optional(), NumberRange(min=0.8, max=2.5)])
    frecuencia = SelectField("Frecuencia de ejercicio", choices=list(ETIQUETAS_FRECUENCIA.items()))
    objetivo = SelectField("Objetivo", choices=opciones_objetivo())
    enviar = SubmitField("Guardar cambios")

    def __init__(self, *args, usuario_id=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.usuario_id = usuario_id   # para permitir conservar el propio correo

    def validate_correo(self, campo):
        """El correo no puede pertenecer a otra cuenta."""
        otro = Usuario.query.filter_by(correo=campo.data.strip().lower()).first()
        if otro and otro.id != self.usuario_id:
            raise ValidationError("Ese correo ya lo usa otra cuenta.")


class EliminarCuentaForm(FlaskForm):
    """Función 4: eliminar la cuenta con confirmación."""
    contrasena = PasswordField("Tu contraseña", validators=[DataRequired("Escribe tu contraseña.")])
    confirmar = BooleanField("Entiendo que se borrarán mis datos y no se puede deshacer",
                             validators=[DataRequired("Marca la casilla para continuar.")])
    enviar = SubmitField("Eliminar mi cuenta")


class ActividadForm(FlaskForm):
    """Función 8: registrar una actividad física."""
    deporte = SelectField("Tipo de ejercicio", choices=[])
    tiempo = IntegerField("Duración (minutos)", validators=[
        InputRequired("Escribe la duración."), NumberRange(min=1, max=600, message="Entre 1 y 600 minutos.")])
    distancia = FloatField("Distancia (km, opcional)", validators=[
        Optional(), NumberRange(min=0, max=300, message="Entre 0 y 300 km.")])
    esfuerzo = SelectField("Esfuerzo", choices=[("bajo", "Bajo"), ("medio", "Medio"), ("alto", "Alto")], default="medio")
    enviar = SubmitField("Registrar actividad")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        from app.actividad.deportes import nombres_actividades
        self.deporte.choices = [(n, n) for n in nombres_actividades()]
