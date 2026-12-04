# aquí solamente creamos la instancia de la aplicación y de bootstrap y le indicamos que importamos las rutas
from flask import Flask
from flask_bootstrap import Bootstrap5

app = Flask(__name__)
bootstrap = Bootstrap5(app)

from proyecto.app import routes
# fin