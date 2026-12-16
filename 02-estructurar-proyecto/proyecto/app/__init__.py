# incluye todo lo necesario para que la aplicación funcione correctamente
from flask import Flask
from flask_bootstrap import Bootstrap5
from config import Config

# Creamos una instancia de la clase Flask y le pasamos el nombre del módulo actual como argumento. Esto permite que Flask sepa dónde buscar los archivos de la aplicación, como las plantillas (templates) y los archivos estáticos.
app = Flask(__name__)
app.config.from_object(Config)

# Creamos una instancia de la extensión Bootstrap5 y la inicializamos con la aplicación Flask
bootstrap = Bootstrap5(app)

# Tenemos las rutas en el fichero routes.py, por lo que importamos el módulo routes para que Flask pueda registrar las rutas definidas en él.
from app import routes 