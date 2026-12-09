# aquí solamente creamos la instancia de la aplicación y de bootstrap y le indicamos que importamos las rutas
from flask import Flask
from flask_bootstrap import Bootstrap5
from config import Config

app = Flask(__name__)
app.config.from_object(Config) # lo añadimos para que utilice la configuración indicada en config.py

bootstrap = Bootstrap5(app)

from . import routes
# fin