#!/home/pablo/Spymovil/python/proyectos/API_SPYAPP/.venv/bin/python3

from flask_restful import Resource, reqparse
from dependency_injector.wiring import inject, Provide
from container import Container
from servicios.login_service import LoginService

class LoginResource(Resource):
    """
    """
    @inject
    def __init__(self, service: LoginService = Provide[Container.login_service], logger = Provide[Container.logger]):
        self.login_service = service        
        self.logger = logger

    def post(self):

        self.logger.debug("")

        parser = reqparse.RequestParser()
        parser.add_argument('username',type=str,location='json',required=True)
        parser.add_argument('password',type=str,location='json',required=True)
        args=parser.parse_args()
        username = args['username']
        password = args['password']

        self.logger.debug(f"username={username}")

        # Solicito el servicio correspondiente. Devuelve un diccionario
        d_rsp = self.login_service.login(username,password)
        assert isinstance(d_rsp, dict)

        status_code = d_rsp.get('status_code',0)
        if status_code == 200:
            token = d_rsp.get('JWT','')
            refresh_token = d_rsp.get('RJWT')
            d_rsp = { 'JWT': token, 'RJWT': refresh_token }
            return d_rsp, 200
        else:
            return {}, 502

    
    
    