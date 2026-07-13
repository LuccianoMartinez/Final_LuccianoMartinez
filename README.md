# Dashboard ETL de Películas Populares

Programa en Python que extrae datos de películas populares desde la
API de [TMDB](https://www.themoviedb.org/) (The Movie Database), los
transforma con `pandas` y los muestra en un dashboard interactivo
construido con `Streamlit`.

## Estructura del proyecto

```
FINAL/
├── data/
│   └── peliculas.json           # Datos crudos extraídos de la API (se genera al correr main.py)
├── programa/                     # Módulo propio del proyecto
│   ├── __init__.py
│   ├── config.py                   # Carga segura de la API key (.env)
│   ├── extractor_de_datos.py       # Etapa Extract
│   └── transformador.py            # Etapa Transform
├── main.py                        # Orquesta el pipeline ETL completo
├── dashboard.py                    # Etapa Load / visualización (Streamlit)
├── requirements.txt
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

## Requisitos

- Python 3.10 o superior
- Una API key gratuita de TMDB ([obtenerla acá](https://www.themoviedb.org/settings/api))

## Instalación

```bash
# 1. Clonar el repositorio
git clone https://github.com/LuccianoMartinez/etl-peliculas-tmdb.git
cd etl-peliculas-tmdb

# 2. Crear y activar un entorno virtual
python -m venv venv
source venv/bin/activate       # En Windows: venv\Scripts\activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Configurar la API key
cp .env.example .env
# Editar el archivo .env y pegar tu API key de TMDB
```

## Uso

```bash
# Paso 1: correr el pipeline ETL (extrae y guarda los datos)
python main.py

# Paso 2: levantar el dashboard interactivo
streamlit run dashboard.py
```

El dashboard se abre automáticamente en el navegador en
`http://localhost:8501`.

## Librerías externas utilizadas

| Librería        | Uso en el proyecto                                                          |
|------------------|------------------------------------------------------------------------------|
| `requests`       | Realizar las peticiones HTTP a la API de TMDB                               |
| `pandas`         | Transformar y limpiar los datos (etapa Transform)                           |
| `streamlit`      | Construir la interfaz web interactiva (etapa Load)                          |
| `python-dotenv`  | Cargar la API key desde un archivo `.env` de forma segura, sin exponerla en el código |

## Módulo propio: `programa/`

El paquete `programa/` es el módulo propio desarrollado para este
trabajo, con tres submódulos de responsabilidad única:

- **`config.py`**: expone `obtener_api_key()`, la única función del
  proyecto que sabe leer credenciales desde el archivo `.env`.
- **`extractor_de_datos.py`**: expone `extraer_peliculas()` y
  `guardar_datos_en_json()`. Se conecta a la API de TMDB y persiste
  los datos crudos en `data/peliculas.json`.
- **`transformador.py`**: expone `cargar_datos_desde_json()` y
  `transformar_datos_a_dataframe()`. Convierte el JSON crudo en un
  `DataFrame` de pandas con las siguientes columnas finales:

  | Columna | Descripción |
  |---|---|
  | `Titulo` | Título de la película |
  | `Sinopsis` | Resumen/sinopsis |
  | `Fecha de Estreno` | Fecha de estreno (tipo `datetime`) |
  | `Puntuación Promedio` | Promedio de votos de los usuarios (0 a 10) |
  | `Cantidad de Votos` | Cantidad de votos recibidos |
  | `Popularidad` | Score de popularidad calculado por TMDB |
  | `Año de Estreno` | Año extraído de la fecha de estreno |

## Manejo de errores

Todas las operaciones de entrada/salida (pedidos HTTP, lectura y
escritura de archivos) están envueltas en bloques `try/except`
específicos, para que un error puntual (por ejemplo, no tener
conexión a internet, o un archivo JSON corrupto) no interrumpa
abruptamente el programa sino que se informe con un mensaje claro.
El dashboard, además, valida que existan datos antes de calcular
métricas o dibujar gráficos, evitando errores al aplicar filtros que
no devuelven ninguna película.

## Licencia

Este proyecto se distribuye bajo la licencia MIT. Ver el archivo
[LICENSE](LICENSE) para más detalles.

## Autor

Lucciano Martinez — Tecnicatura en Ciencia de Datos, ISTEA.