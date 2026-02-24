from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy


database = SQLAlchemy()

def crear_app():
    apli = Flask(__name__)
    apli.config.from_mapping(
        DEBUG = True,
        SECRET_KEY='dev',
        SQLALCHEMY_DATABASE_URI='sqlite:///tareas.db',
    )
    database.init_app(apli)
    
    from . import tareas
    apli.register_blueprint(tareas.bp)
    from . import auth
    apli.register_blueprint(auth.bp)
    @apli.route("/")
    def index():
        return render_template('index.html')
    with apli.app_context():
        database.create_all()
    return apli

if __name__ == "__main__":
    apli = crear_app()
    apli.run()