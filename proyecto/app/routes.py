from flask import render_template
from app import app
from app.forms import LoginForm 

# creamos las rutas para renderizar y mostrar los ficheros html (las vistas)
@app.route('/')
def index():
    return render_template('index.html')

# ruta para acceder a la página de login con el formulario de login
@app.route('/login', methods=['GET', 'POST'])
def login():
    # ojo, aquí tenemos que importarle la clase con las variables del formulario
    # creamos el objeto 
    formulario = LoginForm()
    return render_template('login.html', form=formulario)