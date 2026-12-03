"""
Opciones válidas del avatar y utilidades para guardarlo (Función 14).

El avatar se dibuja en <canvas> con capas: piel, cabello, ropa y calzado.
Aquí se define qué estilos y colores existen, para que el servidor
valide lo que llega del navegador y nunca guarde datos arbitrarios.
"""
import json

from app.extensions import db
from app.models import Avatar
from app.utilidades import ahora

# Catálogo (debe coincidir con static/js/avatar.js)
OPCIONES = {
    "piel": ["#f6d7bd", "#ecc19b", "#d9a574", "#b8794a", "#8a5a35", "#5e3c24"],
    "cabello": {
        "estilos": ["corto", "largo", "rizado", "rapado", "coleta"],
        "colores": ["#2b1a14", "#5a3825", "#9c5a32", "#d6a84a", "#7b1e2e", "#9aa0a6"],
    },
    "ropa": {
        "estilos": ["playera", "sudadera", "deportiva"],
        "colores": ["#6b1f33", "#c9a27e", "#2f4858", "#3d7a5a", "#e8dfd0", "#222222"],
    },
    "calzado": {
        "estilos": ["tenis", "botines", "sandalias"],
        "colores": ["#222222", "#6b1f33", "#e8dfd0", "#c9a27e", "#2f4858"],
    },
}

# Avatar que se muestra a quien aún no ha personalizado el suyo.
PREDETERMINADO = {
    "piel": "#ecc19b",
    "cabello": {"estilo": "corto", "color": "#2b1a14"},
    "ropa": {"estilo": "deportiva", "color": "#6b1f33"},
    "calzado": {"estilo": "tenis", "color": "#222222"},
}


def validar(datos):
    """
    Comprueba que `datos` tenga la forma y los valores del catálogo.
    Devuelve un diccionario limpio o None si algo no es válido.
    """
    try:
        limpio = {"piel": datos["piel"]}
        if limpio["piel"] not in OPCIONES["piel"]:
            return None
        for capa in ("cabello", "ropa", "calzado"):
            estilo = datos[capa]["estilo"]
            color = datos[capa]["color"]
            if estilo not in OPCIONES[capa]["estilos"] or color not in OPCIONES[capa]["colores"]:
                return None
            limpio[capa] = {"estilo": estilo, "color": color}
        return limpio
    except (KeyError, TypeError):
        return None


def cargar_configuracion(usuario_id):
    """Devuelve la configuración guardada del usuario o el avatar predeterminado."""
    if usuario_id:
        registro = Avatar.query.filter_by(usuario_id=usuario_id).first()
        if registro:
            try:
                valido = validar(json.loads(registro.configuracion))
                if valido:
                    return valido
            except (ValueError, TypeError):
                pass
    return PREDETERMINADO


def guardar_configuracion(usuario_id, configuracion):
    """Guarda (crea o actualiza) la configuración del avatar en la base de datos."""
    registro = Avatar.query.filter_by(usuario_id=usuario_id).first()
    texto = json.dumps(configuracion)
    if registro:
        registro.configuracion = texto
        registro.actualizado = ahora()
    else:
        db.session.add(Avatar(usuario_id=usuario_id, configuracion=texto))
    db.session.commit()
