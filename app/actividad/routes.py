from flask import Blueprint, render_template, request, redirect, url_for, flash

actividad_bp = Blueprint("actividad", __name__, url_prefix="/actividad")

DEPORTES = ["Caminata", "Ciclismo", "Fútbol", "Básquetbol", "Baile"]
RETOS = [
    {"nombre": "Muévete cada día", "descripcion": "Registra una actividad diaria."},
    {"nombre": "Reto de constancia", "descripcion": "Cumple tu objetivo semanal."},
]

@actividad_bp.get("/")
def inicio():
    return render_template("actividad/index.html", deportes=DEPORTES, retos=RETOS)

@actividad_bp.route("/deportes", methods=["GET", "POST"])
def deportes():
    if request.method == "POST":
        deporte = request.form.get("deporte", "").strip()
        if deporte:
            flash(f"Seleccionaste: {deporte}", "success")
        else:
            flash("Selecciona un deporte.", "warning")
        return redirect(url_for("actividad.deportes"))
    return render_template("actividad/deportes.html", deportes=DEPORTES)

@actividad_bp.route("/objetivos", methods=["GET", "POST"])
def objetivos():
    if request.method == "POST":
        nombre = request.form.get("objetivo", "").strip()
        if nombre:
            flash("Objetivo registrado como ejemplo. Conecta el guardado a tu base de datos.", "success")
        else:
            flash("Escribe tu objetivo.", "warning")
    return render_template("actividad/objetivos.html")

@actividad_bp.get("/retos")
def retos():
    return render_template("actividad/retos.html", retos=RETOS)

@actividad_bp.route("/pasos", methods=["GET", "POST"])
def pasos():
    total = None
    if request.method == "POST":
        try:
            total = max(0, int(request.form.get("cantidad", "0")))
        except ValueError:
            flash("Escribe una cantidad válida.", "warning")
    return render_template("actividad/pasos.html", total=total)
