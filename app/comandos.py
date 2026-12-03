"""
Comandos de terminal (CLI de Flask).

    flask --app run sembrar-personal     -> crea las cuentas iniciales del personal
    flask --app run crear-personal       -> crea una cuenta nueva pidiendo la contraseña
"""
import click
from werkzeug.security import generate_password_hash

from .extensions import db
from .models import Personal
from .servicios.semilla import sembrar


def registrar_comandos(app):
    """Registra los comandos personalizados en la aplicación."""

    @app.cli.command("sembrar-personal")
    def sembrar_personal():
        """Crea las cuentas del personal definidas en servicios/semilla.py."""
        creadas = sembrar()
        click.echo(f"Cuentas de personal creadas: {creadas}")

    @app.cli.command("crear-personal")
    @click.argument("usuario")
    @click.option("--nombre", default="", help="Nombre completo")
    @click.option("--rol", default="Personal", help="Rol dentro del equipo")
    @click.password_option()
    def crear_personal(usuario, nombre, rol, password):
        """Crea una cuenta nueva del personal."""
        if Personal.query.filter_by(usuario=usuario).first():
            click.echo("Ese usuario ya existe.")
            return
        db.session.add(Personal(
            usuario=usuario, nombre_completo=nombre, rol=rol,
            contrasena_hash=generate_password_hash(password), activo=True,
        ))
        db.session.commit()
        click.echo(f"Cuenta '{usuario}' creada.")
