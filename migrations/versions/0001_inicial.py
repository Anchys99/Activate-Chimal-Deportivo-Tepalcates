"""Esquema inicial de Activate + Chimal

Revision ID: 0001_inicial
Revises:
Create Date: 2026-11-30
"""
from alembic import op
import sqlalchemy as sa

revision = "0001_inicial"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    """Crea todas las tablas del proyecto."""
    op.create_table(
        "usuarios",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("nombre", sa.String(100), nullable=False),
        sa.Column("apellidos", sa.String(150), nullable=False),
        sa.Column("correo", sa.String(150), nullable=False, unique=True),
        sa.Column("contraseña", sa.String(255), nullable=False),
        sa.Column("edad", sa.Integer(), nullable=True),
        sa.Column("peso", sa.Float(), nullable=True),
        sa.Column("estatura", sa.Float(), nullable=True),
        sa.Column("objetivo", sa.String(200), nullable=True),
        sa.Column("frecuencia", sa.String(10), nullable=False, server_default="media"),
        sa.Column("creado", sa.DateTime(), nullable=False),
    )
    op.create_table(
        "actividades",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("usuario_id", sa.Integer(), sa.ForeignKey("usuarios.id"), nullable=False),
        sa.Column("actividad", sa.String(100), nullable=False),
        sa.Column("tiempo", sa.Integer(), nullable=False),
        sa.Column("distancia", sa.Float(), nullable=True),
        sa.Column("calorias", sa.Float(), nullable=True),
        sa.Column("esfuerzo", sa.String(20), nullable=True),
        sa.Column("fecha", sa.DateTime(), nullable=False),
    )
    op.create_table(
        "pasos",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("usuario_id", sa.Integer(), sa.ForeignKey("usuarios.id"), nullable=False),
        sa.Column("fecha", sa.Date(), nullable=False),
        sa.Column("cantidad", sa.Integer(), nullable=False, server_default="0"),
        sa.UniqueConstraint("usuario_id", "fecha", name="uq_pasos_usuario_fecha"),
    )
    op.create_table(
        "progreso_reto",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("usuario_id", sa.Integer(), sa.ForeignKey("usuarios.id"), nullable=False),
        sa.Column("fecha", sa.Date(), nullable=False),
        sa.Column("ejercicio", sa.String(100), nullable=False),
        sa.Column("repeticiones", sa.Integer(), nullable=False, server_default="0"),
    )
    op.create_table(
        "avatares",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("usuario_id", sa.Integer(), sa.ForeignKey("usuarios.id"), nullable=False, unique=True),
        sa.Column("configuracion", sa.Text(), nullable=False),
        sa.Column("actualizado", sa.DateTime(), nullable=False),
    )
    op.create_table(
        "codigos_recuperacion",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("usuario_id", sa.Integer(), sa.ForeignKey("usuarios.id"), nullable=False),
        sa.Column("codigo_hash", sa.String(128), nullable=False),
        sa.Column("expira", sa.DateTime(), nullable=False),
        sa.Column("usado", sa.Boolean(), nullable=False, server_default=sa.false()),
    )
    op.create_table(
        "mensajes",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("nombre", sa.String(100), nullable=False),
        sa.Column("correo", sa.String(150), nullable=False),
        sa.Column("asunto", sa.String(150), nullable=False),
        sa.Column("mensaje", sa.Text(), nullable=False),
        sa.Column("fecha", sa.DateTime(), nullable=False),
        sa.Column("leido", sa.Boolean(), nullable=False, server_default=sa.false()),
    )
    op.create_table(
        "novedades",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("titulo", sa.String(150), nullable=False),
        sa.Column("descripcion", sa.Text(), nullable=False),
        sa.Column("tipo", sa.String(50), nullable=False),
        sa.Column("fecha_evento", sa.DateTime(), nullable=True),
        sa.Column("lugar", sa.String(150), nullable=True),
        sa.Column("estado", sa.String(20), nullable=False, server_default="publicada"),
        sa.Column("fecha_publicacion", sa.DateTime(), nullable=False),
    )
    op.create_table(
        "personal",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("usuario", sa.String(80), nullable=False, unique=True),
        sa.Column("nombre_completo", sa.String(120), nullable=True),
        sa.Column("rol", sa.String(120), nullable=True),
        sa.Column("contrasena_hash", sa.String(255), nullable=False),
        sa.Column("activo", sa.Boolean(), nullable=False, server_default=sa.true()),
    )


def downgrade():
    """Elimina las tablas en orden inverso a su creación."""
    for tabla in ("personal", "novedades", "mensajes", "codigos_recuperacion",
                  "avatares", "progreso_reto", "pasos", "actividades", "usuarios"):
        op.drop_table(tabla)
