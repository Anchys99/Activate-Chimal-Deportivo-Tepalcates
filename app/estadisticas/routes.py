from flask import Blueprint, render_template

estadisticas_bp = Blueprint("estadisticas", __name__, url_prefix="/estadisticas")

@estadisticas_bp.get("/")
def inicio():
    # Valores ilustrativos; reemplázalos por datos del usuario autenticado.
    resumen = {"actividades": 0, "minutos": 0, "pasos": 0, "objetivos": 0}
    return render_template("estadisticas/index.html", resumen=resumen)
