#!/home/pablo/Spymovil/python/proyectos/API_SPYAPP/.venv/bin/python3
"""
Esta api implementa entrypoints(resources) que se implementan en clases
individuales en Resources.
Cada uno de estos tiene un correspondiente Servicio
Luego, los servicios si requieren acceder a una base de datos u otro datasource
lo hacen a travéz de un Repositorio
Este Repositorio es el que decide de que datasource brinda la información

RESOURCES:
Implemento el entrypoint.
Leo los parámetros del request, los proceso enviandoselos al servicio correspondiente
y luego devuelvo la respuesta.

SERVICIOS:
Realiza el negocio.
Si necesita datos de una fuente, lo solicita a travéz del repositorio.

Todos deben devolver siempre un diccionario donde el primer campo es 'success' que es True/False

"""
# Paso 1: Importo los módulos necesarios
import logging
from config import settings

from flask import Flask
from flask_restful import Api
from flask_jwt_extended import JWTManager

from resources import login_resource
from resources import createuser_resource
from resources import jwt_resource
from resources import securitycode_resource
from resources import password_resource

from utilidades.login_config import configure_logger

from container import Container

def create_app(gunicorn: bool = False):

    app = Flask(__name__)

    # Setup the Flask-JWT-Extended extension
    app.config["JWT_SECRET_KEY"] = settings.JWT_SECRET_KEY
    jwt = JWTManager(app)
    api = Api(app)

    container = Container()
    # Sobrescribir logger según modo
    container.logger.override(configure_logger("api-spyapp", gunicorn=gunicorn))
    container.init_resources()
    container.wire(modules=[__name__])

    api.add_resource( login_resource.LoginResource, '/api_spyapp/login')
    api.add_resource( createuser_resource.CreateUserResource, '/api_spyapp/create_user')
    api.add_resource( jwt_resource.JWTRenewResource, '/api_spyapp/jwt_renew') 
    api.add_resource( securitycode_resource.SecurityCodeResource, '/api_spyapp/gen_password_code')
    api.add_resource( password_resource.PasswordChangeResource, '/api_spyapp/password_change')

    return app

if __name__ != '__main__':
    gunicorn_logger = logging.getLogger('gunicorn.error')
    app = create_app(gunicorn=True)
    app.logger.handlers = gunicorn_logger.handlers
    app.logger.setLevel(gunicorn_logger.level)
    app.logger.info('Starting API SpyAPP...')


# Lineas para cuando corre en modo independiente
if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=3000, debug=True)

