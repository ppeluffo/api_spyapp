#!/home/pablo/Spymovil/python/proyectos/API_SPYAPP/.venv/bin/python3

from flask_restful import Resource, reqparse
from dependency_injector.wiring import inject, Provide
from container import Container
from servicios.password_service import PasswordService

class PasswordChangeResource(Resource):
    """
    Procesa los requests de solicitud de cambio de contraseña.
    Recibe las 2 contraseñas y el security code.
    """

    @inject
    def __init__(self, service: PasswordService = Provide[Container.password_service], logger = Provide[Container.logger]):
        self.password_service = service        
        self.logger = logger

    def post(self):
        """
        Solo pido el username ya que el usuario no tiene password por lo que no se
        pudo autentificar y por lo tanto no tiene un jwt valido
        """
        parser = reqparse.RequestParser()
        parser.add_argument('username',type=str,location='json',required=True)
        parser.add_argument('password1',type=str,location='json',required=True)
        parser.add_argument('password2',type=str,location='json',required=True)
        parser.add_argument('passwd_code',type=str,location='json',required=True)
        args=parser.parse_args()
        username = args['username']
        password1 = args['password1']
        password2 = args['password2']
        passwd_code = args['passwd_code']

        self.logger.debug("")
        d_rsp = self.passwordchange_service.passwordchange(username,
                                                            password1,
                                                            password2,
                                                            passwd_code)
        assert isinstance(d_rsp, dict)

        status_code = d_rsp.get('status_code',0)
        if status_code == 200:
            return {}, 200
        else:
            return {}, 502