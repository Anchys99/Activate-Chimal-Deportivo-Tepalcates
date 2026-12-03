"""
Extensiones de Flask creadas SIN aplicación.

Se inicializan después en create_app() (patrón "application factory"),
lo que evita importaciones circulares entre módulos.
"""
from flask_sqlalchemy import SQLAlchemy   # ORM para la base de datos
from flask_migrate import Migrate         # Migraciones (Flask-Migrate / Alembic)
from flask_wtf.csrf import CSRFProtect    # Protección CSRF en formularios

db = SQLAlchemy()
migrate = Migrate()
csrf = CSRFProtect()
