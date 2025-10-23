#!/home/pablo/Spymovil/python/proyectos/API_SPYAPP/.venv/bin/python3

from dependency_injector import containers, providers
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from servicios.createuser_service import CreateUserService
from servicios.jwt_service import JwtService
from servicios.login_service import LoginService
from servicios.password_service import PasswordService
from servicios.securitycode_service import SecurityCodeService

from repositorios.users_repo import UsersRepo

from datasources.ds_pgsql.apibdpgsql import ApiBdPgsql

from utilidades.login_config import configure_logger

from config import settings

class Container(containers.DeclarativeContainer):
    
    wiring_config = containers.WiringConfiguration(
        modules=[
                 "resources.createuser_resource",
                 "resources.jwt_resource", 
                 "resources.login_resource",
                 "resources.password_resource",
                 "resources.securitycode_resource", 
                 ]
    )

    # Logger (singleton compartido)
    logger = providers.Singleton(configure_logger, name="api-spyapp")

    config = providers.Configuration()

    # Engine y session factory BDLOCAL
    engine_pgsql = providers.Singleton(
        create_engine,
        url=settings.PGSQL_URL_LOCAL, 
        echo=False, 
        isolation_level="AUTOCOMMIT", 
        connect_args={'connect_timeout': 5}
    )

    session_pgsql = providers.Singleton(
        sessionmaker,
        bind = engine_pgsql
    )
    
    # Datasources
    ds_pgsql = providers.Factory( ApiBdPgsql, session_factory = session_pgsql, logger=logger )

    # Repositorios
    users_repo = providers.Factory(UsersRepo, ds_pgsql=ds_pgsql, logger=logger)
 
    # Resources
    createuser_service = providers.Factory(CreateUserService, repositorio=users_repo, logger=logger)
    jwt_service = providers.Factory(JwtService, repositorio=users_repo, logger=logger)
    login_service = providers.Factory(LoginService, repositorio=users_repo, logger=logger)
    password_service = providers.Factory(PasswordService, repositorio=users_repo, logger=logger)
    securitycode_service = providers.Factory(SecurityCodeService, repositorio=users_repo, logger=logger)
    
