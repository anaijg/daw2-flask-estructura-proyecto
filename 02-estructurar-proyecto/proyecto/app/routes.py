# Importamos de flask el objeto render_template, que nos permite renderizar plantillas HTML y devolverlas como respuesta a las solicitudes HTTP. 
# Aquí están las vistas, es decir, qué responde cada URL. 
from flask import render_template
# Importamos la instancia de la aplicación Flask desde el módulo app para poder definir rutas y manejar solicitudes dentro de nuestra aplicación.
from app import app 
from flask import flash, redirect, url_for

from app.forms import LoginForm  # Importamos la clase LoginForm desde el módulo forms.py para poder usarla en nuestras rutas y vistas.

@app.route('/')  # Decorador que indica que la función index() manejará las solicitudes a la ruta raíz ('/')
def index():
    # Renderizamos la plantilla index.html y la devolvemos como respuesta a la solicitud HTTP.
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])  # Decorador que indica que la función login() manejará las solicitudes a la ruta '/login' y aceptará tanto solicitudes GET como POST.
def login():
    form = LoginForm()  # Creamos una instancia de la clase LoginForm para manejar el formulario de inicio de sesión.

    if form.validate_on_submit():
        # Si el formulario es válido y se ha enviado, procesamos los datos.
        flash('Inicio de sesión exitoso para el usuario {}.'.format(form.username.data), 'success')  # Mostramos un mensaje flash indicando que el inicio de sesión fue exitoso, incluyendo el nombre de usuario ingresado en el formulario.
        return redirect(url_for('index'))  # Redirigimos al usuario a la página principal después de un inicio de sesión exitoso.
    return render_template('login.html', form=form)  # Si el formulario no es válido o si es una solicitud GET, renderizamos la plantilla login.html y pasamos el formulario como contexto para que pueda ser mostrado en la página.


# para manejar el error 404 (página no encontrada)
@app.errorhandler(404) # decorador que indica que la función page_not_found() se ejecutará cuando se produzca un error 404
def page_not_found(error): # función que maneja el error 404
    return render_template('404.html'), 404 # renderiza la plantilla 404.html y la devuelve como respuesta al producirse un error 404, junto con el código de estado 404