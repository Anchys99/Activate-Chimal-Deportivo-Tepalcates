"""
Configuración de la aplicación.

Todos los valores sensibles se leen de variables de entorno para no
publicarlos en GitHub. En desarrollo se pueden poner en un archivo ".env".
"""
import os

try:
    # Carga el archivo .env si existe (solo desarrollo).
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:  # pragma: no cover - python-dotenv es opcional
    pass


class Config:
    """Valores de configuración que Flask lee con app.config.from_object()."""

    # Clave para firmar sesiones y tokens CSRF. En producción DEBE venir del entorno.
    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "clave-solo-para-desarrollo-cambiar-en-produccion"
    )

    # Base de datos: PostgreSQL en Render, SQLite en local.
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        "sqlite:///activate_chimal.db"
    )

    # Render a veces entrega "postgres://", pero SQLAlchemy exige "postgresql://".
    if SQLALCHEMY_DATABASE_URI.startswith("postgres://"):
        SQLALCHEMY_DATABASE_URI = SQLALCHEMY_DATABASE_URI.replace(
            "postgres://", "postgresql://", 1
        )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # Reconecta automáticamente si la conexión a la base se durmió. Neon (PostgreSQL en la nube)
    # suspende el servidor tras un rato sin uso: se verifica cada conexión antes de usarla y se
    # renuevan las conexiones cada 5 minutos.
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True, "pool_recycle": 300}

    # Cookies de sesión más seguras.
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = bool(os.environ.get("RENDER"))  # HTTPS en Render

    # Correo (Función 3 / mejora futura 2). Si falta MAIL_SERVER se usa modo demostración.
    MAIL_SERVER = os.environ.get("MAIL_SERVER")
    MAIL_PORT = int(os.environ.get("MAIL_PORT", "587"))
    MAIL_USERNAME = os.environ.get("MAIL_USERNAME")
    MAIL_PASSWORD = os.environ.get("MAIL_PASSWORD")
    MAIL_REMITENTE = os.environ.get("MAIL_REMITENTE", MAIL_USERNAME)

    # SOLO DESARROLLO: guarda la contraseña tal como se escribe (sin cifrar). Se ignora en Render.
    # Actívalo con CLAVE_EN_CLARO=1 en el archivo .env. Ver app/servicios/claves.py.
    CLAVE_EN_CLARO = os.environ.get("CLAVE_EN_CLARO", "0") == "1" and not os.environ.get("RENDER")

    # Parámetros de negocio del proyecto.
    META_PASOS_DIARIOS = 6000          # Función 9
    META_MINUTOS_SEMANALES = 150       # Recomendación de la Secretaría de Salud / OMS
    CODIGO_RECUPERACION_MINUTOS = 15   # Función 3: el código caduca en 15 minutos
    INTENTOS_MAXIMOS_LOGIN = 5         # Mejora futura 3
    BLOQUEO_LOGIN_MINUTOS = 5
