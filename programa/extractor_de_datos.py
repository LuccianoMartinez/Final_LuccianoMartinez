"""
Modulo Extractor de datos desde la API de TMDB.
Se encarga de la extraccion de datos de peliculas desde la API de TMDB y
su almacenamiento en un archivo JSON local.

"""

import json
from typing import Any, Dict, List

import requests

from programa.config import obtener_api_key

BASE_URL = 'https://api.themoviedb.org/3/movie/popular'
TIMEOUT_SEGUNDOS = 10


def extraer_peliculas(
    pagina: int = 1,
    idioma: str = 'es-ES',
) -> List[Dict[str, Any]]:
    """Se conecta a la API de TMDB y obtiene las películas populares.

    Args:
        pagina (int): número de página de resultados a obtener
            (por defecto 1).
        idioma (str): código de idioma para la respuesta
            (por defecto 'es-ES').

    Returns:
        list[Dict]: datos crudos de las peliculas.
        Si hay un error, retorna una lista vacía.
    """

    api_key = obtener_api_key()
    parametros = {
        'api_key': api_key,
        'language': idioma,
        'page': pagina,
    }

    try:
        respuesta = requests.get(
            BASE_URL,
            params=parametros,
            timeout=TIMEOUT_SEGUNDOS,
        )
        respuesta.raise_for_status()

        print(
            f"codigo de estado de la API: {respuesta.status_code} - "
        )

        datos = respuesta.json()
        lista_peliculas = datos["results"]

        return lista_peliculas
    except requests.exceptions.Timeout:
        print(f"Error la API no respondió en {TIMEOUT_SEGUNDOS} segundos.")
        return []
    except requests.exceptions.RequestException as error:
        print(f"Error al conectarse a la API de TMDB: {error}")
        return []
    except KeyError as e:
        print(
            "Error al procesar la respuesta de la API: la estructura de "
            "respuesta cambió y no se encontró la clave 'results': "
            f"{e}"
        )
        return []


def guardar_datos_en_json(
    datos: List[Dict[str, Any]],
    nombre_archivo: str,
) -> None:
    """Guarda una estructura de datos en un archivo JSON local.

    Args:
        datos (list | dict): la estructura de datos a guardar.
        nombre_archivo (str): el nombre del archivo destino.
    """
    try:
        with open(nombre_archivo, 'w', encoding='utf-8') as archivo:
            json.dump(datos, archivo, ensure_ascii=False, indent=4)
        print(f"Datos guardados en {nombre_archivo} con éxito.")
    except (OSError, TypeError, ValueError) as error:
        print(
            f"Ocurrio un error al guardar los datos en {nombre_archivo}: "
            f"{error}"
        )


def main() -> None:
    """Punto de entrada del módulo para extraer y guardar películas."""
    print("Iniciando el proceso de extracción de datos...")

    lista_peliculas = extraer_peliculas()

    if lista_peliculas:
        ruta_destino = 'peliculas.json'
        guardar_datos_en_json(lista_peliculas, ruta_destino)
    else:
        print("No se pudieron extraer los datos de las películas.")


if __name__ == "__main__":
    main()
