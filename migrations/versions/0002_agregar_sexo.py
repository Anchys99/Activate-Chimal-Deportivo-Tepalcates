"""Agrega el campo sexo (femenino / masculino / neutro) a usuarios

Revision ID: 0002_agregar_sexo
Revises: 0001_inicial
Create Date: 2026-12-01
"""
from alembic import op
import sqlalchemy as sa

revision = "0002_agregar_sexo"
down_revision = "0001_inicial"
branch_labels = None
depends_on = None


def upgrade():
    """
    Añade la columna 'sexo'. Los usuarios existentes quedan como 'neutro'.
    Es idempotente: si la app ya la agregó al arrancar (servicios/esquema.py), no la repite.
    """
    columnas = [c["name"] for c in sa.inspect(op.get_bind()).get_columns("usuarios")]
    if "sexo" in columnas:
        return
    with op.batch_alter_table("usuarios") as lote:   # batch: compatible con SQLite y PostgreSQL
        lote.add_column(sa.Column("sexo", sa.String(10), nullable=False, server_default="neutro"))


def downgrade():
    """Quita la columna 'sexo'."""
    with op.batch_alter_table("usuarios") as lote:
        lote.drop_column("sexo")
