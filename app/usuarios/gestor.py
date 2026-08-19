"""
Módulo gestor.py: Lógica de negocio y gestión de usuarios.

Este módulo define el modelo de datos 'Usuario' y la clase 'GestorUsuarios',
que se encarga de guardar, listar y buscar usuarios aplicando las validaciones.
"""

from typing import List
# Importación relativa dentro del mismo subpaquete (usuarios)
from .validaciones import (
    validar_nombre,
    validar_edad,
    validar_email,
    UsuarioYaExisteError,
    UsuarioNoEncontradoError,
    ValidacionError,
)


class Usuario:
    """
    Clase que representa un Usuario en el sistema.
    """

    def __init__(self, id_usuario: int, nombre: str, edad: int, email: str):
        self.id_usuario = id_usuario  # Identificador único numérico
        self.nombre = nombre          # Nombre completo
        self.edad = edad              # Edad en años
        self.email = email            # Correo electrónico

    def __str__(self) -> str:
        """
        Formato de texto para mostrar la información del usuario de forma ordenada.
        """
        return f"ID: {self.id_usuario:<3} | Nombre: {self.nombre:<22} | Edad: {self.edad:<3} | Email: {self.email}"


class GestorUsuarios:
    """
    Clase encargada de administrar la lista de usuarios en memoria.
    """

    def __init__(self):
        # Lista privada donde se guardarán los objetos Usuario registrados
        self._usuarios: List[Usuario] = []
        # Contador autoincremental para generar los IDs automáticamente
        self._siguiente_id: int = 1

    def registrar_usuario(self, nombre: str, edad_input: str | int, email: str) -> Usuario:
        """
        Registra un nuevo usuario en la lista tras validar cada uno de sus datos.

        Parámetros:
            nombre: Nombre del usuario.
            edad_input: Edad ingresada.
            email: Correo electrónico.

        Retorna:
            Usuario: El objeto de usuario recién registrado.
        """
        # 1. Validamos los datos usando el módulo de validaciones
        nombre_valido = validar_nombre(nombre)
        edad_valida = validar_edad(edad_input)
        email_valido = validar_email(email)

        # 2. Verificamos si el correo ya existe en nuestro sistema
        for u in self._usuarios:
            if u.email.lower() == email_valido.lower():
                raise UsuarioYaExisteError(f"Ya existe un usuario registrado con el correo '{email_valido}'.")

        # 3. Creamos la nueva instancia de Usuario
        nuevo_usuario = Usuario(
            id_usuario=self._siguiente_id,
            nombre=nombre_valido,
            edad=edad_valida,
            email=email_valido,
        )

        # 4. Agregamos el usuario a la lista e incrementamos el contador de ID
        self._usuarios.append(nuevo_usuario)
        self._siguiente_id += 1

        return nuevo_usuario

    def listar_usuarios(self) -> List[Usuario]:
        """
        Retorna una copia de la lista de todos los usuarios registrados.
        """
        return self._usuarios.copy()

    def buscar_usuario(self, criterio: str) -> List[Usuario]:
        """
        Busca usuarios coincidiendo por ID, por nombre o por correo electrónico.

        Parámetros:
            criterio (str): Texto o número ingresado para buscar.

        Retorna:
            List[Usuario]: Lista de usuarios que coincidieron con la búsqueda.
        """
        criterio_limpio = str(criterio).strip().lower()

        if not criterio_limpio:
            raise ValidacionError("El criterio de búsqueda no puede estar vacío.")

        resultados = []
        for u in self._usuarios:
            # Comprobamos si coincide con el ID, el nombre o el email
            coincide_id = str(u.id_usuario) == criterio_limpio
            coincide_nombre = criterio_limpio in u.nombre.lower()
            coincide_email = criterio_limpio in u.email.lower()

            if coincide_id or coincide_nombre or coincide_email:
                resultados.append(u)

        if not resultados:
            raise UsuarioNoEncontradoError(f"No se encontraron usuarios que coincidan con '{criterio}'.")

        return resultados


# Pruebas al ejecutar directamente este archivo
if __name__ == "__main__":
    print("--- PRUEBAS DEL MÓDULO GESTOR ---")
    gestor = GestorUsuarios()
    u = gestor.registrar_usuario("Carlos Ruiz", 30, "carlos@ejemplo.com")
    print(f"[OK] Usuario registrado: {u}")
    print(f"[OK] Total registrados: {len(gestor.listar_usuarios())}")
