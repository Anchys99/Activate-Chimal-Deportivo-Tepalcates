ACTIVATE_CHIMAL - archivos base para completar secciones vacías
==============================================================

Estos archivos son una plantilla inicial basada en la estructura de las capturas.
No reemplazan run.py, config.py, extensions.py, models.py ni los servicios que ya
aparecen como código. Antes de copiar, conserva una copia de seguridad del proyecto.

REQUISITOS
- Python 3.10+
- Flask

INSTALACIÓN
1. Descomprime este paquete dentro de la carpeta raíz activate_chimal.
2. Copia únicamente los archivos que realmente estén vacíos o no existan.
3. Instala Flask si aún no está instalado: pip install Flask
4. Integra los blueprints en tu app/__init__.py (ejemplo abajo).
5. Ajusta el nombre del paquete/importaciones si tu proyecto usa otra estructura.

INTEGRACIÓN DE BLUEPRINTS
Dentro de la función create_app() de app/__init__.py, después de crear `app`:

    from app.novedades.routes import novedades_bp
    from app.personal.routes import personal_bp
    from app.actividad.routes import actividad_bp
    from app.estadisticas.routes import estadisticas_bp
    from app.comunidad.routes import comunidad_bp
    from app.avatar.routes import avatar_bp
    from app.informacion.routes import informacion_bp

    app.register_blueprint(novedades_bp)
    app.register_blueprint(personal_bp)
    app.register_blueprint(actividad_bp)
    app.register_blueprint(estadisticas_bp)
    app.register_blueprint(comunidad_bp)
    app.register_blueprint(avatar_bp)
    app.register_blueprint(informacion_bp)

NOTAS
- Los datos de ejemplo se guardan en memoria: se reinician al reiniciar el servidor.
- Para producción, conecta las rutas a tus modelos y base de datos existentes.
- El inicio de sesión y los permisos deben conectarse a tu módulo real de usuarios.
- No se incluyen ni modifican servicios/correo, limite_intentos o avatar_storage,
  porque en la captura aparecen como código.
