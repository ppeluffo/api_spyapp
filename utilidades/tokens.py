#!/home/pablo/Spymovil/python/proyectos/API_SPYAPP/.venv/bin/python3

import jwt
from flask_jwt_extended import get_jwt_identity, get_jwt
from flask_jwt_extended import create_access_token
from datetime import datetime, timezone, timedelta
from config import settings

def token_is_valid(repositorio=None, logger=None, token=None):
    """
    Para verificar que sea valido chequeamos que el usuario exista
    y que el token no haya expirado
    La fecha que trae el JWT es tipo str asi que la pasamos a datetime.
    Retorna TRUE / FALSE
    """
    logger.debug("")

    if token is None:
        # Extraigo los datos del token con flask-jwt-extended
        current_user = get_jwt_identity()
        claims = get_jwt()
        expiration_date = claims.get('expiration','ERROR')
    else:
        payload = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=["HS256"])
        current_user = payload['username']
        expiration_date = payload['expiration']

    dt_expiracion = datetime.fromisoformat(expiration_date)

    d_rsp = repositorio.check_if_user_exists(current_user)
    assert isinstance(d_rsp,dict)
    status_code = d_rsp.get('status_code',0)

    if status_code==200 and ( datetime.now(timezone.utc) < dt_expiracion ):
        logger.debug(f"Token valid")
        return True
    
    logger.debug(f"Token invalid")
    return False

def gen_new_token(repositorio=None, logger=None, username=None, exp_hours=None):
    """
    Los datetime no son serializables JSON. Los convierto a string con isoformat()
    """
    logger.debug("")

    expiration_str = (datetime.now(timezone.utc) + timedelta(hours=exp_hours)).isoformat()
    additional_claims = {"expiration": expiration_str}
    access_token = create_access_token(username, additional_claims=additional_claims)
    return access_token

