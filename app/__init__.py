"""
Archivo __init__.py del paquete principal 'app'.

Este archivo le indica a Python que la carpeta 'app' debe ser tratada como un paquete.
Permite organizar nuestro código en módulos y subpaquetes (config y usuarios).
"""

# Versión pública del paquete
__version__ = "1.0.0"

# Importamos los subpaquetes internos para facilitar su acceso
from . import config
from . import usuarios

# Definimos los elementos exportados públicamente
__all__ = ["config", "usuarios", "__version__"]
