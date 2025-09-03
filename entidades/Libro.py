"""
Entidad Libro
=============

Modelo de Libro con SQLAlchemy y esquemas de validación con Pydantic.
"""

from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from pydantic import BaseModel, Field, validator
from datetime import datetime
from typing import Optional, List

from ..database.database import Base


class Libro(Base):
    """
    Modelo de Libro que representa la tabla 'libros'
    
    Atributos:
        id: Identificador único del libro
        titulo: Título del libro
        autor: Autor del libro
        anio: Año de publicación
        genero: Género literario
        paginas: Número de páginas
        disponible: Estado de disponibilidad del libro
    """
    
    __tablename__ = "libros"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String(150), nullable=False, index=True)
    autor = Column(String(100), nullable=False)
    anio = Column(Integer, nullable=False)
    genero = Column(String(50), nullable=False)
    paginas = Column(Integer, nullable=False)
    disponible = Column(Boolean, default=True, nullable=False)
    
    def __repr__(self):
        """Representación en string del objeto Libro"""
        return f"<Libro(id={self.id}, titulo='{self.titulo}', autor='{self.autor}', disponible={self.disponible})>"
    
    def to_dict(self):
        """Convierte el objeto a un diccionario"""
        return {
            "id": self.id,
            "titulo": self.titulo,
            "autor": self.autor,
            "anio": self.anio,
            "genero": self.genero,
            "paginas": self.paginas,
            "disponible": self.disponible
        }


# ==============================
# Esquemas Pydantic
# ==============================

class LibroBase(BaseModel):
    """Esquema base para Libro"""
    titulo: str = Field(..., min_length=2, max_length=150, description="Título del libro")
    autor: str = Field(..., min_length=2, max_length=100, description="Autor del libro")
    anio: int = Field(..., ge=1500, le=datetime.now().year, description="Año de publicación")
    genero: str = Field(..., min_length=3, max_length=50, description="Género literario")
    paginas: int = Field(..., gt=0, description="Número de páginas")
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
    
    @validator("genero")
    def validar_genero(cls, v):
        return v.strip().capitalize()


class LibroCreate(LibroBase):
    """Esquema para crear un nuevo libro"""
    pass


class LibroUpdate(BaseModel):
    """Esquema para actualizar un libro existente"""
    titulo: Optional[str] = Field(None, min_length=2, max_length=150)
    autor: Optional[str] = Field(None, min_length=2, max_length=100)
    anio: Optional[int] = Field(None, ge=1500, le=datetime.now().year)
    genero: Optional[str] = Field(None, min_length=3, max_length=50)
    paginas: Optional[int] = Field(None, gt=0)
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
    
    @validator("genero")
    def validar_genero(cls, v):
        return v.strip().capitalize() if v else v


class LibroResponse(LibroBase):
    """Esquema para respuesta de libro"""
    id: int
    
    class Config:
        from_attributes = True


class LibroListResponse(BaseModel):
    """Esquema para lista de libros"""
    libros: List[LibroResponse]
    total: int
    pagina: int
    por_pagina: int
    
    class Config:
        from_attributes = True
