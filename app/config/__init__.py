"""
Archivo __init__.py del subpaquete 'app.config'.

Este archivo convierte la carpeta 'config' en un subpaquete de Python.
Su función principal es exponer la configuración del sistema de forma limpia.
"""

# Importamos el objeto 'settings' desde el módulo settings.py
from .settings import settings, Settings

# Definimos qué se exporta públicamente al importar el subpaquete
__all__ = ["settings", "Settings"]
