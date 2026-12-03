from flask import Blueprint, render_template, request, flash

avatar_bp = Blueprint("avatar", __name__, url_prefix="/avatar")

@avatar_bp.route("/", methods=["GET", "POST"])
def inicio():
    seleccion = None
    if request.method == "POST":
        seleccion = {
            "cabello": request.form.get("cabello", "Predeterminado"),
            "color": request.form.get("color", "Predeterminado"),
            "accesorio": request.form.get("accesorio", "Ninguno"),
        }
        flash("Selección de avatar recibida. Conecta el guardado a tu perfil.", "success")
    return render_template("avatar/index.html", seleccion=seleccion)
