# Práctica de Flask: mi catálogo

Vas a crear una pequeña web que muestra un catálogo del tema que tú elijas: videojuegos, películas, plantas, móviles, recetas...

- **Modalidad:** individual
- **Duración orientativa:** 2 sesiones
- **Material permitido:** el tutorial de Flask (partes 1 y 2, y apartados 3.1 a 3.3)
- **No necesitas** formularios ni base de datos

## Qué tienes que hacer

### 1. Estructura del proyecto

Organiza los ficheros exactamente así. En esta práctica no hace falta `config.py`.

```text
practica-flask/
├── entorno/
└── proyecto/
    ├── run.py
    └── app/
        ├── __init__.py
        ├── routes.py
        └── templates/
            ├── base.html
            ├── index.html
            ├── catalogo.html
            ├── categoria.html
            └── 404.html
```

### 2. Los datos

En `routes.py`, encima de las rutas, crea una lista llamada `elementos` con **al menos 5 diccionarios**. Cada uno tendrá un nombre, una categoría y una puntuación de 0 a 10. Usa al menos **dos categorías distintas** y escríbelas en minúsculas, sin tildes ni espacios. Incluye alguna puntuación menor que 7.

```python
elementos = [
    {'nombre': 'tetris', 'categoria': 'puzle', 'puntuacion': 9},
    # ... y al menos cuatro más
]
```

No copies este ejemplo: usa tu propio tema.

### 3. La plantilla base

`base.html` debe tener:

- Bootstrap cargado.
- Dos bloques: `title` y `content`.
- Un menú con enlaces a *Inicio* y *Catálogo*, hechos con `url_for`.
- Un pie de página con **tu nombre y apellidos**.

Las demás plantillas heredan de ella y cada una cambia el título de la pestaña.

### 4. Las páginas

| URL | Qué debe mostrar |
|---|---|
| `/` | Un título y un párrafo que presente tu catálogo |
| `/catalogo` | Cuántos elementos hay y una tabla con todos: número de fila, nombre, categoría y puntuación |
| `/categoria/<nombre>` | Solo los elementos de esa categoría. Por ejemplo, `/categoria/puzle` |
| Cualquier otra | Tu propia página de error 404, con un enlace al inicio |

En la tabla de `/catalogo`:

- Los elementos con 7 o más puntos llevan la etiqueta **Recomendado**; los demás, **Normal**.
- El nombre aparece con la primera letra en mayúscula **usando un filtro**, aunque en la lista esté en minúsculas.

> **Pista para `/categoria/<nombre>`:** pasa a la plantilla la lista completa y el nombre de la categoría. Después, combina un `for` con un `if` que compare la categoría de cada elemento.

## Entrega

1. Borra o excluye la carpeta `entorno`. **No se entrega.**
2. Comprime la carpeta `proyecto` en `apellido_nombre_flask.zip`.
3. Súbelo al aula virtual.

Antes de entregar, comprueba que arranca con `python run.py` y visita las cuatro direcciones de la tabla.

Es posible que se te pida explicar o modificar una línea de tu código.

## Cómo se evalúa

Son 10 criterios de 1 punto. Cada uno se valora así: **1** = correcto, **0,5** = incompleto o con algún fallo, **0** = no está o no funciona.

| N.º | Criterio | Puntos |
|---|---|---|
| 1 | La estructura de carpetas y ficheros es la pedida, y la entrega no incluye `entorno` | 1 |
| 2 | La aplicación arranca con `python run.py` y `/` funciona | 1 |
| 3 | `base.html` carga Bootstrap, define los bloques `title` y `content`, y tiene el pie con tu nombre | 1 |
| 4 | Las demás plantillas usan `extends`, no repiten el HTML de la base y cambian el título | 1 |
| 5 | El menú funciona y sus enlaces usan `url_for` | 1 |
| 6 | `/catalogo` muestra con un `for` una tabla con los 5 elementos o más, con sus cuatro columnas | 1 |
| 7 | Las etiquetas *Recomendado* y *Normal* salen correctamente, con `if` y `else` | 1 |
| 8 | Se usan filtros para el número total de elementos y para la mayúscula del nombre | 1 |
| 9 | `/categoria/<nombre>` muestra solo los elementos de la categoría indicada | 1 |
| 10 | La página 404 es propia, enlaza al inicio y devuelve el código 404 | 1 |
