"""
Archivo __init__.py del subpaquete 'app.usuarios'.

Este archivo convierte la carpeta 'usuarios' en un subpaquete de Python.
Expone las funciones, clases y excepciones principales del dominio de usuarios.
"""

# Importamos la clase GestorUsuarios y Usuario del módulo gestor.py
from .gestor import GestorUsuarios, Usuario

# Importamos las validaciones y excepciones del módulo validaciones.py
from .validaciones import (
    ValidacionError,
    UsuarioYaExisteError,
    UsuarioNoEncontradoError,
    validar_nombre,
    validar_edad,
    validar_email,
)

# Definimos la lista pública de elementos exportados
__all__ = [
    "GestorUsuarios",
    "Usuario",
    "ValidacionError",
    "UsuarioYaExisteError",
    "UsuarioNoEncontradoError",
    "validar_nombre",
    "validar_edad",
    "validar_email",
]
