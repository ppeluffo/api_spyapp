#!/home/pablo/Spymovil/python/proyectos/API_SPYAPP/.venv/bin/python3


class UsersRepo:
    """
    Repositorio que se encarga de ver si el usuario existe o no.
    Le pregunta al datasource bdLocal.
    """

    def __init__(self, ds_pgsql, logger):
        self.ds_pgsql = ds_pgsql
        self.logger = logger   

    def check_if_user_exists(self, username=None):
        """
        """
        self.logger.debug("")

        return self.ds_pgsql.check_if_user_exists(username)
      
    def createuser(self, username=None, password=None):
        """
        """
        self.logger.debug("")
    
        res = self.ds_pgsql.createuser(username, password)
        return res
    
    def validate_user_password(self, username = None, password = None):
        """
        """
        self.logger.debug("")
        return self.ds_pgsql.validate_user_password(username, password)

    def update_password(self, username=None, password=None, code=None):
        """
        """
        self.logger.debug("")
        return self.ds_pgsql.update_password(username, password, code)

    def update_passcode(self, username=None, code=None):
        """
        """
        self.logger.debug("")
        return self.datasource.update_passcode(username=username, code=code)
    
    
