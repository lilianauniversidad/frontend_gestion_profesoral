from flask import Blueprint, render_template, request, redirect, url_for, flash
from services.intereses_futuros_service import InteresesFuturosService
from services.docente_service import DocenteService
from services.termino_clave_service import TerminoClaveService

intereses_futuros_bp = Blueprint('intereses_futuros', __name__, url_prefix='/api/intereses_futuros')


@intereses_futuros_bp.route('/')
def list():
    service = InteresesFuturosService()
    registros = service.get_all()
    return render_template('intereses_futuros/list.html', registros=registros)


@intereses_futuros_bp.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        data = {
            'docente': int(request.form['docente']),
            'termino_clave': request.form['termino_clave']
        }
        service = InteresesFuturosService()
        if service.create(data):
            flash('Registro creado exitosamente', 'success')
            return redirect(url_for('intereses_futuros.list'))
        else:
            flash('Error al crear el registro', 'error')

    docente_service = DocenteService()
    docentes = docente_service.get_all()
    termino_service = TerminoClaveService()
    terminos = termino_service.get_all()
    return render_template('intereses_futuros/create.html', docentes=docentes, terminos=terminos, registro=None)


@intereses_futuros_bp.route('/<int:docente>/<path:termino_clave>')
def detail(docente, termino_clave):
    service = InteresesFuturosService()
    registro = service.get_by_id(docente, termino_clave)
    if registro is None:
        flash('Registro no encontrado', 'error')
        return redirect(url_for('intereses_futuros.list'))
    return render_template('intereses_futuros/detail.html', registro=registro, docente=docente, termino_clave=termino_clave)


@intereses_futuros_bp.route('/<int:docente>/<path:termino_clave>/delete', methods=['POST'])
def delete(docente, termino_clave):
    service = InteresesFuturosService()
    if service.delete(docente, termino_clave):
        flash('Registro eliminado exitosamente', 'success')
    else:
        flash('Error al eliminar el registro', 'error')
    return redirect(url_for('intereses_futuros.list'))