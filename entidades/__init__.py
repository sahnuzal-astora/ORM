"""
Módulo de entidades
==================

Este módulo contiene todas las entidades del sistema usando SQLAlchemy
y sus esquemas de validación con Pydantic.
"""

from .Libro import Libro, LibroCreate, LibroUpdate, LibroResponse
from .Periodico import Periodico, PeriodicoCreate, PeriodicoUpdate, PeriodicoResponse
from .Revista import Revista, RevistaCreate, RevistaUpdate, RevistaResponse

__all__ = [
    # Usuario
    'Libro', 'LibroCreate', 'LibroUpdate', 'LibroResponse',
    'Periodico', 'PeriodicoCreate', 'PeriodicoUpdate', 'PeriodicoResponse',
    'Revista', 'RevistaCreate', 'RevistaUpdate', 'RevistaResponse',

]