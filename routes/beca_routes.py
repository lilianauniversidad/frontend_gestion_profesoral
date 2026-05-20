from flask import Blueprint, render_template, request, redirect, url_for, flash
from services.beca_service import BecaService
from services.estudios_realizados_service import EstudiosRealizadosService

beca_bp = Blueprint('beca', __name__, url_prefix='/api/beca')


@beca_bp.route('/')
def list():
    service = BecaService()
    becas = service.get_all()
    return render_template('beca/list.html', becas=becas)


@beca_bp.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        data = {
            'estudios': int(request.form['estudios']),
            'tipo': request.form['tipo'],
            'institucion': request.form['institucion'],
            'fecha_inicio': request.form['fecha_inicio'],
            'fecha_fin': request.form.get('fecha_fin', '') or None
        }
        service = BecaService()
        if service.create(data):
            flash('Beca creada exitosamente', 'success')
            return redirect(url_for('beca.list'))
        else:
            flash('Error al crear la beca', 'error')

    estudio_service = EstudiosRealizadosService()
    estudios = estudio_service.get_all()
    return render_template('beca/create.html', estudios=estudios, registro=None)


@beca_bp.route('/<int:estudios>')
def detail(estudios):
    service = BecaService()
    beca = service.get_by_id(estudios)
    if beca is None:
        flash('Beca no encontrada', 'error')
        return redirect(url_for('beca.list'))
    return render_template('beca/detail.html', beca=beca)


@beca_bp.route('/<int:estudios>/edit', methods=['GET', 'POST'])
def edit(estudios):
    service = BecaService()
    if request.method == 'POST':
        data = {
            'tipo': request.form['tipo'],
            'institucion': request.form['institucion'],
            'fecha_inicio': request.form['fecha_inicio'],
            'fecha_fin': request.form.get('fecha_fin', '') or None
        }
        if service.update(estudios, data):
            flash('Beca actualizada exitosamente', 'success')
            return redirect(url_for('beca.list'))
        else:
            flash('Error al actualizar la beca', 'error')

    beca = service.get_by_id(estudios)
    if beca is None:
        flash('Beca no encontrada', 'error')
        return redirect(url_for('beca.list'))

    estudio_service = EstudiosRealizadosService()
    estudios = estudio_service.get_all()
    return render_template('beca/edit.html', beca=beca, estudios=estudios, registro=beca)


@beca_bp.route('/<int:estudios>/delete', methods=['POST'])
def delete(estudios):
    service = BecaService()
    if service.delete(estudios):
        flash('Beca eliminada exitosamente', 'success')
    else:
        flash('Error al eliminar la beca', 'error')
    return redirect(url_for('beca.list'))