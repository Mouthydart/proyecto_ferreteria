from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.orm import  sessionmaker

#SQLite (creara un archivo inventario.db automaticamente en la carpeta)
DATABASE_URL = "sqlite:///./inventario.db"

#configuracion del motor de conexion
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread":False}
)

#Crear una "Sesion" para interacturar con la base de datos
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

#Base que usaran los modelos 
Base = declarative_base()

#Dependencia para obtener una sesion de base de datos en cada peticion
def get_db():
    db = SessionLocal()
    try:
        yield
    finally:
        db.close()