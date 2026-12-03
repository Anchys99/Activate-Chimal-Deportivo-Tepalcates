"""
Semilla del personal autorizado (Funciones 19 a 21).

Aquí solo se guardan los HASH de las contraseñas, nunca el texto plano.
Las claves en texto claro se entregan al equipo por separado.

Uso:
    flask --app run sembrar-personal

El comando es idempotente: si la cuenta ya existe, no la duplica.
"""
from app.extensions import db
from app.models import Personal

# (usuario, nombre completo, rol, hash de la contraseña)
PERSONAL_INICIAL = [
    ('coordinacion', 'Coordinación general', 'Administración total de novedades y mensajes',
     'scrypt:32768:8:1$AhhsQnuxkiG4KZAY$08711ac5464590dd7c72a401a2dc664b00019d13fc9fe801cac9c90d30c300de5d2588a3faa0611d7ee14e7dd09613e427af691fc80a9288bbbf8e45e4b86e4e'),
    ('entrenador', 'Entrenador deportivo', 'Publica novedades y consejos deportivos',
     'scrypt:32768:8:1$JFrhQwfoJCN2m273$999baedae32efafa1ce7299f08795680947ac7b74ef5a8812b4501b1f4d465a99008e101fdfb073329e012716a921cd502d83030151906522e1f843bdf362084'),
    ('difusion', 'Difusión y comunidad', 'Publica noticias y atiende mensajes de contacto',
     'scrypt:32768:8:1$KT82oFo3i1EFKoqL$04f5aecaf13dfd68772728f3f06d91ce9092130f87e26a63784042de028baa517c14e4a9e0aac2c1f4256fdd374f843cb41ac2cf61472c32ff8138bd8c867556'),
]


def sembrar():
    """Crea las cuentas del personal que aún no existan y devuelve cuántas creó."""
    creadas = 0
    for usuario, nombre, rol, hash_contrasena in PERSONAL_INICIAL:
        if Personal.query.filter_by(usuario=usuario).first():
            continue
        db.session.add(Personal(
            usuario=usuario,
            nombre_completo=nombre,
            rol=rol,
            contrasena_hash=hash_contrasena,
            activo=True,
        ))
        creadas += 1
    db.session.commit()
    return creadas
