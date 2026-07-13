"""Punto de entrada principal del programa.
Orquesta el pipeline ETL completo.
"""

from programa import extractor_de_datos, transformador


RUTA_ARCHIVO_JSON = "data/peliculas.json"


def ejecutar_pipeline() -> None:
    """Ejecuta el pipeline ETL completo y muestra un resumen final"""
    print("Iniciando el pipeline ETL de peliculas...")

    peliculas_crudas = extractor_de_datos.extraer_peliculas()

    if not peliculas_crudas:
        print("No se pudieron extraer los datos. Abortando el pipeline.")
        return

    print(
        f"Se extrajeron {len(peliculas_crudas)} películas de la API de TMDB."
    )

    # Guardar los datos extraídos en un archivo JSON
    extractor_de_datos.guardar_datos_en_json(
        peliculas_crudas,
        RUTA_ARCHIVO_JSON,
    )

    # Transformación de datos
    df_peliculas = transformador.transformar_datos_a_dataframe(
        peliculas_crudas
    )

    if df_peliculas.empty:
        print("No se pudieron transformar los datos. Datos inválidos")
        return
    print(f"Total de peliculas: {len(df_peliculas)}")
    print(
        f"Promedio general: {df_peliculas['Puntuación Promedio'].mean():.2f}"
    )
    # Muestra las primeras 5 filas del DataFrame
    print(df_peliculas.head(5))


if __name__ == "__main__":
    ejecutar_pipeline()
