"""
configuracion del proyecto:
    carga de variables de entorno y configuraciones generales.

Este módulo centraliza el acceso a datos sensibles (como la API key de
TMDB) para que nunca queden escritos directamente en el código fuente.
Usamos la librería externa `python-dotenv` para leer un archivo `.env`
local que NO se sube a GitHub (está listado en .gitignore).

para usarla se debe adquirir una Api key (revisar README.md)
y crear un archivo `.env`
en la raíz del proyecto con el contenido:
TMDB_API_KEY=tu_clave_aqui
"""

import os
from dotenv import load_dotenv

load_dotenv()  # Carga las variables de entorno desde el archivo .env

# ==================== Configuracion de la API ===============================


def obtener_api_key() -> str:
    """Obtiene la clave de la API de TMDB desde las variables de entorno.

    Returns:
        str: la clave de la API.
    Raises:
        ValueError:
        si la clave de la API no está definida en las variables de entorno.
    """
    api_key = os.getenv('TMDB_API_KEY')

    if not api_key:
        raise ValueError(
            "No se encontró la variable de entorno TMDB_API_KEY. "
            "Creá un archivo .env en la raíz del proyecto con el "
            "contenido: TMDB_API_KEY=tu_clave_aqui"
            )

    return api_key
