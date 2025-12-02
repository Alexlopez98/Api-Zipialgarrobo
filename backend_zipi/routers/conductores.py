from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List


from .. import models, schemas
from ..database import get_db


router = APIRouter(
    prefix="/conductores",    
    tags=["conductores"]      
)




@router.post("/", response_model=schemas.Conductor)
def create_conductor(conductor: schemas.ConductorCreate, db: Session = Depends(get_db)):
    db_conductor = models.Conductor(**conductor.dict())
    db.add(db_conductor)
    db.commit()
    db.refresh(db_conductor)
    return db_conductor


@router.get("/por-usuario/{username}", response_model=schemas.Conductor)
def read_conductor_by_user(username: str, db: Session = Depends(get_db)):

    conductor = db.query(models.Conductor).filter(models.Conductor.propietario == username).first()
    if conductor is None:
        raise HTTPException(status_code=404, detail="Usuario no es conductor")
    return conductor


@router.get("/", response_model=List[schemas.Conductor])
def read_conductores(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    conductores = db.query(models.Conductor).offset(skip).limit(limit).all()
    return conductores


@router.get("/{conductor_id}", response_model=schemas.Conductor)
def read_conductor(conductor_id: int, db: Session = Depends(get_db)):
    conductor = db.query(models.Conductor).filter(models.Conductor.id == conductor_id).first()
    if conductor is None:
        raise HTTPException(status_code=404, detail="Conductor no encontrado")
    return conductor


@router.put("/{conductor_id}", response_model=schemas.Conductor)
def update_conductor(conductor_id: int, conductor: schemas.ConductorUpdate, db: Session = Depends(get_db)):
    db_conductor = db.query(models.Conductor).filter(models.Conductor.id == conductor_id).first()
    if db_conductor is None:
        raise HTTPException(status_code=404, detail="Conductor no encontrado")
    
    update_data = conductor.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_conductor, key, value)

    db.add(db_conductor)
    db.commit()
    db.refresh(db_conductor)
    return db_conductor


@router.delete("/{conductor_id}")
def delete_conductor(conductor_id: int, nombre_solicitante: str, db: Session = Depends(get_db)):
    db_conductor = db.query(models.Conductor).filter(models.Conductor.id == conductor_id).first()
    
    if db_conductor is None:
        raise HTTPException(status_code=404, detail="Conductor no encontrado")
    
    if db_conductor.propietario.strip() != nombre_solicitante.strip():
        raise HTTPException(
            status_code=403, 
            detail=f"No tienes permiso. Este conductor pertenece a {db_conductor.propietario}"
        )
    

    db.delete(db_conductor)
    db.commit()
    return {"message": "Conductor eliminado exitosamente"}


@router.patch("/{conductor_id}/calificar", response_model=schemas.Conductor)
def rate_conductor(conductor_id: int, estrellas: int, db: Session = Depends(get_db)):

    conductor = db.query(models.Conductor).filter(models.Conductor.id == conductor_id).first()
    
    if not conductor:
        raise HTTPException(status_code=404, detail="Conductor no encontrado")
    

    votos_actuales = conductor.cantidad_votos if conductor.cantidad_votos else 1
    promedio_actual = conductor.calificacion if conductor.calificacion else 5.0

    total_puntos = (promedio_actual * votos_actuales) + estrellas
    nuevos_votos = votos_actuales + 1
    nuevo_promedio = total_puntos / nuevos_votos
    

    conductor.cantidad_votos = nuevos_votos
    conductor.calificacion = round(nuevo_promedio, 1) 
    
    db.commit()
    db.refresh(conductor)
    return conductor