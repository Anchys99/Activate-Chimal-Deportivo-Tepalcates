"""
Comandos de terminal (CLI de Flask).

    flask --app run sembrar-personal     -> crea las cuentas iniciales del personal
    flask --app run crear-personal       -> crea una cuenta nueva pidiendo la contraseña
"""
import click
from werkzeug.security import generate_password_hash

from .extensions import db
from .models import Personal, Usuario
from .servicios.claves import PREFIJOS_HASH, verificar_clave
from .servicios.semilla import sembrar


def registrar_comandos(app):
    """Registra los comandos personalizados en la aplicación."""

    @app.cli.command("sembrar-personal")
    def sembrar_personal():
        """Crea las cuentas del personal definidas en servicios/semilla.py."""
        creadas = sembrar()
        click.echo(f"Cuentas de personal creadas: {creadas}")

    @app.cli.command("probar-clave")
    @click.argument("correo")
    @click.option("--clave", prompt="Contraseña a probar", hide_input=True)
    def probar_clave(correo, clave):
        """
        Comprueba si una contraseña coincide con la guardada de un usuario.
        La base de datos guarda solo el HASH (por seguridad), no el texto escrito.
        """
        usuario = Usuario.query.filter_by(correo=correo.strip().lower()).first()
        if not usuario:
            click.echo("No existe un usuario con ese correo.")
            return
        es_hash = usuario.contraseña.startswith(PREFIJOS_HASH)
        click.echo("Guardado en la base: " + (usuario.contraseña[:28] + "… (hash cifrado)" if es_hash else "texto sin cifrar (modo desarrollo)"))
        click.echo("¿Coincide la contraseña escrita?  " +
                   ("SÍ, coincide." if verificar_clave(usuario.contraseña, clave) else "NO coincide."))

    @app.cli.command("probar-bd")
    def probar_bd():
        """Diagnóstico de la base de datos: conexión, SSL, tablas, migración y escritura de prueba."""
        from .servicios.diagnostico import ejecutar
        ejecutar(db.engine, click.echo)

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
