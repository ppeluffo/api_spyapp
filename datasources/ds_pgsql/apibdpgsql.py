#!/home/pablo/Spymovil/python/proyectos/API_SPYAPP/.venv/bin/python3
"""
REFS:
Autentificacion: https://www.geeksforgeeks.org/python/using-jwt-for-user-authentication-in-flask/

"""
from .models import Usuarios
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timezone, timedelta
import pytz

from config import settings

class ApiBdPgsql:

    def __init__(self, session_factory, logger):
        self.session_factory = session_factory
        self.logger = logger

    def createuser(self, username=None, password=None):
        """
        Ingresa un nuevo usuario a la BD si ya no esta.
        """
        self.logger.debug("")
        
        try:
            with self.session_factory() as session:
                existing_user = session.query(Usuarios).filter(Usuarios.username == username).first()
        except Exception as e:
            self.logger.error(f"{e}")
            return { 'status_code': 400, 'msg': e}
        
        if existing_user:
            self.logger.error(f"user exists")
            return { 'status_code': 502 }

        # El usuario no esta: lo creo
        hashed_password = generate_password_hash(password)
        try:
            with self.session_factory() as session:
                new_user = Usuarios( username=username, password=hashed_password)
                session.add(new_user)
                session.commit()
        except Exception as e:
            self.logger.error(f"{e}")
            return { 'status_code': 400, 'msg': e}
        
        return { 'status_code': 200 }
    
    def check_if_user_exists(self, username=None):
        """
        Verifica que exista una entrada con el username proporcionado en la BD     
        """
        self.logger.debug("")

        try:
            with self.session_factory() as session:
                user = session.query(Usuarios).filter(Usuarios.username == username).first()
        except Exception as e:
            self.logger.error(f"{e}")
            return { 'status_code': 400, 'msg': e}
        
        if user is None:
            d_rsp = { 'status_code': 404 }
        else:
            d_rsp = { 'status_code': 200, 'user': user }
        
        return d_rsp
    
    def validate_user_password(self, username=None, password=None):
        """
        Verifica que exista una entrada con el username/password proporcionadas en la BD
        """
        self.logger.debug("")
        
        try:
            with self.session_factory() as session:
                user = session.query(Usuarios).filter(Usuarios.username == username).first()
        except Exception as e:
            self.logger.error(f"{e}")
            return False
        
        if user is None:
            self.logger.debug(f"bduser is None")
            return False
        
        if not check_password_hash(user.password, password):
            self.logger.debug(f"check_password_hash ERR")
            return False
        
        return True
    
    def update_password(self, username=None, password=None, code=None):
        """
        El username,password,code ya estan chequeados del servicio que son válidos
        """
        self.logger.debug("")
        
        # Actualizo el registro:
        try:
            with self.session_factory() as session:
                user = session.query(Usuarios).filter(Usuarios.username == username, Usuarios.code == code).first()
                self.logger.debug(f"user={user}")
                if user:
                    # Verifico que el code no haya expirado( menos 1 hora)
                    fecha_expira_code = user.fecha_emision_code + timedelta(hours=1)
                    now = datetime.now(timezone.utc)
                    if fecha_expira_code < now:
                        return False
                    #
                    # Actualizo la passwd
                    hashed_password = generate_password_hash(password)
                    user.password = hashed_password
                    user.code = "000000"
                    #user.fecha_emision_code = datetime.now(pytz.utc)
                    user.fecha_emision_code = datetime.now(pytz.utc)
                    session.commit()
                else:
                    self.logger.debug(f"user|code not exists")
                    return False

        except Exception as e:
            self.logger.error(f"{e}")
            return False
        
        return True
    
    def update_passcode(self, username=None, code=None):
        """
        """
        self.logger.debug("")
        # Verify integridad de datos.
        if username is None:
            self.logger.info(f"username=None")
            return False
        
        if code is None:
            self.logger.info(f"code=None")
            return False
        
        now = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")
        # Actualizo el registro:
        try:
            with self.session_factory() as session:
                user = session.query(Usuarios).filter(Usuarios.username == username).first()
                user.code = code
                user.fecha_emision_code = datetime.now(timezone.utc)
                session.commit()
        except Exception as e:
            self.logger.error(f"{e}")
            return False

        return True
        



        
