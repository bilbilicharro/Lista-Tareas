from flask import Blueprint, render_template, request, redirect, url_for, g, flash
from werkzeug.exceptions import abort
from todor import database
from .models import User, Tarea
import functools
from datetime import datetime

bp = Blueprint('tareas', __name__, url_prefix="/tareas")

def login_required(view):
    @functools.wraps(view)
    def wrapped_view(**kwargs):
        if g.user is None:
            return redirect(url_for('auth.login'))
        return view(**kwargs)
    return wrapped_view

@bp.route('/lista')
@login_required
def index():
    tareas = Tarea.query.filter_by(created_by=g.user.id).all()
    return render_template('tareas/index.html', tareas=tareas)

@bp.route('/create', methods=('GET', 'POST'))
@login_required
def create():
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        category = request.form.get('category')
        due_date_str = request.form.get('due_date')
        
        due_date = None
        if due_date_str:
            try:
                due_date = datetime.strptime(due_date_str, '%Y-%m-%d').date()
            except ValueError:
                pass

        error = None

        if not title:
            error = 'El título es requerido.'

        if error is not None:
            flash(error)
        else:
            tarea = Tarea(g.user.id, title, description, due_date=due_date, category=category)
            database.session.add(tarea)
            database.session.commit()
            return redirect(url_for('tareas.index'))

    return render_template('tareas/create.html')

def get_tarea(id):
    tarea = Tarea.query.get_or_404(id)
    if tarea.created_by != g.user.id:
        abort(403)
    return tarea

@bp.route('/update/<int:id>', methods=('GET', 'POST'))
@login_required
def update(id):
    tarea = get_tarea(id)

    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        category = request.form.get('category')
        due_date_str = request.form.get('due_date')
        
        due_date = None
        if due_date_str:
            try:
                due_date = datetime.strptime(due_date_str, '%Y-%m-%d').date()
            except ValueError:
                pass

        error = None

        if not title:
            error = 'El título es requerido.'

        if error is not None:
            flash(error)
        else:
            tarea.title = title
            tarea.description = description
            tarea.category = category
            tarea.due_date = due_date
            database.session.commit()
            return redirect(url_for('tareas.index'))

    return render_template('tareas/update.html', tarea=tarea)

@bp.route('/update-estado/<int:id>')
@login_required
def update_estado(id):
    tarea = get_tarea(id)
    tarea.state = not tarea.state
    database.session.commit()
    return redirect(url_for('tareas.index'))

@bp.route('/delete/<int:id>')
@login_required
def delete(id):
    tarea = get_tarea(id)
    database.session.delete(tarea)
    database.session.commit()
    return redirect(url_for('tareas.index'))
