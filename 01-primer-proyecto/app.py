from flask import Flask, render_template
from flask_bootstrap import Bootstrap5

app = Flask(__name__)
bootstrap = Bootstrap5(app)  # conectamos Bootstrap 5 con nuestra aplicación

@app.route('/')
@app.route('/home')
def home():
    return render_template('index.html')

# Ruta con parámetro: /user/ana, /user/pepe...
@app.route('/user/<username>')
def user(username):
    return render_template('user.html', username=username)

# Pasamos una lista de diccionarios para recorrerla en la plantilla
@app.route('/notas')
def notas():
    modulos = [
        {'nombre': 'Redes', 'nota': 8},
        {'nombre': 'Bases de datos', 'nota': 4},
        {'nombre': 'Programación', 'nota': 9},
    ]
    return render_template('notas.html', modulos=modulos)

# Se ejecuta cuando la URL pedida no existe
@app.errorhandler(404)
def page_not_found(error):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(debug=True)