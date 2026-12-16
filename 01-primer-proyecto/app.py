# importamos la clase Flask que está en el paquete flask (después de instalar flask)
from flask import Flask
# para cargar los ficheros de template tenemos que importar esto:
from flask import render_template
# para utilizar bootstrap tenemos que importarlo (después de instalar bootstrap-flask)
from flask_bootstrap import Bootstrap5

app = Flask(__name__) # creamos una instancia de Flask pasándole el módulo actual
# tras instalar bootstrap-flask e importarlo, creamos un objeto bootstrap
bootstrap = Bootstrap5(app)

#creamos las rutas
@app.route('/')
@app.route('/home')
def home(): 
    return render_template('index.html')

# cómo ponemos una ruta parametrizada (en esta caso el parámetro es username, sera una ruta diferente según el nombre de usuario)
@app.route('/user/<username>')
def user(username):
    return render_template('user.html', username=username)

@app.errorhandler(404)
def page_not_found(error):
    return render_template('404.html'), 404


if __name__ == '__main__':
    app.run(debug=True)