from pydantic import BaseModel
from typing import Optional

class ConductorBase(BaseModel):
    nombre: str
    vehiculo: str
    patente: str
    estado: Optional[str] = "Disponible"
    
    calificacion: Optional[float] = 5.0
    cantidad_votos: Optional[int] = 1  
    propietario: str                   

class ConductorCreate(ConductorBase):
    pass

class ConductorUpdate(BaseModel):
    nombre: Optional[str] = None
    vehiculo: Optional[str] = None
    patente: Optional[str] = None
    estado: Optional[str] = None
    calificacion: Optional[float] = None
    cantidad_votos: Optional[int] = None
    propietario: Optional[str] = None

class Conductor(ConductorBase):
    id: int

    class Config:
        from_attributes = True