from sqlalchemy import Column, Integer, String, Float
from .database import Base

class Conductor(Base):
    __tablename__ = "conductores"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, index=True)
    vehiculo = Column(String)
    patente = Column(String)
    estado = Column(String, default="Disponible")
    
    calificacion = Column(Float, default=5.0)
    cantidad_votos = Column(Integer, default=1) 
    propietario = Column(String, index=True)    