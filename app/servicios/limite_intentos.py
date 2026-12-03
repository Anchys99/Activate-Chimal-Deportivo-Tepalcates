"""
Límite de intentos de inicio de sesión (mejora futura 3).

Tras INTENTOS_MAXIMOS_LOGIN fallos seguidos con la misma clave (correo o
usuario) se bloquea el acceso BLOQUEO_LOGIN_MINUTOS minutos.
Los datos viven en memoria del proceso: suficiente para el proyecto escolar.
"""
from datetime import timedelta

from flask import current_app

from app.utilidades import ahora

# clave -> {"fallos": int, "hasta": datetime | None}
_registro = {}


def minutos_restantes(clave):
    """Devuelve cuántos minutos faltan para desbloquear la clave (0 si no está bloqueada)."""
    datos = _registro.get(clave)
    if not datos or not datos["hasta"]:
        return 0
    restante = (datos["hasta"] - ahora()).total_seconds()
    if restante <= 0:
        _registro.pop(clave, None)   # el bloqueo ya terminó
        return 0
    return int(restante // 60) + 1


def registrar_fallo(clave):
    """Suma un intento fallido; bloquea si se alcanza el máximo."""
    cfg = current_app.config
    datos = _registro.setdefault(clave, {"fallos": 0, "hasta": None})
    datos["fallos"] += 1
    if datos["fallos"] >= cfg["INTENTOS_MAXIMOS_LOGIN"]:
        datos["hasta"] = ahora() + timedelta(minutes=cfg["BLOQUEO_LOGIN_MINUTOS"])
        datos["fallos"] = 0


def limpiar(clave):
    """Borra los fallos tras un inicio de sesión correcto."""
    _registro.pop(clave, None)
