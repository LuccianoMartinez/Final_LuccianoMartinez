"""
Dashboard interactivo de peliculas populares(streamlit).
"""

import streamlit as st

from programa.transformador import (
    cargar_datos_desde_json,
    transformar_datos_a_dataframe,
)

RUTA_ARCHIVO_JSON = "data/peliculas.json"


@st.cache_data
def obtener_dataframe(ruta_archivo: str):
    """
    Carga y transforma los datos cacheando el resultado

    Args:
        ruta_archivo (str): Ruta del archivo JSON a cargar.
    Returns:
        pd.DataFrame: Dataset con los datos transformados y columnas
        renombradas.
    """
    datos_crudos = cargar_datos_desde_json(ruta_archivo)
    return transformar_datos_a_dataframe(datos_crudos)


def main() -> None:
    """
    Construye la interfaz completa del dashboard
    """

    st.set_page_config(
        page_title="Dashboard de Películas Populares",
        page_icon="🎬",
        layout="wide",
    )
    st.title("Dashboard de Películas Populares")

    df = obtener_dataframe(RUTA_ARCHIVO_JSON)

    if df.empty:
        st.error(
            "No hay datos para mostrar. "
            "Asegurese de correr primero python main.py "
            "para extraer y transformar los datos."
        )
        return

    anios_disponibles = sorted(
        df["Año de Estreno"].dropna().unique(),
        reverse=True,
    )
    anio_seleccionado = st.sidebar.slider(
        "Año",
        min_value=int(anios_disponibles[-1]),
        max_value=int(anios_disponibles[0]),
        value=int(anios_disponibles[0]),
        step=1,
    )

    voto_minimo = st.sidebar.slider(
        "Puntuación Promedio Mínima",
        min_value=float(df["Puntuación Promedio"].min()),
        max_value=float(df["Puntuación Promedio"].max()),
        value=float(df["Puntuación Promedio"].min()),
        step=0.1,
    )

    df_filtrado = df[
        (df["Año de Estreno"] == anio_seleccionado)
        & (df["Puntuación Promedio"] >= voto_minimo)
    ]

    col1, col2, col3 = st.columns(3)
    col1.metric("Total de Películas", len(df_filtrado))

    if df_filtrado.empty:
        col2.metric("Promedio General", "N/A")
        col3.metric("Película más Popular", "N/A")
        st.warning(
            "No hay películas que cumplan con los criterios de filtrado."
        )
        return

    col2.metric(
        "Promedio General",
        f"{df_filtrado['Puntuación Promedio'].mean():.2f}",
    )
    pelicula_mas_popular = df_filtrado.loc[
        df_filtrado["Popularidad"].idxmax(), "Titulo"
    ]
    col3.metric("Película más Popular", pelicula_mas_popular)

    st.bar_chart(
        df_filtrado.sort_values("Popularidad"),
        x="Titulo",
        y="Popularidad",
    )

    st.dataframe(
        df_filtrado,
        use_container_width=True,
    )


if __name__ == "__main__":
    main()
