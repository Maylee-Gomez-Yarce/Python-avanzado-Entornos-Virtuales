"""
main.py: Archivo principal de ejecución de la aplicación consola.

Este script integra todos los módulos del proyecto:
1. Lee las variables de entorno desde 'app.config.settings'.
2. Usa el gestor de usuarios 'app.usuarios.GestorUsuarios'.
3. Presenta un menú interactivo en la terminal para el usuario.
"""

import sys

# Configuración de codificación UTF-8 para garantizar compatibilidad con la consola de Windows
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

# Importaciones absolutas desde los paquetes del proyecto
from app.config.settings import settings
from app.usuarios import (
    GestorUsuarios,
    ValidacionError,
    UsuarioYaExisteError,
    UsuarioNoEncontradoError,
)


def imprimir_encabezado():
    """
    Imprime el banner del sistema leyendo las variables de entorno (.env).
    """
    print("=" * 68)
    print(f"   [+] {settings.app_name.upper()} - Versión {settings.app_version}")
    print(f"   [*] Administrador Activo: {settings.admin_user} | Modo Debug: {settings.debug}")
    print("=" * 68)


def mostrar_menu():
    """
    Muestra las opciones disponibles en el menú interactivo.
    """
    print("\n--- MENÚ DE OPCIONES ---")
    print("1. (+) Registrar nuevo usuario")
    print("2. [=] Listar usuarios registrados")
    print("3. [?] Buscar usuario (por ID, Nombre o Email)")
    print("4. [*] Ver configuración del sistema (.env)")
    print("5. [x] Salir")
    print("-" * 35)


def registrar_usuario_cli(gestor: GestorUsuarios):
    """
    Pide los datos por teclado y registra un usuario manejando posibles errores.
    """
    print("\n--- REGISTRO DE NUEVO USUARIO ---")
    nombre = input("Ingrese el nombre completo: ")
    edad_str = input("Ingrese la edad: ")
    email = input("Ingrese el correo electrónico: ")

    try:
        usuario = gestor.registrar_usuario(nombre, edad_str, email)
        print("\n[OK] ¡Usuario registrado exitosamente!")
        print(f"   {usuario}")
    except (ValidacionError, UsuarioYaExisteError) as error:
        print(f"\n[ERROR] No se pudo registrar el usuario: {error}")


def listar_usuarios_cli(gestor: GestorUsuarios):
    """
    Imprime en pantalla la lista de usuarios registrados.
    """
    print("\n--- LISTADO DE USUARIOS REGISTRADOS ---")
    usuarios = gestor.listar_usuarios()

    if not usuarios:
        print("[!] No hay usuarios registrados en el sistema actualmente.")
        return

    print(f"Total de usuarios registrados: {len(usuarios)}\n")
    print("-" * 68)
    for u in usuarios:
        print(f"  {u}")
    print("-" * 68)


def buscar_usuario_cli(gestor: GestorUsuarios):
    """
    Pide un criterio de búsqueda y muestra las coincidencias.
    """
    print("\n--- BÚSQUEDA DE USUARIOS ---")
    criterio = input("Ingrese el ID, nombre o correo a buscar: ")

    try:
        resultados = gestor.buscar_usuario(criterio)
        print(f"\n[OK] Se encontraron {len(resultados)} coincidencia(s):\n")
        print("-" * 68)
        for u in resultados:
            print(f"  {u}")
        print("-" * 68)
    except (ValidacionError, UsuarioNoEncontradoError) as error:
        print(f"\n[!] {error}")


def mostrar_configuracion_cli():
    """
    Muestra en pantalla la configuración cargada desde el archivo .env.
    """
    print("\n--- CONFIGURACIÓN DEL SISTEMA (.env) ---")
    conf = settings.mostrar_configuracion()
    for clave, valor in conf.items():
        print(f"  • {clave:<15}: {valor}")


def precargar_datos_ejemplo(gestor: GestorUsuarios):
    """
    Carga un par de usuarios iniciales de demostración.
    """
    try:
        gestor.registrar_usuario("Ana García", 28, "ana.garcia@ejemplo.com")
        gestor.registrar_usuario("Carlos Mendoza", 34, "carlos.mendoza@ejemplo.com")
    except Exception:
        pass


def main():
    """
    Función principal que ejecuta el bucle interactivo de la consola.
    """
    imprimir_encabezado()
    gestor = GestorUsuarios()
    precargar_datos_ejemplo(gestor)

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-5): ").strip()

        if opcion == "1":
            registrar_usuario_cli(gestor)
        elif opcion == "2":
            listar_usuarios_cli(gestor)
        elif opcion == "3":
            buscar_usuario_cli(gestor)
        elif opcion == "4":
            mostrar_configuracion_cli()
        elif opcion == "5":
            print(f"\n[x] ¡Gracias por utilizar {settings.app_name}! Saliendo del programa.")
            sys.exit(0)
        else:
            print("\n[ERROR] Opción no válida. Ingrese un número entre 1 y 5.")


# Punto de inicio del programa
if __name__ == "__main__":
    main()
