"""
Lógica de recuperación de contraseña (Función 3).

Se genera un código de 6 dígitos que caduca en 15 minutos. En la base de
datos solo se guarda su huella SHA-256 (nunca el código en claro).
"""
import hashlib
import secrets
from datetime import timedelta

from flask import current_app

from app.extensions import db
from app.models import CodigoRecuperacion
from app.utilidades import ahora


def _huella(usuario_id, codigo):
    """Huella SHA-256 del código, ligada al usuario y a la clave secreta de la app."""
    texto = f"{usuario_id}:{codigo}:{current_app.config['SECRET_KEY']}"
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()


def generar_codigo(usuario):
    """Invalida códigos anteriores, crea uno nuevo de 6 dígitos y lo devuelve en claro."""
    CodigoRecuperacion.query.filter_by(usuario_id=usuario.id, usado=False).update({"usado": True})
    codigo = f"{secrets.randbelow(1_000_000):06d}"
    minutos = current_app.config["CODIGO_RECUPERACION_MINUTOS"]
    db.session.add(CodigoRecuperacion(
        usuario_id=usuario.id,
        codigo_hash=_huella(usuario.id, codigo),
        expira=ahora() + timedelta(minutes=minutos),
    ))
    db.session.commit()
    return codigo


def consumir_codigo(usuario, codigo):
    """
    Verifica el código: debe coincidir, no estar usado y no haber caducado.
    Si es válido lo marca como usado y devuelve True.
    """
    registro = (CodigoRecuperacion.query
                .filter_by(usuario_id=usuario.id, usado=False)
                .order_by(CodigoRecuperacion.id.desc()).first())
    if registro is None or registro.expira < ahora():
        return False
    if not secrets.compare_digest(registro.codigo_hash, _huella(usuario.id, codigo)):
        return False
    registro.usado = True
    db.session.commit()
    return True
