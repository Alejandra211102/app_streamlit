# 📊 Aplicación de Visualización de Datos - Streamlit

## 📌 Descripción

Este proyecto consiste en el desarrollo de una aplicación web interactiva para la visualización de datos, utilizando **Streamlit (Python)**.

El objetivo principal es explorar, analizar y comunicar insights relevantes a partir de un dataset relacionado con eventos registrados (incluyendo variables como ubicación, género, grupo etario, tipo de arma o medio y fecha del hecho).

La aplicación permite al usuario comprender patrones, tendencias y relaciones dentro de los datos mediante diferentes tipos de visualizaciones.

---

## 📁 Dataset

* **Fuente**: Dataset de datos abiertos (Colombia)
* **Formato**: CSV
* **Nombre del archivo**: `dataset_limpio.csv`

### 🧾 Descripción

El dataset contiene información sobre eventos registrados con las siguientes variables principales:

* Departamento
* Municipio
* Código DANE
* Tipo de arma o medio
* Fecha del hecho
* Género
* Grupo etario
* Cantidad de casos

Este conjunto de datos permite realizar análisis territoriales, demográficos y temporales.

---

## 🧠 Hallazgos principales

1. **Concentración territorial**: Los casos no se distribuyen de forma uniforme, sino que se concentran en ciertos departamentos y municipios específicos.

2. **Diferencias por género**: Se identifican variaciones en la cantidad de casos según el género, lo que evidencia patrones sociales diferenciados.

3. **Segmentación por edad**: Algunos grupos etarios concentran una mayor proporción de casos, indicando posibles niveles distintos de exposición.

4. **Variación en el tiempo**: Los casos presentan cambios a lo largo del tiempo, lo que permite identificar tendencias y posibles picos.

5. **Patrones en el uso de medios**: Se evidencia que ciertos tipos de armas o medios son más frecuentes, lo que permite entender mejor la naturaleza de los eventos.


## 📊 Visualizaciones implementadas

La aplicación incluye múltiples visualizaciones alineadas con los principios de análisis de datos:

1. **Gráfico de barras**
   Comparación de casos por departamento.

2. **Histograma**
   Distribución de la variable numérica (cantidad de casos).

3. **Gráfico de dispersión (Scatter plot)**
   Relación entre variables como grupo etario, género y cantidad.

4. **Serie temporal (Line chart)**
   Evolución de los casos a lo largo del tiempo.

5. **Gráfico de pastel (Pie chart)**
   Proporción de casos por tipo de arma o medio.

6. **Gráfico de caja (Boxplot)** *(adicional)*
   Distribución y detección de valores atípicos.

7. **Análisis combinado** *(extra)*
   Relación entre grupo etario y género.

---

## 🛠️ Tecnologías utilizadas

* **Lenguaje**: Python
* **Framework**: Streamlit
* **Librerías**:

  * pandas
  * plotly
  * matplotlib (opcional)

---

## ⚙️ Instalación y ejecución local

### 🔹 Requisitos previos

* Python 3.10 o superior
* pip instalado

---

### 🔹 Pasos

1. Clonar el repositorio:

```bash
git clone https://github.com/Alejandra211102/app_streamlit.git
cd tu_repositorio
```

2. Instalar dependencias:

```bash
pip install -r requirements.txt
```

3. Ejecutar la aplicación:

```bash
python -m streamlit run dataset.py
```

---

## 🌐 Despliegue

La aplicación puede ser desplegada en:

👉 Streamlit Community Cloud
👉 https://share.streamlit.io

---

## 👨‍💻 Autor(es)

* Alejandra Santamaria Gutierrez
* Caterine Suarez

---

## 📌 Notas finales

Este proyecto integra conceptos de análisis de datos, visualización y desarrollo web, permitiendo transformar datos en información útil para la toma de decisiones.

Las visualizaciones fueron diseñadas siguiendo principios de claridad, interpretación y comunicación efectiva de datos.
