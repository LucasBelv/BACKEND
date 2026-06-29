import os
from flask import Flask

from app.routes.prueba import bp as pruebas_bp
from app.routes.usuarios import bp as usuarios_bp
from app.extensions import db, migrate, jwt

def create_app():
    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///./prueba.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY", "claveseguraporfavor")

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    # Registro los blueprints
    app.register_blueprint(pruebas_bp)
    app.register_blueprint(usuarios_bp)

    return app