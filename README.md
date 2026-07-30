# GestorTareas

Aplicación web para gestionar listas de tareas (CRUD completo), construida con **Python (Flask)** en el backend y **Bootstrap 5** en el frontend. Al completar una tarea, la aplicación consume el API público [Advice Slip](https://api.adviceslip.com/advice) y muestra un consejo aleatorio al usuario como mensaje de felicitación.

## ¿De qué trata el proyecto?

Permite crear, listar, editar, eliminar y marcar como completadas tareas de una lista personal. Cada tarea tiene título, descripción opcional y prioridad (Baja / Media / Alta). Las tareas se guardan en un archivo `data/tareas.json`, que funciona como base de datos simple para el proyecto.

## Tecnologías usadas y por qué

| Tecnología | Uso | Por qué |
|---|---|---|
| **Python 3 + Flask** | Backend / servidor web y rutas | Framework ligero, ideal para un CRUD sencillo sin la complejidad de un framework más grande. |
| **Jinja2** (incluido en Flask) | Motor de plantillas HTML | Permite reutilizar `base.html` y reducir duplicación entre vistas. |
| **JSON** (`data/tareas.json`) | Persistencia de datos | No se requiere una base de datos relacional para el alcance del proyecto; JSON es simple de leer/escribir con la librería estándar de Python. |
| **Bootstrap 5** | Estilos base y componentes (modales, formularios, botones) | Acelera el maquetado responsive y da accesibilidad de base (foco, aria). |
| **CSS personalizado** (`static/css/style.css`) | Identidad visual propia sobre Bootstrap | Para que la interfaz no se vea como un Bootstrap "de fábrica". |
| **JavaScript (fetch API)** | Completar tareas sin recargar la página y mostrar el consejo del API externo en un modal | Permite consumir el API de Advice Slip de forma asíncrona. |
| **requests** | Cliente HTTP en Python | Se usa en `app.py` para consultar el API de Advice Slip desde el servidor. |
| **API pública Advice Slip** | Reto de integración externa | Cada vez que se completa una tarea, se pide un consejo aleatorio y se muestra en un modal de felicitación. |

## Estructura del proyecto

```
GESTOR_TAREAS/
├── app.py                  # Rutas Flask (CRUD + integración API)
├── requirements.txt
├── .gitignore
├── README.md
├── data/
│   └── tareas.json         # "Base de datos" de tareas
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js          # Completar/eliminar vía fetch
├── templates/
│   ├── base.html           # Layout base (navbar, footer, modales)
│   ├── index.html          # Lista de tareas
│   ├── crear.html          # Formulario de creación
│   ├── editar.html         # Formulario de edición
│   ├── modal.html          # Modales (consejo + confirmar eliminar)
│   └── 404.html
└── utils/
    └── json_manager.py     # Funciones de acceso a data/tareas.json
```

## Instrucciones paso a paso para ejecutarlo

1. **Clona el repositorio**
   ```bash
   git clone https://github.com/<tu-usuario>/<tu-repo>.git
   cd GESTOR_TAREAS
   ```

2. **Crea y activa un entorno virtual**

   En Windows:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

   En macOS/Linux:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instala las dependencias**
   ```bash
   pip install -r requirements.txt
   ```

4. **Ejecuta la aplicación**
   ```bash
   python app.py
   ```

5. **Abre el navegador** en:
   ```
   http://127.0.0.1:5000
   ```

6. Empieza a crear tareas con el botón **"Nueva tarea"**. Al marcar una tarea como completada, la app consultará automáticamente el API de Advice Slip y mostrará un consejo aleatorio.

## Notas

- No se requiere configurar ninguna base de datos externa: el archivo `data/tareas.json` se crea/actualiza automáticamente.
- Si el API de Advice Slip no responde (sin internet, por ejemplo), la tarea se completa igual y se muestra un mensaje de respaldo.
