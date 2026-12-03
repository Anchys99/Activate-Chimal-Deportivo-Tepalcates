from flask import Blueprint, render_template, request, redirect, url_for, flash, session

personal_bp = Blueprint("personal", __name__, url_prefix="/personal")

@personal_bp.get("/")
def panel():
    # Conecta esta sección con tu sistema real de autenticación.
    if not session.get("usuario"):
        flash("Inicia sesión para entrar a tu espacio personal.", "info")
        return redirect(url_for("usuarios.login"))
    return render_template("personal/index.html", usuario=session.get("usuario"))

@personal_bp.route("/acceso", methods=["GET", "POST"])
def acceso():
    if request.method == "POST":
        correo = request.form.get("correo", "").strip()
        if not correo:
            flash("Escribe tu correo.", "warning")
        else:
            # Aquí debe validarse el usuario contra la base de datos.
            flash("Conecta este formulario con la autenticación de tu proyecto.", "info")
    return render_template("personal/acceso.html")

@personal_bp.get("/novedades")
def novedades_admin():
    if not session.get("usuario"):
        return redirect(url_for("usuarios.login"))
    return render_template("personal/novedades_admin.html")
