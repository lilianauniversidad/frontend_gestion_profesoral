from flask import Blueprint, render_template, request, redirect, url_for, flash
from services.estudios_realizados_service import EstudiosRealizadosService
from services.docente_service import DocenteService

estudios_realizados_bp = Blueprint('estudios_realizados', __name__, url_prefix='/api/estudios_realizados')


@estudios_realizados_bp.route('/')
def list():
    service = EstudiosRealizadosService()
    estudios = service.get_all()
    return render_template('estudios_realizados/list.html', estudios=estudios)


@estudios_realizados_bp.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        data = {
            'id': int(request.form['id']),
            'titulo': request.form['titulo'],
            'universidad': request.form['universidad'],
            'fecha': request.form['fecha'],
            'tipo': request.form['tipo'],
            'ciudad': request.form['ciudad'],
            'docente': int(request.form['docente']),
            'ins_acreditada': int(request.form['ins_acreditada']),
            'metodologia': request.form['metodologia'],
            'perfil_egresado': request.form['perfil_egresado'],
            'pais': request.form['pais']
        }
        service = EstudiosRealizadosService()
        if service.create(data):
            flash('Estudio creado exitosamente', 'success')
            return redirect(url_for('estudios_realizados.list'))
        else:
            flash('Error al crear el estudio', 'error')

    docente_service = DocenteService()
    docentes = docente_service.get_all()
    return render_template('estudios_realizados/create.html', docentes=docentes, registro=None)


@estudios_realizados_bp.route('/<int:id>')
def detail(id):
    service = EstudiosRealizadosService()
    estudio = service.get_by_id(id)
    if estudio is None:
        flash('Estudio no encontrado', 'error')
        return redirect(url_for('estudios_realizados.list'))
    return render_template('estudios_realizados/detail.html', estudio=estudio)


@estudios_realizados_bp.route('/<int:id>/edit', methods=['GET', 'POST'])
def edit(id):
    service = EstudiosRealizadosService()
    if request.method == 'POST':
        data = {
            'id': int(request.form['id']),
            'titulo': request.form['titulo'],
            'universidad': request.form['universidad'],
            'fecha': request.form['fecha'],
            'tipo': request.form['tipo'],
            'ciudad': request.form['ciudad'],
            'docente': int(request.form['docente']),
            'ins_acreditada': int(request.form['ins_acreditada']),
            'metodologia': request.form['metodologia'],
            'perfil_egresado': request.form['perfil_egresado'],
            'pais': request.form['pais']
        }
        if service.update(id, data):
            flash('Estudio actualizado exitosamente', 'success')
            return redirect(url_for('estudios_realizados.list'))
        else:
            flash('Error al actualizar el estudio', 'error')

    estudio = service.get_by_id(id)
    if estudio is None:
        flash('Estudio no encontrado', 'error')
        return redirect(url_for('estudios_realizados.list'))

    docente_service = DocenteService()
    docentes = docente_service.get_all()
    return render_template('estudios_realizados/edit.html', estudio=estudio, docentes=docentes, registro=estudio)


@estudios_realizados_bp.route('/<int:id>/delete', methods=['POST'])
def delete(id):
    service = EstudiosRealizadosService()
    if service.delete(id):
        flash('Estudio eliminado exitosamente', 'success')
    else:
        flash('Error al eliminar el estudio', 'error')
    return redirect(url_for('estudios_realizados.list'))