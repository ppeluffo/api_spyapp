#!/home/pablo/Spymovil/python/proyectos/API_SPYAPP/.venv/bin/python3

from flask_restful import Resource, reqparse
from flask_jwt_extended import jwt_required
from dependency_injector.wiring import inject, Provide
from container import Container
from servicios.jwt_service import JwtService

class JWTRenewResource(Resource):

    @inject
    def __init__(self, service: JwtService = Provide[Container.jwt_service], logger = Provide[Container.logger]):
        self.jwt_service = service        
        self.logger = logger

    @jwt_required()
    def post(self):
        """
        No recibimos parámetros. Solo el RJWT que viene en el header de autorizacion
        """
        self.logger.debug("")
        
        # Servicio
        d_rsp = self.jwtrenew_service.jwtrenew()
        assert isinstance(d_rsp, dict)

        status_code = d_rsp.get('status_code',0)
        if status_code == 200:
            token = d_rsp.get('JWT','')
            refresh_token = d_rsp.get('RJWT')
            d_rsp = { 'JWT': token, 'RJWT': refresh_token }
            return d_rsp, 200
        else:
            d_rsp = {}, 502
            return d_rsp, 


    