"""
json_manager.py
----------------
Capa de acceso a datos. Todo el CRUD de tareas pasa por aquí,
así app.py no toca el archivo JSON directamente.
"""

import json
import os
import uuid
from datetime import datetime

RUTA_ARCHIVO = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'tareas.json')


def _leer_archivo():
    if not os.path.exists(RUTA_ARCHIVO):
        return []
    with open(RUTA_ARCHIVO, 'r', encoding='utf-8') as archivo:
        contenido = archivo.read().strip()
        if not contenido:
            return []
        return json.loads(contenido)


def _escribir_archivo(tareas):
    os.makedirs(os.path.dirname(RUTA_ARCHIVO), exist_ok=True)
    with open(RUTA_ARCHIVO, 'w', encoding='utf-8') as archivo:
        json.dump(tareas, archivo, indent=4, ensure_ascii=False)


def obtener_tareas():
    """Devuelve todas las tareas, más recientes primero."""
    tareas = _leer_archivo()
    tareas.sort(key=lambda t: t['creada_en'], reverse=True)
    return tareas


def obtener_tarea(tarea_id):
    """Devuelve una tarea por id o None si no existe."""
    for tarea in _leer_archivo():
        if tarea['id'] == tarea_id:
            return tarea
    return None


def crear_tarea(titulo, descripcion, prioridad):
    tareas = _leer_archivo()
    nueva_tarea = {
        "id": str(uuid.uuid4()),
        "titulo": titulo,
        "descripcion": descripcion,
        "prioridad": prioridad,
        "completada": False,
        "creada_en": datetime.now().isoformat(),
    }
    tareas.append(nueva_tarea)
    _escribir_archivo(tareas)
    return nueva_tarea


def actualizar_tarea(tarea_id, titulo, descripcion, prioridad):
    tareas = _leer_archivo()
    for tarea in tareas:
        if tarea['id'] == tarea_id:
            tarea['titulo'] = titulo
            tarea['descripcion'] = descripcion
            tarea['prioridad'] = prioridad
            break
    _escribir_archivo(tareas)


def eliminar_tarea(tarea_id):
    tareas = _leer_archivo()
    tareas = [t for t in tareas if t['id'] != tarea_id]
    _escribir_archivo(tareas)


def marcar_completada(tarea_id):
    tareas = _leer_archivo()
    for tarea in tareas:
        if tarea['id'] == tarea_id:
            tarea['completada'] = True
            break
    _escribir_archivo(tareas)
