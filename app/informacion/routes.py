from flask import Blueprint, render_template

informacion_bp = Blueprint("informacion", __name__, url_prefix="/informacion")

@informacion_bp.get("/")
def inicio():
    return render_template("informacion/index.html")
