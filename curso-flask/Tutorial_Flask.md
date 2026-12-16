# Tutorial de Flask: de «Hola mundo» a la base de datos

En este tutorial vas a construir tres proyectos pequeños, cada uno apoyado en lo aprendido en el anterior:

| Parte | Proyecto | Qué aprendes |
|---|---|---|
| 1 | `01-primer-proyecto` | Entorno virtual, rutas y primera plantilla |
| 2 | (el mismo) | **Jinja2: cómo se mezcla Python con HTML** |
| 3 | `02-estructurar-proyecto` | Organizar el código en ficheros y crear formularios |
| 4 | `03-base-de-datos` | Guardar y consultar datos con SQLite y SQLAlchemy |

Al final tienes una [chuleta de Jinja2](#anexo-a-chuleta-de-jinja2) y una [tabla de errores frecuentes](#anexo-b-errores-frecuentes).

**Cómo leerlo.** El icono 📄 indica el contenido **completo** de un fichero: puedes copiarlo tal cual. El icono ✏️ indica solo un **fragmento**, para explicar algo.

**Qué necesitas:** Python 3.10 o superior, Visual Studio Code con la extensión de Python, y nociones básicas de Python y HTML.

---

## Índice

- [Parte 1. El primer proyecto](#parte-1-el-primer-proyecto)
- [Parte 2. Jinja2: Python dentro del HTML](#parte-2-jinja2-python-dentro-del-html)
- [Parte 3. Estructurar el proyecto y crear formularios](#parte-3-estructurar-el-proyecto-y-crear-formularios)
- [Parte 4. Bases de datos con Flask](#parte-4-bases-de-datos-con-flask)
- [Anexo A. Chuleta de Jinja2](#anexo-a-chuleta-de-jinja2)
- [Anexo B. Errores frecuentes](#anexo-b-errores-frecuentes)

---

# Parte 1. El primer proyecto

**Flask** es un *framework* de Python para crear aplicaciones web. Su trabajo se resume así:

```text
Navegador                         Flask (tu programa Python)
   |                                        |
   |  1. Pide una URL: /home                |
   | -------------------------------------> |  2. Busca qué función atiende /home
   |                                        |  3. Ejecuta esa función
   |  4. Recibe HTML y lo muestra           |
   | <------------------------------------- |
```

## 1.1. Crear la carpeta y el entorno virtual

Un **entorno virtual** es una carpeta con su propia copia de Python y sus propias librerías. Conviene crear uno por proyecto, para que las versiones de un proyecto no estropeen las de otro.

1. Crea una carpeta llamada `01-primer-proyecto` y ábrela en VS Code.
2. Abre un terminal (menú *Terminal > Nuevo terminal*).
3. Crea el entorno:

```powershell
python -m venv entorno
```

4. Actívalo:

```powershell
.\entorno\Scripts\activate
```

En Linux o macOS se activa con `source entorno/bin/activate`.

Sabrás que está activo porque el terminal muestra su nombre al principio de la línea:

```text
(entorno) PS C:\...\01-primer-proyecto>
```

> **Si PowerShell dice que la ejecución de scripts está deshabilitada**, ejecuta esto y vuelve a activar el entorno. Solo afecta a la ventana de terminal actual:
>
> ```powershell
> Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
> ```

> **Importante:** hay que activar el entorno **cada vez** que abras un terminal nuevo. Si no ves `(entorno)`, no está activo.

## 1.2. Instalar Flask

Con el entorno activo:

```powershell
pip install flask
```

Si `pip` avisa de que hay una versión nueva, puedes actualizarlo:

```powershell
python -m pip install --upgrade pip
```

## 1.3. Hola, mundo

Crea una carpeta `hola_mundo` **al lado** de `entorno` (no dentro) y, en ella, un fichero `app.py`:

```text
01-primer-proyecto/
├── entorno/          <- no se toca
└── hola_mundo/
    └── app.py
```

📄 **`hola_mundo/app.py`**

```python
# Importamos la clase Flask desde el paquete flask
from flask import Flask

# Creamos la aplicación. __name__ es el nombre del módulo actual:
# Flask lo usa para saber dónde buscar las plantillas y demás ficheros
app = Flask(__name__)

# Asociamos la URL /home a la función que hay justo debajo
@app.route('/home')
def home():
    return 'Hola mundo'  # lo que se devuelve es lo que recibe el navegador

# Solo se cumple si ejecutamos este fichero directamente (no si se importa)
if __name__ == '__main__':
    app.run(debug=True)
```

Entra en la carpeta y ejecútalo:

```powershell
cd hola_mundo
python app.py
```

El terminal mostrará algo así:

```text
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

Abre <http://127.0.0.1:5000/home> y verás *Hola mundo*. Para parar el servidor, pulsa `Ctrl + C` en el terminal.

Dos ideas clave:

- **`@app.route('/home')` es un decorador.** Significa: «cuando alguien pida `/home`, ejecuta la función de debajo». `/home` **no es una carpeta** del disco, solo una dirección que tú te inventas.
- **`debug=True`** reinicia el servidor cada vez que guardas un cambio y muestra los errores con detalle en el navegador. Se usa solo mientras desarrollas, **nunca** en un servidor público, porque permitiría ejecutar código desde fuera.

## 1.4. Varias rutas para la misma función

Si ahora visitas <http://127.0.0.1:5000/> obtendrás un error 404, porque no has definido la ruta raíz (`/`). Puedes poner varios decoradores a una misma función:

✏️ Fragmento

```python
@app.route('/')
@app.route('/home')
def home():
    return 'Hola mundo'
```

Ahora las dos direcciones muestran lo mismo. Los decoradores deben ir **pegados** a la función, justo encima.

## 1.5. Devolver HTML

La función puede devolver HTML, y el navegador lo interpretará:

✏️ Fragmento

```python
def home():
    return '<h1>Hola mundo</h1>'
```

Funciona, pero imagina una página de 200 líneas escrita dentro de una cadena de Python: sería imposible de mantener. La solución es guardar el HTML en ficheros aparte, llamados **plantillas** (*templates*).

## 1.6. La primera plantilla

Dentro de `hola_mundo` crea una carpeta llamada **`templates`**. El nombre no es opcional: es donde Flask busca las plantillas.

```text
hola_mundo/
├── app.py
└── templates/
    └── index.html
```

En VS Code, escribe `!` en el fichero vacío y pulsa `Tab`: Emmet crea la estructura básica. Complétala así:

📄 **`hola_mundo/templates/index.html`**

```html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mi primera aplicación en Flask</title>
</head>
<body>
    <h1>Mi primera aplicación en Flask</h1>
    <p>Esta página está en un fichero HTML aparte.</p>
</body>
</html>
```

En `app.py` importamos `render_template` y devolvemos la plantilla en lugar del texto:

📄 **`hola_mundo/app.py`**

```python
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
@app.route('/home')
def home():
    # Busca index.html dentro de la carpeta templates
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
```

✅ **Comprueba:** al recargar <http://127.0.0.1:5000/> se ve el contenido de `index.html`.

---

# Parte 2. Jinja2: Python dentro del HTML

De momento la plantilla es HTML normal y siempre muestra lo mismo. Lo interesante es que pueda mostrar **datos que vienen de Python**: el nombre del usuario, una lista de productos...

## 2.1. Qué es Jinja2 y cuándo actúa

De eso se encarga **Jinja2**, el motor de plantillas que se instala junto con Flask. `render_template` hace esto:

```text
   Python (app.py)              Plantilla (user.html)
   username = 'ana'      +      <h1>Hola, {{ username }}</h1>
            \                         /
             \                       /
              v                     v
             Jinja2 sustituye los huecos        (en el SERVIDOR)
                         |
                         v
                  <h1>Hola, ana</h1>            (lo que recibe el NAVEGADOR)
```

El navegador **nunca ve** las llaves ni los porcentajes: le llega HTML ya terminado. Compruébalo con *Ver código fuente de la página* (`Ctrl + U`).

> **Matiz importante.** Aunque solemos decir que «metemos Python en el HTML», lo que se escribe en la plantilla es **Jinja2**, un lenguaje propio que se parece mucho a Python. Por eso hay diferencias: los bloques se cierran (`endif`, `endfor`), no se usan `import` ni `print()`, y solo se pueden usar las variables que le pases.

## 2.2. Los tres tipos de marcas

Todo Jinja2 se reduce a tres marcas:

| Marca | Para qué sirve | Ejemplo | ¿Escribe algo en la página? |
|---|---|---|---|
| `{{ ... }}` | **Mostrar** un valor | `{{ username }}` | Sí |
| `{% ... %}` | **Hacer** algo: condiciones, bucles, herencia | `{% if nota >= 5 %}` | No, solo da órdenes |
| `{# ... #}` | **Comentar** | `{# esto no se ve #}` | No |

Para recordarlo: **doble llave = muestra; llave y porcentaje = ordena; llave y almohadilla = comenta**.

## 2.3. `{{ }}`: mostrar valores

### Pasar datos desde Python

Vamos a crear una ruta con un **parámetro**. Lo que va entre `<` y `>` en la ruta es variable y llega a la función como argumento:

✏️ Fragmento

```python
@app.route('/user/<username>')
def user(username):
    return render_template('user.html', username=username)
```

Si visitas `/user/ana`, la variable `username` vale `'ana'`. Fíjate en que el nombre aparece dos veces en `username=username`:

```text
render_template('user.html', username = username)
                             ^^^^^^^^   ^^^^^^^^
            nombre que tendrá en        variable de Python
            la plantilla                que contiene el valor
```

No tienen por qué llamarse igual. Con `nombre=username`, en la plantilla escribirías `{{ nombre }}`.

### Usarlos en la plantilla

✏️ Fragmento

```html
<h1>Bienvenido, {{ username }}!</h1>
```

Dentro de las dobles llaves puedes poner:

| Expresión | Qué muestra |
|---|---|
| `{{ username }}` | El valor de una variable |
| `{{ precio * 1.21 }}` | El resultado de una operación |
| `{{ modulo.nombre }}` | Un atributo de un objeto o una clave de un diccionario |
| `{{ lista[0] }}` | Un elemento de una lista |
| `{{ url_for('home') }}` | Lo que devuelve una función |

> **Cuidado:** si la variable no existe (por ejemplo, la has escrito mal), Jinja2 **no da error**: deja el hueco vacío. Si algo no aparece en la página, revisa primero que el nombre coincida con el que pasas en `render_template`.

### Filtros: transformar el valor antes de mostrarlo

Un **filtro** se aplica con la barra vertical `|`. Se lee «coge este valor y pásalo por...»:

✏️ Fragmento

```html
<h1>Bienvenido, {{ username | capitalize }}!</h1>
```

Con `/user/ana` se mostrará *Bienvenido, Ana!*. Algunos filtros útiles:

| Filtro | Ejemplo | Resultado |
|---|---|---|
| `capitalize` | `{{ 'ana LÓPEZ' \| capitalize }}` | `Ana lópez` |
| `title` | `{{ 'ana lópez' \| title }}` | `Ana López` |
| `upper` / `lower` | `{{ 'ana' \| upper }}` | `ANA` |
| `length` | `{{ [4, 7, 9] \| length }}` | `3` |
| `round` | `{{ 7.456 \| round(2) }}` | `7.46` |
| `join` | `{{ ['a', 'b'] \| join(', ') }}` | `a, b` |
| `default` | `{{ ciudad \| default('Sin datos') }}` | `Sin datos` (si `ciudad` no existe) |

### Seguridad: el escapado automático

Si alguien visita `/user/<b>ana`, Jinja2 no pone el nombre en negrita: muestra la etiqueta `<b>` como texto. Convierte `<` en `&lt;` para que nadie pueda colar código HTML o JavaScript en tu página (un ataque llamado **XSS**).

Esta protección **no existe** si construyes el HTML a mano con `return f'Hola {username}'`. Es otro buen motivo para usar plantillas. El filtro `safe` la desactiva: no lo uses nunca con datos escritos por un usuario.

## 2.4. `{% %}`: dar órdenes

### Condiciones: `if`

✏️ Fragmento

```html
{% if nota >= 9 %}
    <p>Sobresaliente</p>
{% elif nota >= 5 %}
    <p>Aprobado</p>
{% else %}
    <p>Suspenso</p>
{% endif %}
```

Compáralo con Python:

| Python | Jinja2 |
|---|---|
| `if nota >= 5:` | `{% if nota >= 5 %}` (sin dos puntos) |
| El bloque acaba cuando termina el sangrado | El bloque acaba con `{% endif %}` |
| El sangrado es obligatorio | El sangrado es solo estético |

¿Por qué hay que cerrar? Porque en HTML los espacios no significan nada, y Jinja2 necesita otra forma de saber dónde acaba el bloque.

Puedes usar los operadores de siempre: `==`, `!=`, `<`, `>`, `and`, `or`, `not`, `in`. Y `{% if lista %}` se cumple si la lista **no está vacía**.

### Bucles: `for`

✏️ Fragmento

```html
<ul>
{% for modulo in modulos %}
    <li>{{ modulo.nombre }}: {{ modulo.nota }}</li>
{% endfor %}
</ul>
```

Lo que hay entre `for` y `endfor` **se repite** una vez por elemento. Con dos módulos, el navegador recibe:

```html
<ul>
    <li>Redes: 8</li>
    <li>Bases de datos: 4</li>
</ul>
```

Fíjate en cómo se combinan las marcas: `{% for %}` **ordena** repetir y `{{ }}` **muestra** cada dato. También fíjate en que `<ul>` queda **fuera** del bucle: si estuviera dentro, crearías una lista nueva en cada vuelta.

Dos extras muy prácticos:

- `{{ loop.index }}` da el número de vuelta, empezando en 1.
- `{% else %}` dentro de un `for` se ejecuta si la lista está vacía.

### Comentarios: `{# #}` frente a `<!-- -->`

| | `{# Jinja2 #}` | `<!-- HTML -->` |
|---|---|---|
| ¿Llega al navegador? | No | Sí, se ve con `Ctrl + U` |
| ¿Se ejecuta el Jinja2 que haya dentro? | No | **¡Sí!** |

La segunda fila es una trampa habitual: si «comentas» `<!-- {{ variable }} -->`, Jinja2 la procesa igualmente y, si contiene un error, la página fallará. Para desactivar código Jinja2 usa siempre `{# #}`.

## 2.5. `extends` y `block`: no repetir el HTML

Casi todas las páginas de una web comparten cabecera, menú y pie. Copiarlos en cada fichero obligaría a cambiarlos todos cada vez que tocas el menú. Jinja2 lo resuelve con la **herencia de plantillas**:

- Una plantilla **base** (o madre) contiene lo común y deja **huecos con nombre**.
- Cada página **hija** dice de qué base parte y rellena esos huecos.

```text
      base.html                             index.html
+--------------------------+      {% extends "base.html" %}
| <html>                   |
|   menú                   |      {% block content %}
|                          |         <h1>Bienvenido</h1>
|   {% block content %} <--|---------+
|   {% endblock %}         |      {% endblock %}
|                          |
|   pie                    |
| </html>                  |
+--------------------------+
```

| Instrucción | Dónde se escribe | Significado |
|---|---|---|
| `{% block content %}` ... `{% endblock %}` | En la **base** | «Aquí hay un hueco llamado `content`» |
| `{% extends "base.html" %}` | En la **hija**, en la primera línea | «Parto de `base.html`» |
| `{% block content %}` ... `{% endblock %}` | En la **hija** | «Esto va en el hueco `content`» |

Reglas que conviene memorizar:

1. `block`, `endblock` y `extends` son **palabras reservadas**. `content` es un **nombre que eliges tú**, pero debe ser idéntico en la base y en la hija.
2. Puede haber **varios bloques** (`title`, `content`...), cada uno con un nombre distinto.
3. Si la base tiene algo dentro del bloque, sirve de **valor por defecto** cuando la hija no lo rellena.
4. En la hija, **lo que escribas fuera de un bloque no aparece**. Si tu contenido no se ve, mira si se te ha quedado fuera.
5. La hija **no lleva** `<html>`, `<head>` ni `<body>`: ya están en la base.

## 2.6. Aplicarlo al proyecto

Juntamos todo, y además añadimos **Bootstrap** para el diseño. Para el servidor (`Ctrl + C`) e instala la extensión:

```powershell
pip install bootstrap-flask
```

Tu carpeta acabará así:

```text
hola_mundo/
├── app.py
└── templates/
    ├── 404.html
    ├── base.html
    ├── index.html
    ├── notas.html
    └── user.html
```

### El fichero Python

📄 **`hola_mundo/app.py`**

```python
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
```

> **Ojo con los nombres:** se instala `bootstrap-flask`, pero se importa `flask_bootstrap`.

### La plantilla base

📄 **`hola_mundo/templates/base.html`**

```html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    {{ bootstrap.load_css() }} {# carga los estilos de Bootstrap #}
    <title>{% block title %}Mi primera aplicación en Flask{% endblock %}</title>
</head>
<body>
    <nav class="navbar navbar-expand" style="background-color: #fde3f5;">
        <div class="container">
            <a class="navbar-brand" href="{{ url_for('home') }}">Mi web</a>
            <ul class="navbar-nav">
                <li class="nav-item">
                    <a class="nav-link" href="{{ url_for('home') }}">Inicio</a>
                </li>
                <li class="nav-item">
                    <a class="nav-link" href="{{ url_for('notas') }}">Notas</a>
                </li>
                <li class="nav-item">
                    <a class="nav-link" href="{{ url_for('user', username='ana') }}">Ana</a>
                </li>
            </ul>
        </div>
    </nav>

    <main class="container mt-4">
        {% block content %}{% endblock %} {# hueco que rellena cada página #}
    </main>

    {{ bootstrap.load_js() }} {# carga los scripts de Bootstrap #}
</body>
</html>
```

Qué hace cada pieza de Jinja2:

- **`{{ bootstrap.load_css() }}`** y **`{{ bootstrap.load_js() }}`** llaman a funciones que escriben las etiquetas `<link>` y `<script>` por ti. Míralo con `Ctrl + U`.
- **`{% block title %}`** tiene un título por defecto, que cada página puede cambiar.
- **`{{ url_for('notas') }}`** genera la URL de una ruta. Recibe el **nombre de la función** de Python, no la dirección. Así, si mañana cambias `/notas` por `/calificaciones`, los enlaces seguirán funcionando.
- **`{{ url_for('user', username='ana') }}`** es igual, pero para una ruta con parámetro: genera `/user/ana`.

> Para copiar otros componentes (botones, tarjetas, menús...), busca en [getbootstrap.com](https://getbootstrap.com/) la documentación de la **versión 5.3**, que es la que carga la extensión. Los estilos se descargan de Internet; si trabajas sin conexión, añade `app.config['BOOTSTRAP_SERVE_LOCAL'] = True` debajo de `app = Flask(__name__)`.

### Las plantillas hijas

📄 **`hola_mundo/templates/index.html`** (sustituye todo lo que tenía)

```html
{% extends "base.html" %}

{% block content %}
<h1>Bienvenido a mi aplicación</h1>
<p>Esta es la página principal de mi aplicación en Flask.</p>
{% endblock %}
```

📄 **`hola_mundo/templates/user.html`**

```html
{% extends "base.html" %}

{% block title %}Página de {{ username | capitalize }}{% endblock %}

{% block content %}
<h1>Bienvenido, {{ username | capitalize }}!</h1>
<p>Esta es la página del usuario {{ username | capitalize }} en mi aplicación en Flask.</p>
{% endblock %}
```

📄 **`hola_mundo/templates/notas.html`**

```html
{% extends "base.html" %}

{% block title %}Notas{% endblock %}

{% block content %}
<h1>Mis notas</h1>
<p>Tengo {{ modulos | length }} módulos.</p>

<table class="table">
    <tr>
        <th>N.º</th>
        <th>Módulo</th>
        <th>Nota</th>
        <th>Resultado</th>
    </tr>
    {% for modulo in modulos %}
    <tr>
        <td>{{ loop.index }}</td>
        <td>{{ modulo.nombre }}</td>
        <td>{{ modulo.nota }}</td>
        <td>
            {% if modulo.nota >= 5 %}
                <span class="badge text-bg-success">Aprobado</span>
            {% else %}
                <span class="badge text-bg-danger">Suspenso</span>
            {% endif %}
        </td>
    </tr>
    {% else %}
    <tr><td colspan="4">No hay notas todavía.</td></tr>
    {% endfor %}
</table>
{% endblock %}
```

Aquí hay dos `{% else %}`: el primero pertenece al `if` y el segundo, al `for`. Cada uno corresponde al bloque que esté abierto en ese momento.

### La página de error 404

Cuando el usuario pide una URL que no existe, Flask muestra una página genérica en inglés. Con `@app.errorhandler(404)` mostramos la nuestra:

📄 **`hola_mundo/templates/404.html`**

```html
{% extends "base.html" %}

{% block title %}Página no encontrada{% endblock %}

{% block content %}
<h1>Error 404 - Página no encontrada</h1>
<p><a href="{{ url_for('home') }}">Volver al inicio</a></p>
{% endblock %}
```

En Python, el `404` final de `return render_template('404.html'), 404` es el **código de estado**. Sin él, Flask enviaría un `200` («todo correcto») junto con la página de error.

✅ **Comprueba** estas cuatro direcciones:

| URL | Qué debes ver |
|---|---|
| `/` | La bienvenida con el menú |
| `/user/ana` | *Bienvenido, Ana!* |
| `/notas` | La tabla, con dos aprobados y un suspenso |
| `/hola` | Tu página de error 404 |

---

# Parte 3. Estructurar el proyecto y crear formularios

Con todo en `app.py`, el fichero crecería sin control. En un proyecto real, cada cosa va en su sitio.

## 3.1. Preparar el proyecto

Crea la carpeta `02-estructurar-proyecto`, ábrela en VS Code y prepara un entorno nuevo:

```powershell
python -m venv entorno
.\entorno\Scripts\activate
pip install flask bootstrap-flask flask-wtf
```

`flask-wtf` es la extensión que usaremos para los formularios.

## 3.2. La estructura

```text
02-estructurar-proyecto/
├── entorno/
└── proyecto/
    ├── run.py               <- arranca la aplicación
    ├── config.py            <- configuración
    └── app/                 <- la aplicación (un paquete de Python)
        ├── __init__.py      <- crea la aplicación y une las piezas
        ├── routes.py        <- las rutas
        ├── forms.py         <- los formularios
        └── templates/
            ├── base.html
            ├── index.html
            └── login.html
```

Una carpeta con un fichero `__init__.py` es un **paquete**. Al escribir `from app import app`, Python ejecuta `app/__init__.py`:

```text
from app import app
     ^^^        ^^^
     la carpeta la variable app creada
     (paquete)  dentro de __init__.py
```

## 3.3. Los ficheros Python

📄 **`proyecto/run.py`**

```python
# Importamos la variable app, creada en app/__init__.py
from app import app

if __name__ == '__main__':
    app.run(debug=True)
```

📄 **`proyecto/config.py`**

```python
class Config:
    # Clave con la que Flask firma las sesiones y protege los formularios
    SECRET_KEY = 'mysecretkey'
```

> **Sobre `SECRET_KEY`:** sin ella, los formularios no funcionan. En clase nos vale un texto cualquiera; en una aplicación real debe ser larga, aleatoria y **no subirse nunca a GitHub**.

📄 **`proyecto/app/__init__.py`**

```python
from flask import Flask
from flask_bootstrap import Bootstrap5
from config import Config

app = Flask(__name__)
app.config.from_object(Config)  # cargamos la configuración de config.py
bootstrap = Bootstrap5(app)

# Esta línea va AL FINAL a propósito (explicación debajo)
from app import routes
```

> **¿Por qué ese `import` va al final?** Porque `routes.py` necesita la variable `app`. Si lo importáramos al principio, `app` aún no existiría y Python daría un error de **importación circular**.

## 3.4. Definir el formulario

Con Flask-WTF, un formulario es una **clase** y cada campo es un atributo:

📄 **`proyecto/app/forms.py`**

```python
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Length

# LoginForm hereda de FlaskForm
class LoginForm(FlaskForm):
    username = StringField('Usuario', validators=[DataRequired(), Length(min=2, max=20)])
    password = PasswordField('Contraseña', validators=[DataRequired()])
    remember_me = BooleanField('Recuérdame')
    submit = SubmitField('Login')
```

| Campo | Qué genera en HTML |
|---|---|
| `StringField` | `<input type="text">` |
| `PasswordField` | `<input type="password">` |
| `BooleanField` | `<input type="checkbox">` |
| `SubmitField` | `<input type="submit">` |

El primer argumento es la **etiqueta** que verá el usuario. Los `validators` son las reglas que debe cumplir el dato: `DataRequired()` obliga a rellenarlo y `Length()` limita su longitud.

Respeta las mayúsculas: es `PasswordField`, no `passwordField`.

## 3.5. Las rutas

📄 **`proyecto/app/routes.py`**

```python
from flask import render_template, flash, redirect, url_for
from app import app
from app.forms import LoginForm

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()

    # Se cumple solo si el formulario se ha enviado Y todos los datos son válidos
    if form.validate_on_submit():
        flash(f'Inicio de sesión correcto para {form.username.data}.', 'success')
        return redirect(url_for('index'))

    # Primera visita, o datos no válidos: mostramos el formulario
    return render_template('login.html', form=form)
```

La misma función atiende dos situaciones:

- **GET**: el usuario *pide* la página y recibe el formulario vacío.
- **POST**: el usuario *envía* el formulario relleno.

```text
GET /login ----------> muestra el formulario
                              |
                    el usuario pulsa Login
                              v
POST /login ---> ¿es válido? --- no ---> vuelve a mostrar el formulario con los errores
                      |
                      sí
                      v
             flash() + redirect() ---> página de inicio con el mensaje
```

Las novedades:

- **`methods=['GET', 'POST']`**: por defecto una ruta solo acepta GET. Sin esto, al enviar el formulario verías un error *405 Method Not Allowed*.
- **`form.username.data`**: lo que ha escrito el usuario en ese campo.
- **`flash(mensaje, categoría)`**: guarda un mensaje para mostrarlo en la **siguiente** página. La categoría (`'success'`) servirá para darle color.
- **`redirect(url_for('index'))`**: envía al usuario a otra página. Aquí `url_for` se usa en Python, igual que en las plantillas.

> **Atención:** este login **no comprueba nada**. Acepta cualquier usuario y contraseña, porque todavía no hay usuarios guardados. Solo estamos practicando formularios.

## 3.6. Las plantillas

📄 **`proyecto/app/templates/base.html`**

```html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    {{ bootstrap.load_css() }}
    <title>{% block title %}Estructurar proyecto{% endblock %}</title>
</head>
<body>
    <div class="container">
        <nav class="my-3">
            <ul class="nav nav-pills">
                <li class="nav-item">
                    <a class="nav-link" href="{{ url_for('index') }}">Inicio</a>
                </li>
                <li class="nav-item">
                    <a class="nav-link" href="{{ url_for('login') }}">Login</a>
                </li>
            </ul>
        </nav>

        {# Mensajes enviados con flash() #}
        {% with messages = get_flashed_messages(with_categories=true) %}
            {% if messages %}
                {% for category, message in messages %}
                <div class="alert alert-{{ category }}">{{ message }}</div>
                {% endfor %}
            {% endif %}
        {% endwith %}

        {% block content %}{% endblock %}
    </div>

    {{ bootstrap.load_js() }}
</body>
</html>
```

El bloque de los mensajes es el Jinja2 más complejo del tutorial. Línea a línea:

| Código | Qué hace |
|---|---|
| `{% with messages = ... %}` | Crea la variable `messages`, que solo existe hasta `{% endwith %}` |
| `get_flashed_messages(with_categories=true)` | Recupera los mensajes de `flash()`. Cada uno es una pareja *(categoría, mensaje)* |
| `{% if messages %}` | Solo sigue si hay algún mensaje |
| `{% for category, message in messages %}` | Recorre las parejas y separa cada una en dos variables |
| `alert-{{ category }}` | Jinja2 **dentro de un atributo HTML**: con `'success'` queda `alert-success`, que en Bootstrap es verde |
| `{{ message }}` | Muestra el texto |

Como está en `base.html`, los mensajes funcionan en **todas** las páginas.

📄 **`proyecto/app/templates/index.html`**

```html
{% extends "base.html" %}

{% block content %}
<h1>Bienvenido a mi aplicación</h1>
<p>Esta es la página principal de mi aplicación en Flask.</p>
{% endblock %}
```

📄 **`proyecto/app/templates/login.html`**

```html
{% extends "base.html" %}

{% block title %}Iniciar sesión{% endblock %}

{% block content %}
<h1>Iniciar sesión</h1>

<form method="POST" action="">
    {{ form.hidden_tag() }} {# campo oculto de seguridad #}

    <p>
        {{ form.username.label }}<br>
        {{ form.username(size=32) }}
        {% for error in form.username.errors %}
            <span class="text-danger">{{ error }}</span>
        {% endfor %}
    </p>

    <p>
        {{ form.password.label }}<br>
        {{ form.password(size=32) }}
        {% for error in form.password.errors %}
            <span class="text-danger">{{ error }}</span>
        {% endfor %}
    </p>

    <p>{{ form.remember_me() }} {{ form.remember_me.label }}</p>
    <p>{{ form.submit(class="btn btn-primary") }}</p>
</form>
{% endblock %}
```

La variable `form` es la que pasamos con `render_template('login.html', form=form)`:

- **`{{ form.username.label }}`** genera la etiqueta `<label>`.
- **`{{ form.username(size=32) }}`** genera el `<input>`. Lo que pongas entre paréntesis se convierte en atributos HTML.
- **`{{ form.username.errors }}`** es la lista de errores de ese campo; por eso la recorremos con un `for`. Los mensajes salen en inglés; puedes poner el tuyo con `DataRequired(message='Campo obligatorio')`.
- **`{{ form.hidden_tag() }}`** añade un campo oculto que protege frente a ataques **CSRF** (formularios enviados desde otra web haciéndose pasar por ti). Si lo olvidas, el formulario **nunca** será válido.

## 3.7. Probarlo

```powershell
cd proyecto
python run.py
```

✅ **Comprueba:**

1. En `/login`, rellena los datos y pulsa *Login*: vuelves al inicio con un mensaje verde.
2. Recarga la página: el mensaje desaparece, porque `flash` lo muestra una sola vez.
3. Intenta enviar el formulario vacío: el navegador no te deja.

---

# Parte 4. Bases de datos con Flask

Usaremos **SQLite**, una base de datos que se guarda en un único fichero y no necesita servidor. En lugar de escribir SQL, trabajaremos con un **ORM** (SQLAlchemy), que traduce entre los dos mundos:

| Base de datos | Python |
|---|---|
| Tabla | Clase |
| Fila (registro) | Objeto |
| Columna | Atributo |
| `INSERT` | `db.session.add(objeto)` |
| `SELECT` | `sa.select(Clase)` |

## 4.1. Preparar el proyecto

En VS Code instala la extensión **SQLite Viewer** (de Florian Klampfer), que permite abrir la base de datos con un clic.

Crea la carpeta `03-base-de-datos`, ábrela y prepara el entorno:

```powershell
python -m venv entorno
.\entorno\Scripts\activate
pip install flask flask-sqlalchemy flask-migrate
```

- `flask-sqlalchemy` conecta Flask con el ORM.
- `flask-migrate` crea y modifica las tablas a partir de tus clases.

```text
03-base-de-datos/
├── entorno/
└── proyecto/
    ├── run.py
    ├── config.py
    └── app/
        ├── __init__.py
        ├── routes.py
        ├── models.py        <- NUEVO: las tablas
        └── templates/
            └── usuarios.html
```

## 4.2. Configuración y arranque

📄 **`proyecto/config.py`**

```python
import os

# Carpeta en la que está este fichero
base_dir = os.path.abspath(os.path.dirname(__file__))

class Config:
    # La base de datos será el fichero app.db, dentro de esa carpeta
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(base_dir, 'app.db')
```

📄 **`proyecto/app/__init__.py`**

```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

db = SQLAlchemy(app)        # la base de datos
migrate = Migrate(app, db)  # el sistema de migraciones

# Al final, para evitar la importación circular
from app import routes, models
```

📄 **`proyecto/run.py`**

```python
from app import app

if __name__ == '__main__':
    app.run(debug=True)
```

📄 **`proyecto/app/routes.py`**

```python
from app import app

@app.route('/')
@app.route('/index')
def index():
    return 'Hola, Flask!'
```

## 4.3. El primer modelo: la tabla `user`

Un **modelo** es una clase que describe una tabla. Equivale al `CREATE TABLE` de SQL:

📄 **`proyecto/app/models.py`**

```python
import sqlalchemy as sa
import sqlalchemy.orm as orm
from app import db

# Esta clase representa la tabla user
class User(db.Model):
    id: orm.Mapped[int] = orm.mapped_column(primary_key=True)
    username: orm.Mapped[str] = orm.mapped_column(sa.String(50), unique=True, nullable=False, index=True)
    email: orm.Mapped[str] = orm.mapped_column(sa.String(120), unique=True, nullable=False, index=True)

    # Cómo se muestra el objeto al imprimirlo
    def __repr__(self) -> str:
        return f'<User {self.username}>'
```

Una columna, por partes:

```text
username: orm.Mapped[str] = orm.mapped_column(sa.String(50), unique=True, nullable=False, index=True)
^^^^^^^^             ^^^                      ^^^^^^^^^^^^^  ^^^^^^^^^^^  ^^^^^^^^^^^^^^  ^^^^^^^^^^
nombre de la         tipo en                  tipo en SQL:   no se puede  obligatorio     acelera las
columna              Python                   VARCHAR(50)    repetir      (NOT NULL)      búsquedas
```

## 4.4. Migraciones: del modelo a la tabla

Escribir la clase **no crea la tabla**. Para eso están las **migraciones**, que son como un historial de cambios de la base de datos.

Desde la carpeta `proyecto`:

```powershell
cd proyecto
flask db init
flask db migrate -m "user table"
flask db upgrade
```

| Comando | Qué hace | ¿Cuándo? |
|---|---|---|
| `flask db init` | Crea la carpeta `migrations` | Una sola vez por proyecto |
| `flask db migrate -m "..."` | Compara tus modelos con la base de datos y **prepara** un script con los cambios | Cada vez que cambies `models.py` |
| `flask db upgrade` | **Aplica** esos cambios a la base de datos | Después de cada `migrate` |

✅ **Comprueba:** abre `app.db` en VS Code. Tras `migrate` solo existe `alembic_version` (donde se apunta la versión actual). La tabla `user` aparece después de `upgrade`; si ya tenías el fichero abierto, pulsa el botón de refrescar.

## 4.5. Relacionar dos tablas

Cada usuario podrá escribir varios *posts*: es una relación **uno a muchos**. Amplía `models.py`:

📄 **`proyecto/app/models.py`**

```python
from datetime import datetime

import sqlalchemy as sa
import sqlalchemy.orm as orm
from app import db

class User(db.Model):
    id: orm.Mapped[int] = orm.mapped_column(primary_key=True)
    username: orm.Mapped[str] = orm.mapped_column(sa.String(50), unique=True, nullable=False, index=True)
    email: orm.Mapped[str] = orm.mapped_column(sa.String(120), unique=True, nullable=False, index=True)

    # Lista con los posts de este usuario (no es una columna)
    posts: orm.Mapped[list['Post']] = orm.relationship(back_populates='author')

    def __repr__(self) -> str:
        return f'<User {self.username}>'

class Post(db.Model):
    id: orm.Mapped[int] = orm.mapped_column(primary_key=True)
    title: orm.Mapped[str] = orm.mapped_column(sa.String(100), nullable=False)
    content: orm.Mapped[str] = orm.mapped_column(sa.Text, nullable=False)
    # Si no indicamos fecha, la base de datos pone la actual
    timestamp: orm.Mapped[datetime] = orm.mapped_column(sa.DateTime, server_default=sa.func.now())
    # Clave foránea: apunta a la columna id de la tabla user
    user_id: orm.Mapped[int] = orm.mapped_column(sa.ForeignKey('user.id'), nullable=False)

    # El usuario que escribió este post (no es una columna)
    author: orm.Mapped['User'] = orm.relationship(back_populates='posts')

    def __repr__(self) -> str:
        return f'<Post {self.title}>'
```

Distingue bien las dos piezas:

- **`user_id`** es la **columna** real: la clave foránea que se guarda en la tabla `post`.
- **`posts`** y **`author`** son **atajos de Python**. Permiten escribir `usuario.posts` o `post.author` sin hacer un `JOIN`. No aparecen en la base de datos.

`back_populates` conecta los dos atajos: cada lado indica el nombre del atributo del **otro** lado.

Como hemos cambiado los modelos, toca migrar de nuevo:

```powershell
flask db migrate -m "post table"
flask db upgrade
```

## 4.6. Trabajar con los datos desde la consola

Desde la carpeta `proyecto`, con el entorno activo, escribe `python`. No escribas los símbolos `>>>`: los pone la consola.

### Preparación

```python
>>> from app import app, db
>>> from app.models import User, Post
>>> import sqlalchemy as sa
>>> app.app_context().push()
```

La última línea activa el **contexto de la aplicación**. En una ruta, Flask lo hace solo; en la consola hay que hacerlo a mano para que `db` sepa con qué aplicación trabaja.

### Insertar

```python
>>> usuario1 = User(username='ana', email='ana@educa.org')
>>> db.session.add(usuario1)
>>> db.session.commit()
```

Son tres pasos: **crear** el objeto (solo existe en memoria), **añadirlo** a la sesión (pendiente) y **confirmar** con `commit()`. Hasta el `commit()` no se guarda nada de forma definitiva.

### Cuando algo falla: `rollback()`

El email es único. Veamos qué pasa si lo repetimos:

```python
>>> usuario2 = User(username='pepe', email='ana@educa.org')
>>> db.session.add(usuario2)
>>> db.session.commit()
```

Aparece un error largo. Lo importante suele estar al final:

```text
sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) UNIQUE constraint failed: user.email
```

Tras un error, la sesión queda bloqueada. Hay que deshacer lo pendiente con `rollback()` antes de seguir:

```python
>>> db.session.rollback()
>>> usuario2 = User(username='pepe', email='pepe@educa.org')
>>> db.session.add(usuario2)
>>> db.session.commit()
```

### Consultar

```python
>>> query = sa.select(User)
>>> users = db.session.scalars(query).all()
>>> users
[<User ana>, <User pepe>]
```

- `sa.select(User)` **prepara** la consulta, pero no la ejecuta.
- `db.session.scalars(query).all()` la ejecuta y devuelve una **lista de objetos**.
- El texto `<User ana>` es lo que devuelve el método `__repr__` que escribimos en el modelo.

Podemos recorrer la lista. Tras el `for`, pulsa `Intro` otra vez en la línea de los puntos:

```python
>>> for user in users: print(user.id, user.username, user.email)
...
1 ana ana@educa.org
2 pepe pepe@educa.org
```

### Usar la relación

Buscamos al usuario con `id` 1 y le añadimos un post:

```python
>>> u = db.session.get(User, 1)
>>> post1 = Post(title='Primer post', content='Bienvenidos', author=u)
>>> db.session.add(post1)
>>> db.session.commit()
>>> u.posts
[<Post Primer post>]
>>> post1.author
<User ana>
```

También vale escribir `user_id=u.id` en lugar de `author=u`: el resultado en la base de datos es el mismo.

Para salir de la consola, escribe `exit()`.

> La hora de `timestamp` se guarda en UTC, así que verás una o dos horas menos que en la España peninsular. No es un error.

## 4.7. De la base de datos a la página web

Ahora unimos todo: consultamos los usuarios en una ruta y los mostramos con Jinja2.

📄 **`proyecto/app/routes.py`**

```python
import sqlalchemy as sa
from flask import render_template
from app import app, db
from app.models import User

@app.route('/')
@app.route('/index')
def index():
    return 'Hola, Flask!'

@app.route('/usuarios')
def usuarios():
    users = db.session.scalars(sa.select(User)).all()
    return render_template('usuarios.html', users=users)
```

📄 **`proyecto/app/templates/usuarios.html`**

```html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Usuarios</title>
</head>
<body>
    <h1>Usuarios ({{ users | length }})</h1>

    {% for user in users %}
        <h2>{{ user.username | capitalize }}</h2>
        <p>{{ user.email }}</p>
        <ul>
            {% for post in user.posts %}
            <li>{{ post.title }} ({{ post.timestamp.strftime('%d/%m/%Y') }})</li>
            {% else %}
            <li>Todavía no ha escrito nada.</li>
            {% endfor %}
        </ul>
    {% else %}
        <p>No hay usuarios.</p>
    {% endfor %}
</body>
</html>
```

Es un **bucle dentro de otro**: el de fuera recorre los usuarios y el de dentro, los posts de cada uno, gracias a la relación `user.posts`.

✅ **Comprueba:** ejecuta `python run.py` y visita <http://127.0.0.1:5000/usuarios>. Verás a Ana con su post y a Pepe con *Todavía no ha escrito nada*.

---

# Anexo A. Chuleta de Jinja2

| Quiero... | Escribo... |
|---|---|
| Mostrar una variable | `{{ nombre }}` |
| Mostrar un atributo o una clave | `{{ user.email }}` |
| Transformar un valor | `{{ nombre \| capitalize }}` |
| Poner una condición | `{% if x %}` ... `{% elif y %}` ... `{% else %}` ... `{% endif %}` |
| Repetir algo | `{% for x in lista %}` ... `{% endfor %}` |
| Avisar si la lista está vacía | `{% for x in lista %}` ... `{% else %}` ... `{% endfor %}` |
| Numerar las vueltas | `{{ loop.index }}` |
| Crear una variable | `{% set total = 10 %}` |
| Crear una variable temporal | `{% with total = 10 %}` ... `{% endwith %}` |
| Definir o rellenar un hueco | `{% block content %}` ... `{% endblock %}` |
| Heredar de otra plantilla | `{% extends "base.html" %}` |
| Insertar otra plantilla | `{% include "menu.html" %}` |
| Enlazar a una ruta | `{{ url_for('funcion') }}` |
| Enlazar a una ruta con parámetro | `{{ url_for('user', username='ana') }}` |
| Enlazar a un fichero de la carpeta `static` | `{{ url_for('static', filename='estilos.css') }}` |
| Comentar | `{# comentario #}` |

**Lo que se abre, se cierra:** `if`/`endif`, `for`/`endfor`, `block`/`endblock`, `with`/`endwith`. No se cierran `extends`, `include` ni `set` (tal y como lo usamos aquí).

# Anexo B. Errores frecuentes

| Mensaje o síntoma | Causa probable | Solución |
|---|---|---|
| `ModuleNotFoundError: No module named 'flask'` | El entorno no está activo | Actívalo y comprueba que aparece `(entorno)` |
| `ModuleNotFoundError: No module named 'routes'` | Has escrito `import routes` | Escribe `from app import routes` |
| `TemplateNotFound` | La plantilla no está en `templates` o su nombre está mal | Revisa la carpeta y el nombre |
| `TemplateSyntaxError` | Falta un `endif`, `endfor` o `endblock`, o un `%}` | Revisa que todo lo abierto esté cerrado |
| `BuildError: Could not build url for endpoint` | `url_for` recibe un nombre que no existe | Pon el nombre de la **función**, no la URL |
| Un hueco vacío en la página | La variable no llega a la plantilla | Compara el nombre con el de `render_template` |
| El contenido de la página hija no sale | Está fuera de un `block`, o el nombre del bloque no coincide | Mételo en el bloque correcto |
| `405 Method Not Allowed` | La ruta no acepta POST | Añade `methods=['GET', 'POST']` |
| El formulario se recarga sin avisar | Falta `{{ form.hidden_tag() }}` | Añádelo dentro de `<form>` |
| `RuntimeError: A secret key is required to use CSRF.` | Falta `SECRET_KEY` | Añádela en `config.py` y carga `Config` |
| `No such command 'update'` | El comando no se llama así | Es `flask db upgrade` |
| `No such command 'db'` | No estás en la carpeta `proyecto` | Entra en ella con `cd proyecto` |
| `no such table: user` | No has aplicado la migración | Ejecuta `flask db upgrade` |
| `Working outside of application context` | Estás en la consola sin contexto | Ejecuta `app.app_context().push()` |
| `PendingRollbackError` | Hubo un error antes en la sesión | Ejecuta `db.session.rollback()` |
