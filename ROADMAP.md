# 🗺️ ROADMAP — Cómo hacer crecer este proyecto

> Este proyecto ya está aprobado con la máxima nota de código. A partir de acá
> es tu **laboratorio personal**: no hace falta reescribir nada, solo sumar
> capas, una por commit. Cada mejora de esta lista es una línea que vas a poder
> contar en la descripción del proyecto en LinkedIn o en una entrevista:
> *"le agregué tests", "lo deployé", "lo migré a una base SQL"*.
>
> Un reclutador no busca un TP terminado: busca un proyecto **que evoluciona**.

---

## Cómo usar este roadmap

- Está ordenado de **lo que rinde rápido** a **lo más ambicioso**.
- Hacé **un commit por mejora** (así se ve la historia de aprendizaje en GitHub).
- No tenés que hacer todo. Elegí lo que te copa y avanzá a tu ritmo.
- Al final hay una **secuencia sugerida por semanas** si querés un orden concreto.

---

## ✅ Punto de partida (lo que ya tenés y está muy bien)

- Pipeline **ETL real**: TMDB API → transformación con pandas → dashboard Streamlit.
- Arquitectura limpia con paquete propio `programa/` y **responsabilidad única** por módulo.
- `type hints` y `docstrings` (PEP257) consistentes.
- Manejo de errores **específico** (varios `except` diferenciados, no genéricos).
- Buenas prácticas de repo: `.env.example`, `.gitignore`, `LICENSE`, credenciales fuera del código.
- README multiplataforma con instalación paso a paso.

La base es sólida. Todo lo de abajo construye **encima** de esto.

---

## 🟢 Nivel 1 — Ganancias rápidas (una tarde, alto impacto visual)

Lo que más "peso profesional" da por el esfuerzo que cuesta.

- [ ] **Screenshots / GIF del dashboard en el README.**
      Es el punto #1 para portfolio: quien entra desde LinkedIn **mira la imagen**,
      no corre el código. Un GIF de 5 segundos moviendo los filtros vale más que
      100 líneas de texto. (Podés grabarlo con ShareX, Peek o LICEcap.)

- [ ] **Regenerar `requirements.txt` en UTF-8.**
      Hoy está guardado en UTF-16 y se ve raro en GitHub. Corré:
      ```bash
      pip freeze > requirements.txt
      ```
      Mejor todavía: dejá en el archivo **solo las 4 dependencias directas**
      (`requests`, `pandas`, `streamlit`, `python-dotenv`) con su versión, y no
      las ~40 sub-dependencias que arrastra `pip freeze`. Buen momento para
      aprender la diferencia entre **dependencias directas y transitivas**.

- [ ] **Corregir la URL de `git clone` del README.**
      Hoy apunta a `etl-peliculas-tmdb`, que no coincide con el nombre real del repo.

- [ ] **Quitar el espacio al final de la línea 61 de `transformador.py`.**
      Detalle de PEP8. Configurá tu editor para que recorte espacios al guardar.

- [ ] **Badges en el README** (versión de Python, licencia, "Made with Streamlit").
      Detalle chico, se ve profesional.

---

## 🟡 Nivel 2 — Robustez de ingeniería (lo que separa "tarea" de "proyecto real")

- [ ] **Tests con `pytest`.**
      Es EL punto que más suma en un portfolio de Ciencia de Datos junior.
      Empezá simple: testear `transformar_datos_a_dataframe()` con un JSON de
      ejemplo. Verificá que:
      - renombre las columnas correctamente,
      - descarte las películas con título vacío,
      - convierta `Fecha de Estreno` a `datetime`,
      - devuelva un DataFrame vacío si le pasás una lista vacía.

      Estructura sugerida:
      ```
      tests/
      └── test_transformador.py
      ```
      Te enseña *fixtures* y a testear **sin depender de la API real**.

- [ ] **Logging en vez de `print()`.**
      Hoy usás `print()` para informar estados y errores. Migrar al módulo
      `logging` (niveles `INFO` / `ERROR`) es un salto de madurez chico y muy
      visible en un code review.

- [ ] **Paginación en la extracción.**
      Hoy `extraer_peliculas()` trae solo la página 1 (20 películas). Un loop
      que traiga N páginas multiplica el dataset y hace el dashboard mucho más
      interesante. Buen ejercicio de **iteración + acumulación**.

- [ ] **CI con GitHub Actions.**
      Un workflow que corra `flake8` + `pytest` en cada push. El check verde ✓
      en el repo es una señal fuerte para reclutadores y es fácil de montar.
      Va en `.github/workflows/ci.yml`.

---

## 🔵 Nivel 3 — Crecimiento de producto (lo que lo vuelve "tu proyecto", no un TP)

- [ ] **Persistencia en base de datos (SQLite).**
      Hoy guardás en JSON. Migrar la etapa "Load" a **SQLite** (con `sqlite3`,
      que viene incluido en Python) convierte el ETL en uno "de verdad" y te abre
      la puerta a **SQL**, que es central en Ciencia de Datos. Es el salto
      conceptual más valioso de toda la lista.

- [ ] **Más análisis y gráficos en el dashboard.**
      Distribución de puntuaciones, películas por año, correlación
      popularidad vs. votos, top 10 histórico. Cada gráfico nuevo es contenido
      para mostrar.

- [ ] **Enriquecer los datos con géneros.**
      Los géneros vienen de otro endpoint de TMDB. Sumarlos y permitir filtrar
      por género introduce el concepto de **hacer un *join* entre dos fuentes**.

- [ ] **Deploy público en Streamlit Community Cloud (gratis).**
      El remate para LinkedIn: pasar de "acá está el código" a
      **"acá está la app funcionando, hacé click"**. Un link a la app en vivo
      cambia por completo el impacto del post.
      ⚠️ En el deploy la API key va en los **secrets de Streamlit**, no en `.env`.

---

## 📅 Secuencia sugerida (si querés un orden concreto)

| Cuándo        | Qué hacer                                                        | Resultado |
|---------------|------------------------------------------------------------------|-----------|
| **Semana 1**  | Cosméticos + screenshots/GIF + deploy en Streamlit Cloud         | Ya tenés algo para postear |
| **Semana 2**  | Paginación (más datos) + 2-3 gráficos nuevos en el dashboard     | El dashboard se vuelve rico |
| **Semana 3**  | Tests con pytest + logging + CI en GitHub Actions                | El repo se ve "de ingeniero" |
| **Más adelante** | Migración a SQLite + géneros                                  | Salto conceptual grande |

---

## 💡 Recordá

No estás arreglando un proyecto: lo estás **haciendo crecer**. Cada commit de
esta lista es una historia que podés contar. Empezá por lo que más te divierta,
y no te frenes buscando la perfección: un proyecto vivo con commits constantes
dice más de vos que uno "terminado" y abandonado.

¡A por ello! 🚀
