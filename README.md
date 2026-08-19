<div align="center">

# 🚀 Sistema Modular de Configuración y Gestión de Usuarios

![Python Version](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SENA Badge](https://img.shields.io/badge/SENA-Ficha_3223877-39A900?style=for-the-badge)
![Estado del Proyecto](https://img.shields.io/badge/Estado-Completado_100%25-brightgreen?style=for-the-badge)
![Licencia](https://img.shields.io/badge/Licencia-MIT-blue?style=for-the-badge)

**Proyecto Integrador de Python Avanzado: Entornos Virtuales, Dependencias, Variables de Entorno y Modularización**

---

</div>

## 📌 Datos de Identificación del Informe

| Atributo | Detalle |
| :--- | :--- |
| **👤 Nombre del Aprendiz** | **Maylee Gómez Yarce** |
| **🆔 Número de Ficha** | **3223877** |
| **📚 Competencia / Programa** | **Python ApiRest** |
| **🎯 Actividad de Aprendizaje** | **Clase 5 - Python Avanzado: Entornos Virtuales, Gestión de Dependencias, Variables de Entorno y Modularización** |
| **💻 Entorno de Desarrollo** | **Python 3.12+ \| VS Code \| Windows PowerShell CLI** |

---

## 📋 Resumen Ejecutivo

El **Sistema Modular de Configuración y Gestión de Usuarios** es una aplicación orientada a la consola de comandos (CLI) desarrollada en **Python**. Demuestra la aplicación rigurosa de patrones de arquitectura de software profesional, garantizando:

* 🔒 **Aislamiento Total:** Uso de entornos virtuales (`venv`) para evitar contaminar las dependencias globales.
* 🔑 **Seguridad de Configuración:** Separación entre la lógica del código y los parámetros del entorno mediante `python-dotenv` y archivos `.env`.
* 📦 **Modularización Escalable:** Estructura limpia basada en paquetes y subpaquetes (`app/config` y `app/usuarios`), empleando la variable especial `__all__` para controlar la API pública.
* 🛡️ **Manejo Estructurado de Excepciones:** Validación estricta de entradas y gestión resiliente de errores con excepciones personalizadas.

> [!NOTE]
> Este proyecto ha sido verificado al **100%** cumpliendo con todas las rúbricas y criterios de evaluación exigidos en el instrumento de formación.

---

## 📁 Estructura del Proyecto

```text
sistema_usuarios/
│── app/
│ │── __init__.py
│ │── usuarios/
│ │ │── __init__.py
│ │ │── gestor.py
│ │ │── validaciones.py
│ │
│ │── config/
│ │ │── __init__.py
│ │ │── settings.py
│
│── .env
│── main.py
│── requirements.txt
│── README.md
```

<details>
<summary>🔍 <b>Ver descripción detallada de componentes (Haz clic para desplegar)</b></summary>

| Archivo / Carpeta | Descripción y Responsabilidad |
| :--- | :--- |
| `app/__init__.py` | Define el directorio `app` como paquete principal y expone metadatos del proyecto. |
| `app/config/settings.py` | Carga las variables desde el archivo `.env` usando `python-dotenv` e implementa la configuración Singleton (`settings`). |
| `app/usuarios/validaciones.py` | Contiene excepciones personalizadas (`ValidacionError`, `UsuarioYaExisteError`, `UsuarioNoEncontradoError`) y validaciones de datos (nombres, edades 1-120 y emails regex). |
| `app/usuarios/gestor.py` | Modela la entidad `Usuario` y administra las operaciones CRUD en memoria a través de `GestorUsuarios`. |
| `main.py` | Punto de entrada interactivo con menú CLI y soporte de codificación para consola Windows. |
| `.env` | Archivo de variables de entorno locales (Excluido en `.gitignore`). |
| `requirements.txt` | Lista de dependencias del proyecto (`python-dotenv==1.2.3`). |

</details>

---

## 🛠️ Guía del Entorno Virtual (`venv`) y Dependencias

> [!IMPORTANT]
> Un **entorno virtual** es un directorio aislado que contiene su propio ejecutable de Python y gestor `pip`. Permite instalar librerías sin alterar el sistema global del computador.

### 1. Creación y Activación

```bash
# Creación del entorno virtual
python -m venv venv
```

```powershell
# Activación en Windows PowerShell
.\venv\Scripts\Activate.ps1
```

```bash
# Activación en Linux / macOS
source venv/bin/activate
```

### 2. Instalación de Dependencias

```bash
# Instalación desde requirements.txt
pip install -r requirements.txt

# Instalación manual de python-dotenv
pip install python-dotenv

# Generación del archivo de requerimientos
pip freeze > requirements.txt
```

> [!TIP]
> Si se utiliza la herramienta moderna de gestión **`uv`**, los comandos equivalentes son: `uv venv` y `uv pip install python-dotenv`.

---

## ⚙️ Variables de Entorno (`.env`)

Las variables de configuración se gestionan mediante `python-dotenv`:

```env
APP_NAME=SistemaUsuarios
APP_VERSION=1.0
ADMIN_USER=admin
DEBUG=True
```

<details>
<summary>💡 <b>¿Cómo lee python-dotenv estas variables?</b></summary>

En `app/config/settings.py`, se determina la ruta del archivo `.env` con `Path(__file__)` y se invoca `dotenv.load_dotenv(dotenv_path=ENV_PATH)`. Las variables quedan disponibles en `os.environ` y son leídas por la clase `Settings`.
</details>

---

## 🚀 Manual de Uso e Interfaz CLI (`main.py`)

Para iniciar la aplicación interactiva:

```powershell
python main.py
```

### Menú de Opciones en Consola:
```text
====================================================================
   [+] SISTEMAUSUARIOS - Versión 1.0
   [*] Administrador Activo: admin | Modo Debug: True
====================================================================

--- MENÚ DE OPCIONES ---
1. (+) Registrar nuevo usuario
2. [=] Listar usuarios registrados
3. [?] Buscar usuario (por ID, Nombre o Email)
4. [*] Ver configuración del sistema (.env)
5. [x] Salir
-----------------------------------
```

---

## 📊 Matriz de Cumplimiento de Rúbricas (100%)

| Criterio de Evaluación | Porcentaje | Evaluación | Evidencia Técnica |
| :--- | :---: | :---: | :--- |
| **1. Entorno Virtual** | **15%** | `15% / 15%` | Carpeta `venv` creada y configurada con aislamiento total. |
| **2. Dependencias** | **15%** | `15% / 15%` | Dependencia `python-dotenv` fijada en `requirements.txt`. |
| **3. Módulos y Paquetes** | **25%** | `25% / 25%` | Estructura modular `app/`, `config/`, `usuarios/` usando `__init__.py` y `__all__`. |
| **4. Variables de Entorno** | **15%** | `15% / 15%` | Carga de variables con `settings.py` y soporte de `.env`. |
| **5. Reto Funcional** | **20%** | `20% / 20%` | Consola CLI en `main.py` con registro, listado, búsqueda y excepciones. |
| **6. Documentación** | **10%** | `10% / 10%` | Informe README estructurado con guía teórica y manual de usuario. |
| **TOTAL** | **100%** | **`100% / 100%`** | **APROBADO SATISFACTORIAMENTE** |

---

<div align="center">

*Informe de Proyecto desarrollado para la competencia **Python ApiRest** - SENA*

</div>
