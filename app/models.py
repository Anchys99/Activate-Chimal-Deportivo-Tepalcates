"""
Modelos de la base de datos (SQLAlchemy).

Tablas: usuarios, actividades, pasos, progreso_reto, avatares,
codigos_recuperacion, mensajes, novedades y personal.
Las migraciones se administran con Flask-Migrate (carpeta /migrations).
"""
from .extensions import db
from .utilidades import ahora


class Usuario(db.Model):
    """Persona registrada en la aplicación (Funciones 1 y 4)."""

    __tablename__ = "usuarios"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    apellidos = db.Column(db.String(150), nullable=False)
    correo = db.Column(db.String(150), unique=True, nullable=False)
    contraseña = db.Column(db.String(255), nullable=False)   # siempre HASH, nunca texto plano
    edad = db.Column(db.Integer, nullable=True)
    peso = db.Column(db.Float, nullable=True)                # kilogramos
    estatura = db.Column(db.Float, nullable=True)            # metros
    objetivo = db.Column(db.String(200), nullable=True)      # clave: bajar_peso, ganar_masa, mantenerse_activo
    frecuencia = db.Column(db.String(10), default="media", nullable=False)  # baja / media / alta
    sexo = db.Column(db.String(10), default="neutro", nullable=False)       # femenino / masculino / neutro
    creado = db.Column(db.DateTime, default=ahora, nullable=False)


class Actividad(db.Model):
    """Actividad física registrada por un usuario (Función 8)."""

    __tablename__ = "actividades"

    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"), nullable=False)
    actividad = db.Column(db.String(100), nullable=False)    # p. ej. "Correr"
    tiempo = db.Column(db.Integer, nullable=False)           # minutos
    distancia = db.Column(db.Float, nullable=True)           # kilómetros
    calorias = db.Column(db.Float, nullable=True)            # estimadas con valores MET
    esfuerzo = db.Column(db.String(20), nullable=True)       # bajo / medio / alto
    fecha = db.Column(db.DateTime, default=ahora, nullable=False)


class Pasos(db.Model):
    """Pasos acumulados en un día (Función 9). Una fila por usuario y día."""

    __tablename__ = "pasos"
    __table_args__ = (db.UniqueConstraint("usuario_id", "fecha", name="uq_pasos_usuario_fecha"),)

    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"), nullable=False)
    fecha = db.Column(db.Date, nullable=False)
    cantidad = db.Column(db.Integer, default=0, nullable=False)


class ProgresoReto(db.Model):
    """Repeticiones acumuladas por ejercicio del reto diario (Función 7)."""

    __tablename__ = "progreso_reto"

    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"), nullable=False)
    fecha = db.Column(db.Date, nullable=False)
    ejercicio = db.Column(db.String(100), nullable=False)
    repeticiones = db.Column(db.Integer, default=0, nullable=False)


class Avatar(db.Model):
    """
    Personalización del avatar (Función 14 y mejora futura 4).
    La configuración (piel, cabello, ropa, calzado) se guarda como JSON en texto.
    """

    __tablename__ = "avatares"

    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"), unique=True, nullable=False)
    configuracion = db.Column(db.Text, nullable=False)
    actualizado = db.Column(db.DateTime, default=ahora, nullable=False)


class CodigoRecuperacion(db.Model):
    """Código de 6 dígitos para recuperar la contraseña (Función 3)."""

    __tablename__ = "codigos_recuperacion"

    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"), nullable=False)
    codigo_hash = db.Column(db.String(128), nullable=False)  # SHA-256, nunca el código en claro
    expira = db.Column(db.DateTime, nullable=False)          # ahora + 15 minutos
    usado = db.Column(db.Boolean, default=False, nullable=False)


class Mensaje(db.Model):
    """Mensaje enviado desde el formulario de contacto (Función 16)."""

    __tablename__ = "mensajes"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    correo = db.Column(db.String(150), nullable=False)
    asunto = db.Column(db.String(150), nullable=False)
    mensaje = db.Column(db.Text, nullable=False)
    fecha = db.Column(db.DateTime, default=ahora, nullable=False)
    leido = db.Column(db.Boolean, default=False, nullable=False)


class Novedad(db.Model):
    """Noticia, evento o consejo deportivo publicado por el personal (Funciones 12, 20, 21)."""

    __tablename__ = "novedades"

    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(150), nullable=False)
    descripcion = db.Column(db.Text, nullable=False)
    tipo = db.Column(db.String(50), nullable=False)          # noticia / evento / torneo / consejo
    fecha_evento = db.Column(db.DateTime, nullable=True)
    lugar = db.Column(db.String(150), nullable=True)
    estado = db.Column(db.String(20), default="publicada", nullable=False)  # publicada / borrador / archivada
    fecha_publicacion = db.Column(db.DateTime, default=ahora, nullable=False)


class Personal(db.Model):
    """Cuenta del personal autorizado (Función 19). Sus claves nunca se guardan en claro."""

    __tablename__ = "personal"

    id = db.Column(db.Integer, primary_key=True)
    usuario = db.Column(db.String(80), unique=True, nullable=False)
    nombre_completo = db.Column(db.String(120), nullable=True)
    rol = db.Column(db.String(120), nullable=True)
    contrasena_hash = db.Column(db.String(255), nullable=False)
    activo = db.Column(db.Boolean, default=True, nullable=False)
