"""
linea_investigacion_routes.py — Rutas CRUD para línea de investigación.
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash
from services.linea_investigacion_service import LineaInvestigacionService

linea_investigacion_bp = Blueprint('linea_investigacion', __name__, url_prefix='/api/linea_investigacion') 

@linea_investigacion_bp.route('/')
def list():
    """Listar todas las líneas de investigación."""
    service = LineaInvestigacionService()
    lineas = service.get_all()
    return render_template('linea_investigacion/list.html', lineas=lineas)


@linea_investigacion_bp.route('/create', methods=['GET', 'POST'])
def create():
    """Crear nueva línea de investigación."""
    if request.method == 'POST':
        data = {
            'nombre': request.form['nombre'],
            'descripcion': request.form['descripcion']
        }
        
        service = LineaInvestigacionService()
        if service.create(data):
            flash('Línea de investigación creada exitosamente', 'success')
            return redirect(url_for('linea_investigacion.list'))
        else:
            flash('Error al crear la línea de investigación', 'error')
    
    return render_template('linea_investigacion/create.html')


@linea_investigacion_bp.route('/<int:id>')
def detail(id):
    """Ver detalle de una línea de investigación."""
    service = LineaInvestigacionService()
    linea = service.get_by_id(id)
    
    if linea is None:
        flash('Línea de investigación no encontrada', 'error')
        return redirect(url_for('linea_investigacion.list'))
    
    return render_template('linea_investigacion/detail.html', linea=linea)


@linea_investigacion_bp.route('/<int:id>/edit', methods=['GET', 'POST'])
def edit(id):
    """Editar una línea de investigación."""
    service = LineaInvestigacionService()
    
    if request.method == 'POST':
        data = {
            'nombre': request.form['nombre'],
            'descripcion': request.form['descripcion']
        }
        
        if service.update(id, data):
            flash('Línea de investigación actualizada exitosamente', 'success')
            return redirect(url_for('linea_investigacion.list'))
        else:
            flash('Error al actualizar la línea de investigación', 'error')
    
    linea = service.get_by_id(id)
    if linea is None:
        flash('Línea de investigación no encontrada', 'error')
        return redirect(url_for('linea_investigacion.list'))
    
    return render_template('linea_investigacion/edit.html', linea=linea)


@linea_investigacion_bp.route('/<int:id>/delete', methods=['POST'])
def delete(id):
    """Eliminar una línea de investigación."""
    service = LineaInvestigacionService()
    
    if service.delete(id):
        flash('Línea de investigación eliminada exitosamente', 'success')
    else:
        flash('Error al eliminar la línea de investigación', 'error')
    
    return redirect(url_for('linea_investigacion.list'))