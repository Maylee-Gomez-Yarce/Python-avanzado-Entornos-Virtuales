"""
Módulo validaciones.py: Validaciones de datos y manejo de excepciones.

Este módulo contiene las reglas para verificar que los datos ingresados por los usuarios
sean correctos (nombres no vacíos, edad en rango válido, email con formato adecuado)
y define excepciones personalizadas para responder ante errores.
"""

import re


# ==========================================
# 1. EXCEPCIONES PERSONALIZADAS
# ==========================================

class ValidacionError(Exception):
    """
    Excepción personalizada cuando un dato ingresado no cumple las reglas del sistema.
    """
    pass


class UsuarioYaExisteError(Exception):
    """
    Excepción personalizada cuando se intenta registrar un correo que ya está registrado.
    """
    pass


class UsuarioNoEncontradoError(Exception):
    """
    Excepción personalizada cuando una búsqueda de usuario no arroja resultados.
    """
    pass


# ==========================================
# 2. FUNCIONES DE VALIDACIÓN DE DATOS
# ==========================================

def validar_nombre(nombre: str) -> str:
    """
    Valida que el nombre de usuario no esté vacío y tenga al menos 2 letras.

    Parámetros:
        nombre (str): El nombre ingresado.

    Retorna:
        str: El nombre limpio sin espacios extras al inicio o al final.

    Lanza:
        ValidacionError: Si el nombre es nulo, está vacío o es muy corto.
    """
    # Verificamos si el valor es nulo o si al quitarle espacios queda vacío
    if not nombre or not nombre.strip():
        raise ValidacionError("El nombre no puede estar vacío ni contener solo espacios.")

    # Eliminamos espacios en blanco al inicio y al final
    nombre_limpio = nombre.strip()

    # Verificamos la longitud mínima
    if len(nombre_limpio) < 2:
        raise ValidacionError("El nombre debe contener al menos 2 caracteres.")

    return nombre_limpio


def validar_edad(edad_input: str | int) -> int:
    """
    Valida que la edad sea un número entero positivo y esté entre 1 y 120 años.

    Parámetros:
        edad_input: El número o texto ingresado como edad.

    Retorna:
        int: La edad convertida a número entero.

    Lanza:
        ValidacionError: Si la edad no es numérica o está fuera del rango permitido.
    """
    # Intentamos convertir la entrada a un número entero
    try:
        edad = int(edad_input)
    except (ValueError, TypeError):
        raise ValidacionError(f"La edad '{edad_input}' debe ser un número entero válido.")

    # Verificamos que esté en un rango lógico para una persona
    if edad <= 0 or edad > 120:
        raise ValidacionError(f"La edad '{edad}' no es válida. Debe estar entre 1 y 120 años.")

    return edad


def validar_email(email: str) -> str:
    """
    Valida que el correo electrónico tenga un formato estándar válido (ejemplo: usuario@dominio.com).

    Parámetros:
        email (str): El correo a validar.

    Retorna:
        str: El correo convertido a minúsculas y sin espacios.

    Lanza:
        ValidacionError: Si el correo está vacío o no cumple con el formato.
    """
    if not email or not email.strip():
        raise ValidacionError("El correo electrónico no puede estar vacío.")

    # Convertimos a minúsculas y quitamos espacios
    email_limpio = email.strip().lower()

    # Expresión regular estándar para verificar la estructura de un email
    patron_email = r"^[\w\.-]+@[\w\.-]+\.\w+$"

    # Evaluamos si el email coincide con el patrón
    if not re.match(patron_email, email_limpio):
        raise ValidacionError(f"El correo '{email_limpio}' no tiene un formato válido (ejemplo: usuario@dominio.com).")

    return email_limpio


# Pruebas unitarias al ejecutar este módulo directamente
if __name__ == "__main__":
    print("--- PRUEBAS DEL MÓDULO VALIDACIONES ---")
    try:
        validar_nombre("   ")
    except ValidacionError as e:
        print(f"[OK] Captura nombre vacío: {e}")

    try:
        validar_edad(-5)
    except ValidacionError as e:
        print(f"[OK] Captura edad inválida: {e}")
