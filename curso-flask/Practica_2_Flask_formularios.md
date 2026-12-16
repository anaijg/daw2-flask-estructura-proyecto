# Práctica 2 de Flask: formulario de inscripción

Vas a crear una web con un formulario para apuntarse a algo que tú elijas: un torneo, una excursión, un taller, un concierto...

- **Modalidad:** individual
- **Duración orientativa:** 2 sesiones
- **Material permitido:** el tutorial de Flask (partes 2 y 3) y tu práctica anterior
- **No necesitas** base de datos: los datos enviados no se guardan

## Qué tienes que hacer

### 1. Estructura del proyecto

```text
practica-formularios/
├── entorno/
└── proyecto/
    ├── run.py
    ├── config.py
    └── app/
        ├── __init__.py
        ├── routes.py
        ├── forms.py
        └── templates/
            ├── base.html
            ├── index.html
            └── inscripcion.html
```

Instala en el entorno `flask`, `bootstrap-flask` y `flask-wtf`. Recuerda que los formularios necesitan una `SECRET_KEY`.

### 2. El formulario

En `forms.py`, crea una clase `InscripcionForm` con estos campos:

| Campo | Tipo | Reglas |
|---|---|---|
| `nombre` | Texto | Obligatorio, entre 2 y 30 caracteres |
| Uno de texto que elijas tú (equipo, ciudad, instrumento...) | Texto | Obligatorio |
| `avisos` | Casilla: «Quiero recibir avisos» | Ninguna |
| `enviar` | Botón | Ninguna |

Los dos campos obligatorios deben tener un **mensaje de error en español**, escrito por ti. Se indica con `message`:

```python
DataRequired(message='Escribe aquí tu mensaje')
```

### 3. Las páginas

| URL | Qué debe mostrar |
|---|---|
| `/` | La presentación de tu evento, con un enlace al formulario |
| `/inscripcion` | El formulario, con los errores de cada campo junto a él |

Las dos plantillas heredan de `base.html`, que tiene el menú y un pie con **tu nombre y apellidos**.

### 4. Qué pasa al enviarlo

**Si los datos son válidos:**

1. Aparece un mensaje **verde** (`success`) que incluye el nombre y el otro dato que ha escrito el usuario.
2. Si ha marcado la casilla, aparece además un segundo mensaje **azul** (`info`) que confirma que recibirá avisos.
3. El usuario vuelve a la página de inicio.

**Si no son válidos:** se vuelve a mostrar el formulario con los errores en rojo.

> **Pista para la casilla:** `form.avisos.data` vale `True` si está marcada y `False` si no lo está.

> **Cómo probar los errores:** si dejas un campo vacío, el navegador no te deja enviar el formulario. Escribe **tres espacios** en lugar de dejarlo vacío: así pasará el control del navegador y verás el error de Flask.

## Entrega

1. Borra o excluye la carpeta `entorno`. **No se entrega.**
2. Comprime la carpeta `proyecto` en `apellido_nombre_formularios.zip`.
3. Súbelo al aula virtual.

Utiliza datos inventados en tus pruebas. Es posible que se te pida explicar o modificar una línea de tu código.

## Cómo se evalúa

Son 10 criterios de 1 punto. Cada uno se valora así: **1** = correcto, **0,5** = incompleto o con algún fallo, **0** = no está o no funciona.

| N.º | Criterio | Puntos |
|---|---|---|
| 1 | La estructura de carpetas y ficheros es la pedida, y la entrega no incluye `entorno` | 1 |
| 2 | La aplicación arranca, y las dos páginas heredan de `base.html`, con menú y pie con tu nombre | 1 |
| 3 | `config.py` define `SECRET_KEY` y la aplicación la carga desde ahí | 1 |
| 4 | `InscripcionForm` tiene los cuatro campos, cada uno del tipo adecuado | 1 |
| 5 | Los validadores son los pedidos, con mensajes propios en español | 1 |
| 6 | La plantilla genera las etiquetas y los campos a partir de `form`, e incluye `hidden_tag()` | 1 |
| 7 | Los errores aparecen en rojo junto a su campo | 1 |
| 8 | La ruta acepta GET y POST, y usa `validate_on_submit()` | 1 |
| 9 | Con datos válidos, muestra el mensaje verde con los datos escritos y redirige al inicio | 1 |
| 10 | El mensaje azul sale solo si la casilla está marcada | 1 |
