from flask import Blueprint, render_template, request, redirect, url_for, flash
from services.apoyo_profesoral_service import ApoyoProfesoralService
from services.estudios_realizados_service import EstudiosRealizadosService

apoyo_profesoral_bp = Blueprint('apoyo_profesoral', __name__, url_prefix='/api/apoyo_profesoral')


@apoyo_profesoral_bp.route('/')
def list():
    service = ApoyoProfesoralService()
    apoyos = service.get_all()
    return render_template('apoyo_profesoral/list.html', apoyos=apoyos)


@apoyo_profesoral_bp.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        data = {
            'estudios': int(request.form['estudios']),
            'con_apoyo': int(request.form['con_apoyo']),
            'institucion': request.form['institucion'],
            'tipo': request.form['tipo']
        }
        service = ApoyoProfesoralService()
        if service.create(data):
            flash('Apoyo creado exitosamente', 'success')
            return redirect(url_for('apoyo_profesoral.list'))
        else:
            flash('Error al crear el apoyo', 'error')

    estudio_service = EstudiosRealizadosService()
    estudios = estudio_service.get_all()
    return render_template('apoyo_profesoral/create.html', estudios=estudios, registro=None)


@apoyo_profesoral_bp.route('/<int:estudios>')
def detail(estudios):
    service = ApoyoProfesoralService()
    apoyo = service.get_by_id(estudios)
    if apoyo is None:
        flash('Apoyo no encontrado', 'error')
        return redirect(url_for('apoyo_profesoral.list'))
    return render_template('apoyo_profesoral/detail.html', apoyo=apoyo)


@apoyo_profesoral_bp.route('/<int:estudios>/edit', methods=['GET', 'POST'])
def edit(estudios):
    service = ApoyoProfesoralService()
    if request.method == 'POST':
        data = {
            'con_apoyo': int(request.form['con_apoyo']),
            'institucion': request.form['institucion'],
            'tipo': request.form['tipo']
        }
        if service.update(estudios, data):
            flash('Apoyo actualizado exitosamente', 'success')
            return redirect(url_for('apoyo_profesoral.list'))
        else:
            flash('Error al actualizar el apoyo', 'error')

    apoyo = service.get_by_id(estudios)
    if apoyo is None:
        flash('Apoyo no encontrado', 'error')
        return redirect(url_for('apoyo_profesoral.list'))

    estudio_service = EstudiosRealizadosService()
    estudios = estudio_service.get_all()
    return render_template('apoyo_profesoral/edit.html', apoyo=apoyo, estudios=estudios, registro=apoyo)


@apoyo_profesoral_bp.route('/<int:estudios>/delete', methods=['POST'])
def delete(estudios):
    service = ApoyoProfesoralService()
    if service.delete(estudios):
        flash('Apoyo eliminado exitosamente', 'success')
    else:
        flash('Error al eliminar el apoyo', 'error')
    return redirect(url_for('apoyo_profesoral.list'))