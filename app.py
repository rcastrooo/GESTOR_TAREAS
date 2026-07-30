from flask import Flask, render_template, request, redirect, url_for, jsonify
import requests
from deep_translator import GoogleTranslator

from utils.json_manager import (
    obtener_tareas,
    obtener_tarea,
    crear_tarea,
    actualizar_tarea,
    eliminar_tarea,
    marcar_completada,
)

app = Flask(__name__)

# API pública usada para el "reto de investigación"
ADVICE_API_URL = "https://api.adviceslip.com/advice"


@app.route('/')
def index():
    """Lista todas las tareas separadas por estado."""
    tareas = obtener_tareas()
    pendientes = [t for t in tareas if not t['completada']]
    completadas = [t for t in tareas if t['completada']]
    return render_template('index.html', pendientes=pendientes, completadas=completadas)


@app.route('/crear', methods=['GET', 'POST'])
def crear():
    """Crea una nueva tarea."""
    if request.method == 'POST':
        titulo = request.form.get('titulo', '').strip()
        descripcion = request.form.get('descripcion', '').strip()
        prioridad = request.form.get('prioridad', 'Media')

        if not titulo:
            return render_template(
                'crear.html',
                error="El título es obligatorio.",
                titulo=titulo,
                descripcion=descripcion,
                prioridad=prioridad,
            )

        crear_tarea(titulo, descripcion, prioridad)
        return redirect(url_for('index'))

    return render_template('crear.html')


@app.route('/editar/<tarea_id>', methods=['GET', 'POST'])
def editar(tarea_id):
    """Edita una tarea existente."""
    tarea = obtener_tarea(tarea_id)
    if tarea is None:
        return render_template('404.html'), 404

    if request.method == 'POST':
        titulo = request.form.get('titulo', '').strip()
        descripcion = request.form.get('descripcion', '').strip()
        prioridad = request.form.get('prioridad', 'Media')

        if not titulo:
            return render_template('editar.html', tarea=tarea, error="El título es obligatorio.")

        actualizar_tarea(tarea_id, titulo, descripcion, prioridad)
        return redirect(url_for('index'))

    return render_template('editar.html', tarea=tarea)


@app.route('/eliminar/<tarea_id>', methods=['POST'])
def eliminar(tarea_id):
    """Elimina una tarea."""
    eliminar_tarea(tarea_id)
    return redirect(url_for('index'))


@app.route('/completar/<tarea_id>', methods=['POST'])
def completar(tarea_id):
    """
    Marca una tarea como completada y consulta el API público
    de Advice Slip para devolver un consejo aleatorio al usuario.
    Responde en JSON porque se consume vía fetch desde app.js.
    """
    tarea = obtener_tarea(tarea_id)
    if tarea is None:
        return jsonify({"ok": False, "error": "Tarea no encontrada"}), 404

    marcar_completada(tarea_id)

    consejo = "¡Bien hecho! Sigue así."
    try:
        respuesta = requests.get(ADVICE_API_URL, timeout=5)
        respuesta.raise_for_status()
        data = respuesta.json()
        consejo_ingles = data.get('slip', {}).get('advice')

        if consejo_ingles:
            try:
                # El API de Advice Slip solo responde en inglés,
                # así que lo traducimos automáticamente al español.
                consejo = GoogleTranslator(source='en', target='es').translate(consejo_ingles)
            except Exception:
                # Si la traducción falla, mostramos el consejo original en inglés
                consejo = consejo_ingles
    except requests.exceptions.RequestException:
        # Si el API externo falla, la tarea igual queda completada
        pass

    return jsonify({"ok": True, "consejo": consejo, "titulo": tarea['titulo']})


@app.errorhandler(404)
def pagina_no_encontrada(e):
    return render_template('404.html'), 404


if __name__ == '__main__':
    app.run(debug=True)
