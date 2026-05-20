"""
usuario_routes.py - Rutas CRUD para usuario.
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash
from services.usuario_service import UsuarioService

usuario_bp = Blueprint('usuario', __name__, url_prefix='/api/usuario')


@usuario_bp.route('/')
def list():
    """Listar todos los usuarios."""
    service = UsuarioService()
    usuarios = service.get_all()
    return render_template('usuario/list.html', usuarios=usuarios)


@usuario_bp.route('/create', methods=['GET', 'POST'])
def create():
    """Crear nuevo usuario."""
    if request.method == 'POST':
        data = {
            'username': request.form['username'],
            'password': request.form['password'],
            'email': request.form['email'],
            'nombre_completo': request.form['nombre_completo'],
            'activo': bool(request.form.get('activo', True))
        }

        service = UsuarioService()
        if service.create(data):
            flash('Usuario creado exitosamente', 'success')
            return redirect(url_for('usuario.list'))
        else:
            flash('Error al crear el usuario', 'error')

    return render_template('usuario/create.html')


@usuario_bp.route('/<int:id>')
def detail(id):
    """Ver detalle de un usuario."""
    service = UsuarioService()
    usuario = service.get_by_id(id)

    if usuario is None:
        flash('Usuario no encontrado', 'error')
        return redirect(url_for('usuario.list'))

    return render_template('usuario/detail.html', usuario=usuario)


@usuario_bp.route('/<int:id>/edit', methods=['GET', 'POST'])
def edit(id):
    """Editar un usuario."""
    service = UsuarioService()

    if request.method == 'POST':
        data = {
            'username': request.form['username'],
            'email': request.form['email'],
            'nombre_completo': request.form['nombre_completo'],
            'activo': bool(request.form.get('activo', True))
        }
        
        if request.form.get('password'):
            data['password'] = request.form['password']

        if service.update(id, data):
            flash('Usuario actualizado exitosamente', 'success')
            return redirect(url_for('usuario.list'))
        else:
            flash('Error al actualizar el usuario', 'error')

    usuario = service.get_by_id(id)
    if usuario is None:
        flash('Usuario no encontrado', 'error')
        return redirect(url_for('usuario.list'))

    return render_template('usuario/edit.html', usuario=usuario)


@usuario_bp.route('/<int:id>/delete', methods=['POST'])
def delete(id):
    """Eliminar un usuario."""
    service = UsuarioService()

    if service.delete(id):
        flash('Usuario eliminado exitosamente', 'success')
    else:
        flash('Error al eliminar el usuario', 'error')

    return redirect(url_for('usuario.list'))