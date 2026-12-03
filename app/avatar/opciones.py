"""
Opciones válidas del avatar y utilidades para guardarlo (Función 14).

El avatar se dibuja en <canvas> con capas: piel, cabello, ropa y calzado.
Aquí se define qué estilos y colores existen, para que el servidor
valide lo que llega del navegador y nunca guarde datos arbitrarios.
El editor (avatar.js) construye sus botones a partir de este catálogo,
así que agregar un color aquí lo hace aparecer automáticamente.
"""
import json

from app.extensions import db
from app.models import Avatar
from app.utilidades import ahora

OPCIONES = {
    # Tonos de piel (los 3 últimos son nuevos)
    "piel": ["#f6d7bd", "#ecc19b", "#d9a574", "#b8794a", "#8a5a35", "#5e3c24",
             "#fbe5d3", "#c98f62", "#3f2818"],
    "cabello": {
        "estilos": ["corto", "largo", "rizado", "rapado", "coleta"],
        # 3 colores nuevos: pelirrojo, rubio claro y morado
        "colores": ["#2b1a14", "#5a3825", "#9c5a32", "#d6a84a", "#7b1e2e", "#9aa0a6",
                    "#c4452d", "#e9d6a8", "#4a2d6a"],
    },
    "ropa": {
        "estilos": ["playera", "sudadera", "deportiva"],
        # 3 colores nuevos: rojo deportivo, dorado y guinda oscuro
        "colores": ["#6b1f33", "#c9a27e", "#2f4858", "#3d7a5a", "#e8dfd0", "#222222",
                    "#CE1126", "#BC955C", "#4E1324"],
    },
    "calzado": {
        "estilos": ["tenis", "botines", "sandalias"],
        # 3 colores nuevos: rojo deportivo, dorado y blanco
        "colores": ["#222222", "#6b1f33", "#e8dfd0", "#c9a27e", "#2f4858",
                    "#CE1126", "#BC955C", "#FFFFFF"],
    },
}

# Avatar que se muestra a quien aún no ha personalizado el suyo.
PREDETERMINADO = {
    "piel": "#ecc19b",
    "cabello": {"estilo": "corto", "color": "#2b1a14"},
    "ropa": {"estilo": "deportiva", "color": "#6b1f33"},
    "calzado": {"estilo": "tenis", "color": "#222222"},
}

# Punto de partida según el sexo elegido en el registro (la persona puede cambiarlo todo).
PREDETERMINADO_POR_SEXO = {
    "femenino": {**PREDETERMINADO, "cabello": {"estilo": "largo", "color": "#5a3825"}},
    "masculino": {**PREDETERMINADO, "cabello": {"estilo": "corto", "color": "#2b1a14"}},
    "neutro": {**PREDETERMINADO, "cabello": {"estilo": "rizado", "color": "#9c5a32"}},
}


def predeterminado_para(sexo):
    """Devuelve el avatar inicial que corresponde al sexo indicado."""
    return PREDETERMINADO_POR_SEXO.get(sexo, PREDETERMINADO)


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


def cargar_configuracion(usuario_id, sexo=None):
    """Devuelve el avatar guardado del usuario o, si no tiene, el inicial según su sexo."""
    if usuario_id:
        registro = Avatar.query.filter_by(usuario_id=usuario_id).first()
        if registro:
            try:
                valido = validar(json.loads(registro.configuracion))
                if valido:
                    return valido
            except (ValueError, TypeError):
                pass
    return predeterminado_para(sexo)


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
