#!/home/pablo/Spymovil/python/proyectos/API_SPYAPP/.venv/bin/python3

from utilidades.tokens import token_is_valid, gen_new_token

class LoginService:
    """
    """
    def __init__(self, repositorio, logger):
        self.users_repo = repositorio
        self.logger = logger

    def login(self, username = None, password = None):
        """
        """
        self.logger.debug("")

        if self.users_repo.validate_user_password(username,password):
            # Genero los tokens.
            token = gen_new_token(repositorio=self.users_repo, logger=self.logger, username=username, exp_hours=1)
            refresh_token = gen_new_token(repositorio=self.users_repo, logger=self.logger, username=username, exp_hours=24)           
            return {'status_code':200, 'JWT': token, 'RJWT': refresh_token}
        else:
            return {'status_code':502 }
        

