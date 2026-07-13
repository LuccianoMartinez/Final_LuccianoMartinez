"""Modulo de transformacion de datos de peliculas.

Este módulo toma los datos obtenidos desde la API (archivo JSON) y
los transforma en un DataFrame de pandas para su posterior análisis
y visualización.
"""

import json
from typing import List, Dict, Any

import pandas as pd

COLUMNAS_RENOMBRADAS = {
    "title": "Titulo",
    "overview": "Sinopsis",
    "release_date": "Fecha de Estreno",
    "vote_average": "Puntuación Promedio",
    "vote_count": "Cantidad de Votos",
    "popularity": "Popularidad"
}


def cargar_datos_desde_json(ruta_archivo: str) -> List[Dict[str, Any]]:
    """Lee un archivo JSON y
    devuelve su contenido como una lista de diccionarios.

    Args:
        ruta_archivo (str): La ruta del archivo JSON a leer.
    Returns:
        list[dict]: Lista de datos crudos, o lista vacia si error.
    """
    try:
        with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
            return json.load(archivo)

    except FileNotFoundError:
        print(f"El archivo {ruta_archivo} no se encontró.")
        return []
    except json.JSONDecodeError as error:
        print(
            f"El archivo {ruta_archivo} no contiene un JSON válido. {error}"
        )
        return []


def transformar_datos_a_dataframe(
    peliculas: List[Dict[str, Any]]
) -> pd.DataFrame:
    """Transforma una lista de diccionarios en un DataFrame de pandas
    y renombra las columnas.

    Args:
        peliculas (list): Lista de diccionarios con los datos de las películas.

    Returns:
        pd.DataFrame: DataFrame con los datos transformados y columnas
        renombradas.
    """
    if not peliculas:
        print("No hay datos para transformar.")
        return pd.DataFrame()  

    df = pd.DataFrame(peliculas)
    df = df[list(COLUMNAS_RENOMBRADAS.keys())]
    df = df.rename(columns=COLUMNAS_RENOMBRADAS)

    # OJO: sobrescribimos la misma columna, no creamos una nueva.
    # Así "Fecha de Estreno" pasa a ser datetime de verdad, y todo.
    # el resto del código que la use ya la encuentra convertida.
    df["Fecha de Estreno"] = pd.to_datetime(
        df["Fecha de Estreno"], errors="coerce"
    )

    df["Titulo"] = df["Titulo"].replace("", pd.NA)
    df = df.dropna(subset=["Titulo"])

    df["Puntuación Promedio"] = df["Puntuación Promedio"].round(1)

    # Ahora sí funciona: "Fecha de Estreno" ya es datetime en este punto.
    df["Año de Estreno"] = df["Fecha de Estreno"].dt.year

    return df.reset_index(drop=True)
