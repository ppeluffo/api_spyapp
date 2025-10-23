#!/home/pablo/Spymovil/python/proyectos/API_SPYAPP/.venv/bin/python3

import re
from config import settings

def verify_password(logger=None, password=None):
    """
    """
    logger.debug("")
    
    if len(password) < settings.MIN_LENGTH_PASSWORD:  
        logger.info(f"length < min")  
        return False
    
    if not re.search(r"[A-Z]", password):
        logger.info(f"no tiene mayusculas")
        return False
    
    if not re.search(r"[a-z]", password):
        logger.info(f"no tiene minusculas")
        return False
    
    if not re.search(r"\d", password):
        logger.info(f"no tiene digitos")
        return False

    if not re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>\/?]", password):
        logger.info(f"no tiene char especiales")
        return False
    
    return True
    