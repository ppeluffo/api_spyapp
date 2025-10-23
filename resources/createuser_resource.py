#!/home/pablo/Spymovil/python/proyectos/API_SPYAPP/.venv/bin/python3

from flask_restful import Resource, reqparse
from dependency_injector.wiring import inject, Provide
from container import Container
from servicios.createuser_service import CreateUserService

class CreateUserResource(Resource):

    @inject
    def __init__(self, service: CreateUserService = Provide[Container.createuser_service], logger = Provide[Container.logger]):
        self.createUser_service = service        
        self.logger = logger

    def post(self):
        """
        """
        self.logger.debug("")
    
        parser = reqparse.RequestParser()
        parser.add_argument('username',type=str,location='json',required=True)
        parser.add_argument('password',type=str,location='json',required=True)
        args=parser.parse_args()
        username = args['username']
        password = args['password']
        self.logger.info(f"username={username},password={password}")

        d_rsp = self.createUser_service.createuser(username,password)
        assert isinstance(d_rsp, dict)
        status_code = d_rsp.get('status_code',0)
        if status_code == 200:
            return {'rsp':'OK'}, status_code
        else:
            return {'rsp':'ERR'}, status_code

    