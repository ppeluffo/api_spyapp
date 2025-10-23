#!/home/pablo/Spymovil/python/proyectos/API_SPYAPP/.venv/bin/python3

from utilidades.tokens import token_is_valid, gen_new_token
from flask_jwt_extended import get_jwt_identity

class JwtService:
    """
    """
    def __init__(self, repositorio, logger):
        self.users_repo = repositorio
        self.logger = logger

    def jwtrenew(self):
        """
        """
        self.logger.debug("")

        # Valido el token de acceso
        if token_is_valid(repositorio=self.users_repo, logger=self.logger):
            # Genero un JWT nuevo de acceso y otro de refresh
            current_user = get_jwt_identity()
            token = gen_new_token(repositorio=self.users_repo, logger=self.logger, username=current_user, exp_hours=1)            
            refresh_token = gen_new_token(repositorio=self.users_repo, logger=self.logger, username=current_user, exp_hours=24)   
            return {'status_code':200, 'JWT': token, 'RJWT': refresh_token}
        else:
            return {'status_code':502 }
        
