from flask import Blueprint, render_template, request, redirect, url_for, flash

comunidad_bp = Blueprint("comunidad", __name__, url_prefix="/comunidad")
PUBLICACIONES = []

@comunidad_bp.route("/", methods=["GET", "POST"])
def inicio():
    if request.method == "POST":
        texto = request.form.get("texto", "").strip()
        if texto:
            PUBLICACIONES.insert(0, {"texto": texto, "autor": "Usuario"})
            flash("Publicación agregada en esta sesión.", "success")
        else:
            flash("Escribe algo antes de publicar.", "warning")
        return redirect(url_for("comunidad.inicio"))
    return render_template("comunidad/index.html", publicaciones=PUBLICACIONES)
