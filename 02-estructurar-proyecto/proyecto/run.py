# Importamos la instancia de la aplicación Flask desde el módulo app (que es __init__.py)
from app import app

if __name__ == '__main__':
    app.run(debug=True, port=5001)