"""
Guardado y verificación de contraseñas.

Por omisión la contraseña se guarda CIFRADA (hash scrypt): es la práctica segura,
porque si alguien accede a la base de datos no puede leer las claves.

Para DESARROLLO LOCAL existe un interruptor que guarda la contraseña "tal cual"
la escribió la persona, para poder verla en la base de datos:

    CLAVE_EN_CLARO=1   (en el archivo .env)

Ese modo se ignora automáticamente en Render y NO debe usarse con usuarios reales.
La verificación entiende ambos formatos, así que las cuentas creadas antes
(con hash) siguen funcionando aunque el interruptor cambie.
"""
import secrets

from flask import current_app
from werkzeug.security import check_password_hash, generate_password_hash

# Prefijos de los hashes que genera Werkzeug.
PREFIJOS_HASH = ("scrypt:", "pbkdf2:")


def en_claro_activo():
    """True si el modo de desarrollo "contraseña sin cifrar" está activado."""
    return bool(current_app.config.get("CLAVE_EN_CLARO"))


def preparar_clave(texto):
    """Devuelve el valor que se guarda en la base: el texto tal cual (modo desarrollo) o su hash."""
    if en_claro_activo():
        return texto
    return generate_password_hash(texto)


def verificar_clave(guardada, escrita):
    """Comprueba la contraseña escrita contra la guardada (en hash o sin cifrar)."""
    if not guardada or escrita is None:
        return False
    if guardada.startswith(PREFIJOS_HASH):
        return check_password_hash(guardada, escrita)
    # Guardada sin cifrar: comparación en tiempo constante.
    return secrets.compare_digest(guardada.encode("utf-8"), escrita.encode("utf-8"))
