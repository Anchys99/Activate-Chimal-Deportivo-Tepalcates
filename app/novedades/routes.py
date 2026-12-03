from flask import Blueprint, render_template

novedades_bp = Blueprint("novedades", __name__, url_prefix="/novedades")

# Sustituye estos ejemplos por consultas a tu base de datos.
NOVEDADES = [
    {"titulo": "Bienvenido a Activate Chimal", "texto": "Conoce las actividades y novedades de la comunidad.", "fecha": "Hoy"},
    {"titulo": "Nuevo reto semanal", "texto": "Establece una meta personal y registra tu avance.", "fecha": "Esta semana"},
]

@novedades_bp.get("/")
def inicio():
    return render_template("novedades/index.html", novedades=NOVEDADES)
