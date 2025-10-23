#!/home/pablo/Spymovil/python/proyectos/API_SPYAPP/.venv/bin/python3

import jwt
from datetime import datetime, timezone, timedelta
from config import settings
import re
import random
import pandas as pd
from flask_jwt_extended import create_access_token
from flask_jwt_extended import get_jwt_identity, get_jwt

# Para envio de emails con Google
# pip install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib

from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
import base64
from email.mime.text import MIMEText
import os

SCOPES = ["https://www.googleapis.com/auth/gmail.send"]

#----------------------------------------------------------------------------------------

def df_to_json(df: pd.DataFrame, orient: str = "records") -> list[dict]:
    """
    Convierte un DataFrame a una lista de dicts JSON-serializable.
    Todas las columnas datetime se convierten a strings ISO 8601.
    """
    if not isinstance(df, pd.DataFrame):
        raise ValueError("El argumento debe ser un DataFrame de pandas")

    # Convertir todas las columnas datetime ( hago un df.info() y veo que tipo de columnas tiene )
    for col in df.select_dtypes(include=["datetime64[ns]"]):
        df[col] = df[col].dt.strftime("%Y-%m-%d %H:%M:%S")

    return df.to_dict(orient=orient)

def token_get_payload(token):
    """
    Dado un JWT, extrae el diccionario del payload y lo retorna
    """
    try:
        payload = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=["HS256"])
        print(f"DEBUG,{__name__}: payload={payload}")
        return payload
    except Exception as e:
        print(f"DEBUG,{__name__}: token invalid, ERROR {e}")
        return None

def verify_code(repo, username=None, code=None):
    """
    Verifica que el código de cambio de contraseñas provisto sea el correcto
    con el que está en la BD y que sea válido.
    En la BD el code es un str pero aqui es un int.!!!
    """
    bd_code, bd_fecha_emision_code = repo.get_passwd_code(username)
    bd_code = int(bd_code)
    if (bd_code != code):
        print(f"DEBUG,{__name__}: bd_code != code")
        return False

    if ( datetime.now(timezone.utc) > bd_fecha_emision_code + timedelta(hours=1)):
        print(f"DEBUG,{__name__}: now > bd_fecha + 1h")
        return False
    
    print(f"DEBUG,{__name__}: OK")
    return True

def gmail_service():
    creds = None
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
            creds = flow.run_local_server(port=0)
        with open("token.json", "w") as token:
            token.write(creds.to_json())
    return build("gmail", "v1", credentials=creds)

def enviar_email_gmail_api(remitente, destinatario, asunto, cuerpo):
    """
    Ejemplo de uso
    enviar_email_gmail_api("tu_correo@gmail.com", "usuario@ejemplo.com", "Prueba API Gmail", "Este email fue enviado con la API de Gmail.")

    """
    service = gmail_service()
    message = MIMEText(cuerpo)
    message["to"] = destinatario
    message["from"] = remitente
    message["subject"] = asunto
    raw = base64.urlsafe_b64encode(message.as_bytes()).decode()
    
    try:
        send_message = (service.users().messages().send(userId="me", body={"raw": raw}).execute())
        print(f"INFO,{__name__}: Correo enviado")
    except Exception as e:
        print(f"DEBUG,{__name__}: ERROR {e}")

