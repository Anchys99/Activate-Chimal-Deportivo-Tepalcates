"""
Administración de novedades deportivas (Funciones 20 y 21):
crear, editar, publicar, archivar y eliminar.
"""
from app.extensions import db
from app.models import Novedad

TIPOS = ["noticia", "evento", "torneo", "consejo"]
ESTADOS = ["publicada", "borrador", "archivada"]


def listar(estado=None):
    """Todas las novedades (más recientes primero); opcionalmente filtradas por estado."""
    consulta = Novedad.query
    if estado in ESTADOS:
        consulta = consulta.filter_by(estado=estado)
    return consulta.order_by(Novedad.fecha_publicacion.desc()).all()


def obtener(novedad_id):
    """Busca una novedad por id."""
    return db.session.get(Novedad, novedad_id)


def contar_por_estado():
    """Diccionario {estado: cantidad} para el panel."""
    return {estado: Novedad.query.filter_by(estado=estado).count() for estado in ESTADOS}


def guardar(form, novedad=None):
    """Crea una novedad nueva o actualiza la indicada con los datos del formulario."""
    if novedad is None:
        novedad = Novedad()
        db.session.add(novedad)
    novedad.titulo = form.titulo.data.strip()
    novedad.descripcion = form.descripcion.data.strip()
    novedad.tipo = form.tipo.data
    novedad.estado = form.estado.data
    novedad.lugar = (form.lugar.data or "").strip() or None
    novedad.fecha_evento = form.fecha_evento.data
    db.session.commit()
    return novedad


def cambiar_estado(novedad, estado):
    """Publica, archiva o devuelve a borrador una novedad."""
    if estado in ESTADOS:
        novedad.estado = estado
        db.session.commit()


def eliminar(novedad):
    """Borra definitivamente una novedad."""
    db.session.delete(novedad)
    db.session.commit()
