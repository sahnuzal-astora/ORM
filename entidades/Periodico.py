"""
Entidad Periódico
=================

Modelo de Periódico con SQLAlchemy y esquemas de validación con Pydantic.
"""

from sqlalchemy import Column, Integer, String, Boolean, Date
from pydantic import BaseModel, Field, validator
from datetime import datetime, date
from typing import Optional, List

from ..database.database import Base


class Periodico(Base):
    """
    Modelo de Periódico que representa la tabla 'periodicos'
    
    Atributos:
        id: Identificador único del periódico
        titulo: Nombre del periódico
        autor: Redactor o responsable
        anio: Año de publicación
        fecha_publicacion: Fecha exacta de publicación
        disponible: Estado de disponibilidad del periódico
    """
    
    __tablename__ = "periodicos"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String(150), nullable=False, index=True)
    autor = Column(String(100), nullable=False)
    anio = Column(Integer, nullable=False)
    fecha_publicacion = Column(Date, nullable=False)
    disponible = Column(Boolean, default=True, nullable=False)
    
    def __repr__(self):
        """Representación en string del objeto Periódico"""
        return f"<Periodico(id={self.id}, titulo='{self.titulo}', fecha_publicacion={self.fecha_publicacion}, disponible={self.disponible})>"
    
    def to_dict(self):
        """Convierte el objeto a un diccionario"""
        return {
            "id": self.id,
            "titulo": self.titulo,
            "autor": self.autor,
            "anio": self.anio,
            "fecha_publicacion": self.fecha_publicacion.isoformat() if self.fecha_publicacion else None,
            "disponible": self.disponible
        }


# ==============================
# Esquemas Pydantic
# ==============================

class PeriodicoBase(BaseModel):
    """Esquema base para Periódico"""
    titulo: str = Field(..., min_length=2, max_length=150, description="Título del periódico")
    autor: str = Field(..., min_length=2, max_length=100, description="Autor del periódico")
    anio: int = Field(..., ge=1500, le=datetime.now().year, description="Año de publicación")
    fecha_publicacion: date = Field(..., description="Fecha de publicación")
    disponible: bool = Field(True, description="Estado de disponibilidad")
    
    @validator("titulo")
    def validar_titulo(cls, v):
        if not v.strip():
            raise ValueError("El título no puede estar vacío")
        return v.strip().title()
    
    @validator("autor")
    def validar_autor(cls, v):
        if not v.strip():
            raise ValueError("El autor no puede estar vacío")
        return v.strip().title()
    
    @validator("fecha_publicacion")
    def validar_fecha(cls, v):
        if v > date.today():
            raise ValueError("La fecha de publicación no puede ser futura")
        return v


class PeriodicoCreate(PeriodicoBase):
    """Esquema para crear un nuevo periódico"""
    pass


class PeriodicoUpdate(BaseModel):
    """Esquema para actualizar un periódico existente"""
    titulo: Optional[str] = Field(None, min_length=2, max_length=150)
    autor: Optional[str] = Field(None, min_length=2, max_length=100)
    anio: Optional[int] = Field(None, ge=1500, le=datetime.now().year)
    fecha_publicacion: Optional[date] = None
    disponible: Optional[bool] = None
    
    @validator("titulo")
    def validar_titulo(cls, v):
        if v is not None and not v.strip():
            raise ValueError("El título no puede estar vacío")
        return v.strip().title() if v else v
    
    @validator("autor")
    def validar_autor(cls, v):
        if v is not None and not v.strip():
            raise ValueError("El autor no puede estar vacío")
        return v.strip().title() if v else v
    
    @validator("fecha_publicacion")
    def validar_fecha(cls, v):
        if v and v > date.today():
            raise ValueError("La fecha de publicación no puede ser futura")
        return v


class PeriodicoResponse(PeriodicoBase):
    """Esquema para respuesta de periódico"""
    id: int
    
    class Config:
        from_attributes = True


class PeriodicoListResponse(BaseModel):
    """Esquema para lista de periódicos"""
    periodicos: List[PeriodicoResponse]
    total: int
    pagina: int
    por_pagina: int
    
    class Config:
        from_attributes = True
