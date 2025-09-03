"""
Entidad Revista
===============

Modelo de Revista con SQLAlchemy y esquemas de validación con Pydantic.
"""

from sqlalchemy import Column, Integer, String, Boolean
from pydantic import BaseModel, Field, validator
from datetime import datetime
from typing import Optional, List

from ..database.database import Base


class Revista(Base):
    """
    Modelo de Revista que representa la tabla 'revistas'
    
    Atributos:
        id: Identificador único de la revista
        titulo: Título de la revista
        autor: Autor o editor de la revista
        anio: Año de publicación
        numero_edicion: Número de edición de la revista
        disponible: Estado de disponibilidad de la revista
    """
    
    __tablename__ = "revistas"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String(150), nullable=False, index=True)
    autor = Column(String(100), nullable=False)
    anio = Column(Integer, nullable=False)
    numero_edicion = Column(Integer, nullable=False)
    disponible = Column(Boolean, default=True, nullable=False)
    
    def __repr__(self):
        """Representación en string del objeto Revista"""
        return f"<Revista(id={self.id}, titulo='{self.titulo}', edicion={self.numero_edicion}, disponible={self.disponible})>"
    
    def to_dict(self):
        """Convierte el objeto a un diccionario"""
        return {
            "id": self.id,
            "titulo": self.titulo,
            "autor": self.autor,
            "anio": self.anio,
            "numero_edicion": self.numero_edicion,
            "disponible": self.disponible
        }


# ==============================
# Esquemas Pydantic
# ==============================

class RevistaBase(BaseModel):
    """Esquema base para Revista"""
    titulo: str = Field(..., min_length=2, max_length=150, description="Título de la revista")
    autor: str = Field(..., min_length=2, max_length=100, description="Autor de la revista")
    anio: int = Field(..., ge=1500, le=datetime.now().year, description="Año de publicación")
    numero_edicion: int = Field(..., gt=0, description="Número de edición")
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


class RevistaCreate(RevistaBase):
    """Esquema para crear una nueva revista"""
    pass


class RevistaUpdate(BaseModel):
    """Esquema para actualizar una revista existente"""
    titulo: Optional[str] = Field(None, min_length=2, max_length=150)
    autor: Optional[str] = Field(None, min_length=2, max_length=100)
    anio: Optional[int] = Field(None, ge=1500, le=datetime.now().year)
    numero_edicion: Optional[int] = Field(None, gt=0)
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


class RevistaResponse(RevistaBase):
    """Esquema para respuesta de revista"""
    id: int
    
    class Config:
        from_attributes = True


class RevistaListResponse(BaseModel):
    """Esquema para lista de revistas"""
    revistas: List[RevistaResponse]
    total: int
    pagina: int
    por_pagina: int
    
    class Config:
        from_attributes = True
