#!/home/pablo/Spymovil/python/proyectos/API_SPYAPP/.venv/bin/python3

from flask_restful import Resource, reqparse
from dependency_injector.wiring import inject, Provide
from container import Container
from servicios.securitycode_service import SecurityCodeService

class SecurityCodeResource(Resource):
    """
    Solicita un código para cambio de contraseña.
    Si el usuario existe, se genera un código que se manda por email al usuario.
    No retorna nada ya que no se verifica si el usuario existe o no.
    Si existe se manda: si no existe no se manda.

    El username lo extraemos del jwt
    
    """

    @inject
    def __init__(self, service: SecurityCodeService = Provide[Container.securitycode_service], logger = Provide[Container.logger]):
        self.securitycode_service = service        
        self.logger = logger

    def post(self):
        """
        Solo pido el username ya que el usuario no tiene password por lo que no se
        pudo autentificar y por lo tanto no tiene un jwt valido
        """
        self.logger.debug("")

        parser = reqparse.RequestParser()
        parser.add_argument('username',type=str,location='json',required=True)
        args=parser.parse_args()
        username = args['username']

        d_rsp = self.securitycode_service.gen_passwordcode(username=username)
        assert isinstance(d_rsp, dict)

        status_code = d_rsp.get('status_code',0)
        if status_code == 200:
            return {}, 200
        else:
            return {}, 502
        