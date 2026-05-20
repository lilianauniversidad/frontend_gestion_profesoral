"""
experiencia_routes.py - Rutas CRUD para experiencia.
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash
from services.experiencia_service import ExperienciaService
from services.docente_service import DocenteService  # ✅ IMPORTAR SERVICIO DE DOCENTE

experiencia_bp = Blueprint('experiencia', __name__, url_prefix='/api/experiencia')


@experiencia_bp.route('/')
def list():
    service = ExperienciaService()
    experiencias = service.get_all()
    return render_template('experiencia/list.html', experiencias=experiencias)


@experiencia_bp.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        data = {
            'nombre_cargo': request.form['nombre_cargo'],
            'institucion': request.form['institucion'],
            'tipo': request.form['tipo'],
            'fecha_inicio': request.form['fecha_inicio'],
            'fecha_fin': request.form.get('fecha_fin', '') or None,
            'docente': int(request.form['docente'])  # ✅ FK como entero
        }
        service = ExperienciaService()
        if service.create(data):
            flash('Experiencia creada exitosamente', 'success')
            return redirect(url_for('experiencia.list'))
        else:
            flash('Error al crear la experiencia', 'error')

    # ✅ OBTENER DOCENTES PARA EL SELECT
    docente_service = DocenteService()
    docentes = docente_service.get_all()
    
    return render_template('experiencia/create.html', docentes=docentes, registro=None)


@experiencia_bp.route('/<int:id>')
def detail(id):
    service = ExperienciaService()
    experiencia = service.get_by_id(id)
    if experiencia is None:
        flash('Experiencia no encontrada', 'error')
        return redirect(url_for('experiencia.list'))
    return render_template('experiencia/detail.html', experiencia=experiencia)


@experiencia_bp.route('/<int:id>/edit', methods=['GET', 'POST'])
def edit(id):
    service = ExperienciaService()
    if request.method == 'POST':
        data = {
            'nombre_cargo': request.form['nombre_cargo'],
            'institucion': request.form['institucion'],
            'tipo': request.form['tipo'],
            'fecha_inicio': request.form['fecha_inicio'],
            'fecha_fin': request.form.get('fecha_fin', '') or None,
            'docente': int(request.form['docente'])
        }
        if service.update(id, data):
            flash('Experiencia actualizada exitosamente', 'success')
            return redirect(url_for('experiencia.list'))
        else:
            flash('Error al actualizar la experiencia', 'error')

    experiencia = service.get_by_id(id)
    if experiencia is None:
        flash('Experiencia no encontrada', 'error')
        return redirect(url_for('experiencia.list'))

    # ✅ OBTENER DOCENTES PARA EL SELECT
    docente_service = DocenteService()
    docentes = docente_service.get_all()
    
    return render_template('experiencia/edit.html', experiencia=experiencia, docentes=docentes, registro=experiencia)


@experiencia_bp.route('/<int:id>/delete', methods=['POST'])
def delete(id):
    service = ExperienciaService()
    if service.delete(id):
        flash('Experiencia eliminada exitosamente', 'success')
    else:
        flash('Error al eliminar la experiencia', 'error')
    return redirect(url_for('experiencia.list'))