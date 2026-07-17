# 📊 IDEAS DE CIENCIA DE DATOS — Cómo mostrar que estás avanzado en la carrera

> El pipeline ETL demuestra que sabés **conseguir y ordenar** datos. Eso es la
> mitad del laburo de un científico de datos. La otra mitad es **hacerles
> preguntas y sacar conclusiones**. Este documento es para esa otra mitad.
>
> La clave para el portfolio: no es "sé usar pandas", es **"sé hacerle preguntas
> a los datos y sacar conclusiones"**. Un reclutador de Ciencia de Datos busca
> criterio, no sintaxis.

---

## ⚠️ Prerrequisito: necesitás más datos

Varias de estas ideas (clustering, ML, análisis por década) **no funcionan con
20 películas** de la página 1 de la API. El primer paso obligatorio es la
**paginación** en `extraer_peliculas()`: traer, digamos, 20–50 páginas
(400–1000 películas). Sin eso, no hay Ciencia de Datos que valga.

Este es el puente con el otro documento (`ROADMAP.md`): ahí la paginación era
"opcional"; acá es **el cimiento de todo**.

---

## 1. 🔍 Análisis Exploratorio de Datos (EDA) — el cimiento de todo

Antes de cualquier modelo, un DS muestra que **entiende sus datos**. Un notebook
`analisis_exploratorio.ipynb` con:

- **Estadística descriptiva**: distribución de puntuaciones, popularidad y
  cantidad de votos (media, mediana, desvío, asimetría). ¿La puntuación es
  normal o está sesgada?
- **Detección de outliers**: ¿hay películas con muchísimos votos y baja nota?
  ¿Con nota altísima pero solo 12 votos? Esto último es **clave**: introduce el
  problema del **sesgo por tamaño de muestra**.
- **Correlaciones**: heatmap entre popularidad, votos y puntuación. ¿La gente
  vota mejor las películas populares, o son cosas independientes?
- **Análisis temporal**: ¿las películas viejas tienen mejor nota que las nuevas?
  (efecto "solo sobreviven las buenas").

> 💡 El valor está en las **conclusiones escritas en markdown**, no en los
> gráficos. Un gráfico sin interpretación no dice nada.

---

## 2. ⭐ Ranking Ponderado (media bayesiana de IMDb) — el más impactante

**El** proyecto que te hace ver avanzado, porque ataca un problema real de datos:

> Una película con **una sola** nota de 10 no es mejor que una con 8.7 y 20.000 votos.

TMDB (como IMDb) usa una **media bayesiana ponderada** para su ranking:

```
puntuación_ponderada = (v / (v + m)) * R + (m / (v + m)) * C
```

- `R` = nota promedio de la película
- `v` = cantidad de votos de la película
- `C` = nota promedio global de todo el dataset
- `m` = umbral mínimo de votos para ser considerada (un percentil, ej. el 70%)

Implementalo, agregalo como columna nueva y **compará en el dashboard el
"Top 10 crudo" contra el "Top 10 ponderado"**. Muestra que entendés
**estadística inferencial y sesgos**, no solo ordenar por una columna. Es de esas
cosas que en una entrevista hacen que el reclutador se enderece en la silla.

---

## 3. 💬 NLP sobre las sinopsis — ya tenés la columna `overview`

El campo `Sinopsis` es texto crudo esperando ser explotado:

- **Nube de palabras** por género o por década (librería `wordcloud`).
- **Análisis de sentimiento** de las sinopsis (`TextBlob` o `nltk`): ¿las
  películas mejor puntuadas tienen sinopsis más "oscuras" o más "positivas"?
- **Términos más frecuentes** en películas de nota alta vs. nota baja.

NLP llama muchísimo la atención en un perfil junior, y acá entra casi gratis
porque el texto ya está en el dataset.

---

## 4. 🤖 Un modelo de Machine Learning simple pero bien hecho

No hace falta deep learning. Un modelo **interpretable y bien evaluado** vale
más que uno complejo mal hecho:

- **Regresión**: predecir la puntuación a partir de popularidad, cantidad de
  votos, año y largo de la sinopsis (`scikit-learn`: `LinearRegression` o
  `RandomForestRegressor`).
- Lo importante NO es el modelo, es **cómo lo evaluás**: split train/test,
  métricas (RMSE, R²) y, sobre todo, **analizar la importancia de las variables**
  ("¿qué es lo que más predice la nota?"). Eso muestra pensamiento crítico.
- **Clustering** (`KMeans`): agrupar películas en "perfiles" — blockbusters
  populares de nota media, joyas de culto con pocos votos y nota alta, etc.
  Muy visual y muy contable en una entrevista.

---

## 5. 🛠️ Feature engineering — crear variables que no existen

Un DS avanzado **crea información** a partir de los datos crudos:

| Variable nueva        | Cómo se calcula                        | Qué hipótesis explora |
|-----------------------|----------------------------------------|-----------------------|
| `antiguedad`          | año actual − año de estreno            | ¿el tiempo mejora la nota? |
| `largo_sinopsis`      | cantidad de palabras del `overview`    | ¿sinopsis largas → mejores pelis? |
| `categoria_popularidad` | binear popularidad en Baja/Media/Alta | segmentar el catálogo |
| `ratio_votos`         | votos / popularidad                    | ¿genera charla proporcional a su fama? |

Cada variable nueva es una **hipótesis**. Documentar *por qué* creaste cada una
es lo que te diferencia de alguien que solo copia código.

---

## 6. 📖 Storytelling con datos — la habilidad más subestimada

Que el proyecto **responda preguntas concretas y las cuente**, no que solo
muestre gráficos. Ejemplos de preguntas para responder con datos + prosa:

- ¿Cuál fue la mejor década del cine según los datos?
- ¿Existe la "maldición de la secuela"? (comparar títulos con "Part II", números romanos, etc.)
- ¿Las películas en idioma no-inglés puntúan distinto?

Va en el README o en un notebook, con **conclusiones en prosa**. Saber comunicar
un hallazgo es lo que separa a un analista junior de uno que "solo programa".

---

## 🎯 Orden recomendado (de mayor impacto / menor esfuerzo)

1. **EDA + correlaciones** (notebook) → base obligatoria. *(Ver `analisis_exploratorio.ipynb`)*
2. **Puntuación ponderada bayesiana** → el "wow" técnico, poco código.
3. **Storytelling: 3 preguntas respondidas** → demuestra criterio.
4. **NLP sobre sinopsis** (nube de palabras + sentimiento) → vistoso y llamativo.
5. **Modelo ML con evaluación seria** → el broche si querés apuntar a roles de ML.

---

## 💡 El gancho para tu portfolio

Con el ETL, tu proyecto dice *"sé programar en Python"*. Sumando un notebook de
análisis honesto —EDA + puntuación ponderada + 3 preguntas respondidas— tu
proyecto pasa a decir **"pienso como científico de datos"**. Ese es el salto que
te separa del resto de los juniors.
