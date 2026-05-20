"""
rol_routes.py - Rutas CRUD para rol.
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash
from services.rol_service import RolService

rol_bp = Blueprint('rol', __name__, url_prefix='/api/rol')


@rol_bp.route('/')
def list():
    """Listar todos los roles."""
    service = RolService()
    roles = service.get_all()
    return render_template('rol/list.html', roles=roles)


@rol_bp.route('/create', methods=['GET', 'POST'])
def create():
    """Crear nuevo rol."""
    if request.method == 'POST':
        data = {
            'nombre': request.form['nombre'],
            'descripcion': request.form.get('descripcion', ''),
            'activo': bool(request.form.get('activo', True))
        }

        service = RolService()
        if service.create(data):
            flash('Rol creado exitosamente', 'success')
            return redirect(url_for('rol.list'))
        else:
            flash('Error al crear el rol', 'error')

    return render_template('rol/create.html')


@rol_bp.route('/<int:id>')
def detail(id):
    """Ver detalle de un rol."""
    service = RolService()
    rol = service.get_by_id(id)

    if rol is None:
        flash('Rol no encontrado', 'error')
        return redirect(url_for('rol.list'))

    return render_template('rol/detail.html', rol=rol)


@rol_bp.route('/<int:id>/edit', methods=['GET', 'POST'])
def edit(id):
    """Editar un rol."""
    service = RolService()

    if request.method == 'POST':
        data = {
            'nombre': request.form['nombre'],
            'descripcion': request.form.get('descripcion', ''),
            'activo': bool(request.form.get('activo', True))
        }

        if service.update(id, data):
            flash('Rol actualizado exitosamente', 'success')
            return redirect(url_for('rol.list'))
        else:
            flash('Error al actualizar el rol', 'error')

    rol = service.get_by_id(id)
    if rol is None:
        flash('Rol no encontrado', 'error')
        return redirect(url_for('rol.list'))

    return render_template('rol/edit.html', rol=rol)


@rol_bp.route('/<int:id>/delete', methods=['POST'])
def delete(id):
    """Eliminar un rol."""
    service = RolService()

    if service.delete(id):
        flash('Rol eliminado exitosamente', 'success')
    else:
        flash('Error al eliminar el rol', 'error')

    return redirect(url_for('rol.list'))