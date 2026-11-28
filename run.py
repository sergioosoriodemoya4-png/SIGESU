"""Punto de entrada: `python run.py` para desarrollo; `flask --app run ...` para comandos."""
from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
