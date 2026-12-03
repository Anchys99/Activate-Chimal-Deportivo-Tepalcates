"""
Punto de entrada de la aplicación Activate + Chimal.

- Desarrollo local:  python run.py
- Producción (Render):  gunicorn run:app
"""
from app import create_app

# Instancia de la aplicación; gunicorn busca esta variable llamada "app".
app = create_app()

if __name__ == "__main__":
    # debug=True solo para desarrollo; en Render lo ejecuta gunicorn.
    app.run(debug=True)
