#!/home/pablo/Spymovil/python/proyectos/API_SPYAPP/.venv/bin/python3

import random


class SecurityCodeService:
    """
    Genera un nuevo codigo que lo deja almacenado en la BD para cuando
    el usuario quiera cambiar la contraseña.

    En principio NO controlo cuantas veces solicita el cambio. Podriamos en un
    futuro agregar que no haga mas de 5 solicitudes por día.
    """

    def __init__(self, repositorio, logger):
        self.users_repo = repositorio
        self.logger = logger

    def gen_passwordcode(self, username=None):

        self.logger.debug("")

        # Genero un nuevo código y fecha de emisión.

        #Genera un codigo de 6 dígitos aleatorios
        new_code = random.randint(100000, 999999)
        self.logger.debug(f"code={new_code}")

        # Si el usuario existe, actualizo el registo con el codigo y mando el mail
        if self.users_check_if_user_exists(username):
            if self.users_repo.update_passcode(username, new_code):
                # SEND MAIL
                # ......
                return { 'success': True }

        return { 'success': False }