"""
settings.py - Módulo para la carga y gestión de variables de entorno.

Utiliza python-dotenv para leer las variables del archivo .env y exponerlas
en una estructura de datos limpia y validada.
"""

import os
from pathlib import Path
# pyrefly: ignore [missing-import]
from dotenv import load_dotenv

# Determinar la ruta raíz del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent.parent
ENV_PATH = BASE_DIR / ".env"

# Cargar automáticamente las variables de entorno desde .env
load_dotenv(dotenv_path=ENV_PATH)


class Settings:
    """Clase que encapsula la configuración global de la aplicación."""

    def __init__(self):
        self.app_name: str = os.environ.get("APP_NAME", "SistemaUsuarios")
        self.app_version: str = os.environ.get("APP_VERSION", "1.0")
        self.admin_user: str = os.environ.get("ADMIN_USER", "admin")
        self.debug: bool = os.environ.get("DEBUG", "False").lower() in ("true", "1", "t")

    def mostrar_configuracion(self) -> dict:
        """Devuelve un diccionario con las variables de configuración activas."""
        return {
            "APP_NAME": self.app_name,
            "APP_VERSION": self.app_version,
            "ADMIN_USER": self.admin_user,
            "DEBUG": self.debug,
            "ENV_PATH": str(ENV_PATH),
        }

    def __str__(self) -> str:
        return f"[{self.app_name} v{self.app_version}] Admin: {self.admin_user} | Debug: {self.debug}"


# Instancia única (Singleton pattern) para reutilización en todo el proyecto
settings = Settings()

if __name__ == "__main__":
    print("Prueba del módulo settings.py:")
    print(settings)
