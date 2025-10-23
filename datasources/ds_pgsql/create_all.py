#!/home/pablo/Spymovil/python/proyectos/API_SPYAPP/.venv/bin/python3

import os
#
PGSQL_HOST_LOCAL = os.getenv( "PGSQL_HOST_LOCAL", "127.0.0.1")
PGSQL_PORT_LOCAL = os.getenv( "PGSQL_PORT_LOCAL", "5435")
PGSQL_USER_LOCAL = os.getenv( "PGSQL_USER_LOCAL", "admin")
PGSQL_PASSWD_LOCAL = os.getenv( "PGSQL_PASSWD_LOCAL", "pexco599")
PGSQL_BD_LOCAL = os.getenv( "PGSQL_BD_LOCAL", "spyapp")
PGSQL_URL_LOCAL = f"postgresql+psycopg2://{PGSQL_USER_LOCAL}:{PGSQL_PASSWD_LOCAL}@{PGSQL_HOST_LOCAL}:{PGSQL_PORT_LOCAL}/{PGSQL_BD_LOCAL}"

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker

from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
import pytz # For creating timezone-aware datetime objects

engine = create_engine(url=PGSQL_URL_LOCAL, echo=False, isolation_level="AUTOCOMMIT", connect_args={'connect_timeout': 5})
Session = sessionmaker(bind=engine)
session = Session()

Base = declarative_base()

class Usuarios(Base):

    __tablename__ = 'usuarios'

    id = Column(Integer(), primary_key=True, autoincrement=True)
    username = Column(String(50), nullable=False, index=True)
    code = Column(String(50), nullable=True, default='000000')
    fecha_emision_code = Column(DateTime(timezone=True), nullable=True, default=datetime.now(pytz.utc))
    password = Column(String(512), nullable=False)

    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.fecha_emision_code = None
        self.code = None

    def __repr__(self):
        return f'Usuario({self.username}, {self.password}, {self.fecha_emision_code}, {self.code})'

    def __str__(self):
        return self.username
    

def create_all():
    print("Creando base...")
    Base.metadata.create_all( engine )

if __name__ == "__main__":
    create_all()
    