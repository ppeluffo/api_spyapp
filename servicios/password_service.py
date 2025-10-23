#!/home/pablo/Spymovil/python/proyectos/API_SPYAPP/.venv/bin/python3

from utilidades.verify_password import verify_password

class PasswordService:

    def __init__(self, repositorio, logger):
        self.users_repo = repositorio
        self.logger = logger

    def passwordchange(self, username=None, password1=None,password2=None,passwd_code=None):
        """
        Verificamos que los datos sean valido y luego cambiamos la contraseña.
        """
        self.logger.debug("")
 
        # Usuario existe ?:
        if not self.users_repo.check_if_user_exists(username):
            self.logger.info(f"Usuario no existe")
            return {'status_code':502}
        
        # Contraseñas iguales:
        if password1 != password2:
            self.logger.info(f"password1 <> password2")
            return {'status_code':502}
        
        # Contraseñas válidas:
        if not verify_password(self.logger, password1):
            self.logger.info(f"password no valida")
            return {'status_code':502}
        
        if passwd_code is None:
            self.logger.info(f"code no valido")
            return {'status_code':502}
        
        if not self.users_repo.update_password(username,password1,passwd_code):
           self.logger.info(f"update_password error")
           return {'status_code':502}
           
        return {'status_code': 200}
            


