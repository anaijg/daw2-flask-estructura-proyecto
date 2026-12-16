# Práctica 3 de Flask: dos tablas relacionadas

Vas a crear una web que muestra datos guardados en una base de datos SQLite con dos tablas relacionadas, del tema que tú elijas.

- **Modalidad:** individual
- **Duración orientativa:** 2 o 3 sesiones
- **Material permitido:** el tutorial de Flask (partes 2 y 4) y tus prácticas anteriores
- **No necesitas** formularios: los datos se insertan desde la consola

## Qué tienes que hacer

### 1. Elegir el tema

Busca una relación **uno a muchos**: un elemento principal que tiene varios secundarios.

| Principal (uno) | Secundario (muchos) |
|---|---|
| Grupo de música | Canción |
| Equipo | Jugador |
| Consola | Videojuego |

Puedes usar una de estas ideas u otra tuya, pero no `User` y `Post`, que son las del tutorial.

### 2. Estructura del proyecto

```text
practica-bd/
├── entorno/
└── proyecto/
    ├── run.py
    ├── config.py
    ├── app.db               <- se crea sola
    ├── migrations/          <- se crea sola
    └── app/
        ├── __init__.py
        ├── routes.py
        ├── models.py
        └── templates/
            ├── base.html
            ├── index.html
            └── ficha.html
```

Instala en el entorno `flask`, `bootstrap-flask`, `flask-sqlalchemy` y `flask-migrate`.

Las plantillas heredan de `base.html`, que tiene un enlace al inicio y un pie con **tu nombre y apellidos**. Puedes adaptar la de una práctica anterior.

### 3. Los modelos

| Modelo | Debe tener |
|---|---|
| Principal | `id`, un nombre **único y obligatorio**, y otro dato que elijas |
| Secundario | `id`, un título o nombre **obligatorio**, un dato **numérico** y la **clave foránea** al principal |

Los dos modelos deben tener el método `__repr__` y estar conectados con `relationship` y `back_populates`.

> **Pista:** en `ForeignKey` se escribe el nombre de la **tabla**, en minúsculas. Para la clase `Grupo` sería `'grupo.id'`.

### 4. Las migraciones

Haz **dos migraciones**, una por tabla, cada una con su mensaje:

1. Escribe el modelo principal, sin la línea de `relationship`. Migra y actualiza la base de datos.
2. Añade el modelo secundario y la relación entre los dos. Vuelve a migrar y a actualizar.

### 5. Los datos

Inserta desde la consola, con datos inventados o públicos:

- Al menos **3** elementos principales.
- Al menos **5** secundarios, repartidos entre los principales.
- Uno de los principales debe quedarse **sin ningún secundario**.

### 6. Las páginas

| URL | Qué debe mostrar |
|---|---|
| `/` | Todos los elementos principales y, debajo de cada uno, la lista de sus secundarios. Si no tiene ninguno, un texto que lo diga. Cada principal enlaza a su ficha |
| `/ficha/<int:id>` | Todos los datos de un elemento principal y cuántos secundarios tiene. Si el `id` no existe, el texto «No existe» |

> **Pistas para la ficha:**
>
> - `<int:id>` es un parámetro como los que ya conoces, pero solo acepta números enteros.
> - `db.session.get(Clase, id)` devuelve `None` si no encuentra el elemento. En la plantilla, `{% if grupo %}` se cumple solo si hay un grupo.

## Entrega

1. Borra o excluye la carpeta `entorno`. **No se entrega.**
2. Comprueba que `app.db` y `migrations` **sí** están dentro de `proyecto`.
3. Comprime la carpeta `proyecto` en `apellido_nombre_bd.zip` y súbelo al aula virtual.

Es posible que se te pida explicar o modificar una línea de tu código.

## Cómo se evalúa

Son 10 criterios de 1 punto. Cada uno se valora así: **1** = correcto, **0,5** = incompleto o con algún fallo, **0** = no está o no funciona.

| N.º | Criterio | Puntos |
|---|---|---|
| 1 | La estructura es la pedida, con `app.db` y `migrations`, y sin `entorno` | 1 |
| 2 | La aplicación arranca, y las páginas heredan de `base.html`, con enlace al inicio y pie con tu nombre | 1 |
| 3 | El modelo principal tiene los campos pedidos, con el nombre único y obligatorio | 1 |
| 4 | El modelo secundario tiene los campos pedidos, con un dato numérico y la clave foránea | 1 |
| 5 | La relación está bien definida en los dos modelos con `back_populates` | 1 |
| 6 | Hay dos migraciones, una por tabla y con mensaje | 1 |
| 7 | Están los datos pedidos: 3 principales, 5 secundarios y un principal sin secundarios | 1 |
| 8 | `/` muestra los principales con sus secundarios, mediante un `for` dentro de otro | 1 |
| 9 | `/` avisa cuando un principal no tiene secundarios y enlaza a cada ficha con `url_for` | 1 |
| 10 | `/ficha/<int:id>` muestra los datos y el total, y «No existe» si no lo encuentra | 1 |
