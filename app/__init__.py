"""
Fábrica de la aplicación Activate + Chimal ("Muévete a tu ritmo").

create_app() construye la app de Flask, inicializa las extensiones,
registra los blueprints (un módulo por área de la lista de funciones)
y prepara los datos que todas las plantillas necesitan.
"""
import json
import os

from flask import Flask, redirect, render_template, session

from .config import Config
from .extensions import db, migrate, csrf
from .comandos import registrar_comandos


def create_app():
    """Crea y configura la aplicación Flask."""
    app = Flask(__name__)
    app.config.from_object(Config)

    # --- Extensiones ---
    db.init_app(app)
    migrate.init_app(app, db)   # habilita "flask db migrate / upgrade"
    csrf.init_app(app)

    # --- Blueprints (se importan aquí para evitar ciclos) ---
    from .usuarios.routes import usuarios
    from .actividad import actividad
    from .estadisticas import estadisticas
    from .comunidad import comunidad
    from .novedades import novedades
    from .avatar import avatar
    from .informacion import informacion
    from .personal import personal

    for blueprint in (usuarios, actividad, estadisticas, comunidad,
                      novedades, avatar, informacion, personal):
        app.register_blueprint(blueprint)

    # --- Base de datos de versiones anteriores: agrega columnas nuevas si faltan ---
    from .servicios.esquema import asegurar_columnas
    with app.app_context():
        asegurar_columnas(db)

    if app.config["CLAVE_EN_CLARO"]:
        app.logger.warning("CLAVE_EN_CLARO activo: las contraseñas se guardan SIN cifrar (solo desarrollo).")

    # --- Página de inicio: lleva al panel del usuario o a novedades ---
    @app.route("/")
    def inicio():
        if "usuario_id" in session:
            return redirect("/usuarios/")
        return redirect("/novedades/")

    # --- Datos disponibles en TODAS las plantillas ---
    @app.context_processor
    def datos_globales():
        """
        Inyecta el avatar del usuario (para verlo fuera del editor, Función 14)
        y la marca "yei" que activa la celebración tras registrar un avance.
        """
        from .avatar.opciones import cargar_configuracion
        from .utilidades import usuario_actual

        usuario = usuario_actual()
        configuracion = cargar_configuracion(usuario.id if usuario else None, usuario.sexo if usuario else None)
        return {
            "usuario_sesion": usuario,
            "avatar_json": json.dumps(configuracion),
            "yei": session.pop("yei", False),   # se consume al mostrarse una vez
            "clave_en_claro": app.config["CLAVE_EN_CLARO"],
        }

    # --- Imágenes opcionales (deportivo y deportes) ---
    @app.template_global()
    def imagen_de(base):
        """
        Busca static/img/<base>.(jpg|jpeg|png|webp) y devuelve su ruta relativa.
        Devuelve None si el archivo no existe: la plantilla muestra entonces un
        espacio reservado para que pongas la imagen sin tocar el código.
        """
        if not base or ".." in base or base.startswith("/"):
            return None
        for extension in ("jpg", "jpeg", "png", "webp"):
            if os.path.isfile(os.path.join(app.static_folder, "img", f"{base}.{extension}")):
                return f"img/{base}.{extension}"
        return None

    # --- Errores amigables ---
    @app.errorhandler(404)
    def no_encontrado(_error):
        return render_template("errores/404.html"), 404

    @app.errorhandler(500)
    def error_interno(error):
        """Error 500. Si la causa es la base de datos desactualizada, indica cómo arreglarla."""
        from sqlalchemy.exc import OperationalError, ProgrammingError
        db.session.rollback()
        original = getattr(error, "original_exception", None)
        pista = None
        if isinstance(original, (OperationalError, ProgrammingError)):
            pista = "La base de datos parece desactualizada. Ejecuta: python -m flask --app run db upgrade"
        return render_template("errores/500.html", pista=pista), 500

    registrar_comandos(app)
    return app
