from flask import (
    Blueprint, render_template, redirect, request, url_for, flash, session, g
    )
from werkzeug.security import generate_password_hash, check_password_hash
from .models import User
from todor import database


bp = Blueprint('auth', "__name__", url_prefix="/auth")

@bp.route('/register', methods=["GET", "POST"])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User(username, generate_password_hash(password))
        user_name = User.query.filter_by(username = username).first()
        error = None
        if user_name == None:
            database.session.add(user)
            database.session.commit()
        else:
            error = f"El usuario {username} ya existe" 
        flash(error)
        return redirect(url_for('auth.login'))
    return render_template('register.html')

@bp.route('/login', methods=["GET", "POST"])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username = username).first()
        error = None
        if user == None or not check_password_hash(user.password, password):
            error = "El usuario o la contraseña no son correctos"
        else:
            session.clear() 
            session['user_id']= user.id
            return redirect(url_for('tareas.index'))
        flash(error)
        return redirect(url_for('auth.login'))
    return render_template('login.html')
@bp.before_app_request
def load_logged_in_user():
    user_id = session.get('user_id')
    if user_id is None:
        g.user = None
    else:
        g.user = User.query.get_or_404(user_id)

@bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

import functools

def requerida_aut(view):
    @functools.wraps(view)
    def wrapped_view(**kwargs):
        if g.user is None:
            return redirect(url_for('auth.login'))
        return view(**kwargs)
    return wrapped_view