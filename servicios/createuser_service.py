#!/home/pablo/Spymovil/python/proyectos/API_SPYAPP/.venv/bin/python3


from utilidades.verify_username import verify_username
from utilidades.verify_password import verify_password

class CreateUserService:
    """
    Servicio de crear un usuario nuevo.
    Verifica que no exista en la BDlocal.
    Si existe devuelve un error.
    Si no existe, lo crea.
    """
    def __init__(self, repositorio, logger):
        self.users_repo = repositorio
        self.logger = logger
        
    def createuser(self, username=None, password=None):
        """
        """
        self.logger.debug("")

        # Si el usuario existe, salgo
        d_rsp = self.users_repo.check_if_user_exists(username)
        assert isinstance(d_rsp, dict)
        status_code = d_rsp.get('status_code',0)
        if status_code == 200:
            self.logger.error(f"user_exists")
            return {'status_code': 502}
        
        # Verifico el username y password
        if not verify_username(self.logger, username):
            self.logger.error(f"verify_username fail")
            return {'status_code': 502}
        
        if not verify_password(self.logger, password):
            self.logger.error(f"verify_password fail")
            return {'status_code': 502}

        d_rsp = self.users_repo.createuser(username,password)
        assert isinstance(d_rsp, dict)
        status_code = d_rsp.get('status_code',0)
        if status_code == 200:
            return {'status_code': 200}
        else:
            self.logger.error(f"createuser fail")
            return {'status_code': 502}
