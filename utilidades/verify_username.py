#!/home/pablo/Spymovil/python/proyectos/API_SPYAPP/.venv/bin/python3

import re

def verify_username(logger=None, username=None):
    """
    Verifica que sea una direccion de email.
    Debe tener un @ y un .
    """
    logger.debug("")

    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if re.match(pattern, username) is None:
        return False
    else:
        return True
    