#!/home/pablo/Spymovil/python/proyectos/API_SPYAPP/.venv/bin/python3

import os

#
PGSQL_HOST_LOCAL = os.getenv( "PGSQL_HOST_LOCAL", "127.0.0.1")
PGSQL_PORT_LOCAL = os.getenv( "PGSQL_PORT_LOCAL", "5435")
PGSQL_USER_LOCAL = os.getenv( "PGSQL_USER_LOCAL", "admin")
PGSQL_PASSWD_LOCAL = os.getenv( "PGSQL_PASSWD_LOCAL", "pexco599")
PGSQL_BD_LOCAL = os.getenv( "PGSQL_BD_LOCAL", "spyapp")
PGSQL_URL_LOCAL = f"postgresql+psycopg2://{PGSQL_USER_LOCAL}:{PGSQL_PASSWD_LOCAL}@{PGSQL_HOST_LOCAL}:{PGSQL_PORT_LOCAL}/{PGSQL_BD_LOCAL}"

JWT_SECRET_KEY = "MySecretKey099"

MIN_LENGTH_PASSWORD = 8

LOG_LEVEL = os.getenv( "LOG_LEVEL", "DEBUG")
