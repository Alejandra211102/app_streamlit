import streamlit as st
import pandas as pd
import plotly.express as px
# ==========================================
# CONFIGURACIÓN DE LA PÁGINA
# ==========================================

st.set_page_config(
    page_title="Visualización de Datos",
    page_icon="📊",
    layout="wide"
)

# ==========================================
# CARGA DEL DATASET
# ==========================================

@st.cache_data
def cargar_datos():
    df = pd.read_csv("dataset_limpio.csv", low_memory=False)
    return df

df = cargar_datos()

# ==========================================
# TÍTULO DE LA APP
# ==========================================

st.title("Aplicación Web de Visualización de Datos")
st.write("Esta aplicación tiene como objetivo explorar y analizar el dataset seleccionado para el proyecto de visualización de datos. A partir de este conjunto de datos, se desarrollan cinco gráficos que permiten interpretar la información de manera visual y comprensible. Cada uno de estos gráficos incluye su respectiva explicación, facilitando el entendimiento de los patrones, tendencias y relaciones presentes en los datos. Finalmente, se presentan conclusiones generales basadas en el análisis realizado, las cuales resumen los hallazgos más relevantes del dataset.")

# ==========================================
# INFORMACIÓN GENERAL DEL DATASET
# ==========================================

st.header("Información general del dataset")

st.write("Cantidad de filas y columnas:")

filas, columnas = df.shape

col1, col2 = st.columns(2)

with col1:
    st.metric("Número de filas", filas)

with col2:
    st.metric("Número de columnas", columnas)

# ==========================================
# VISTA PREVIA DEL DATASET
# ==========================================

st.header("Primeras filas del dataset")

st.dataframe(df.head(20))

# ==========================================
# COLUMNAS DEL DATASET
# ==========================================

st.header("Columnas disponibles")

st.write(list(df.columns))

# ==========================================
# TIPOS DE DATOS
# ==========================================

st.header("Tipos de datos")

tipos_datos = pd.DataFrame({
    "Columna": df.columns,
    "Tipo de dato": df.dtypes.astype(str)
})

st.dataframe(tipos_datos)

# ==========================================
# VALORES NULOS
# ==========================================

st.header("Valores nulos por columna")

nulos = pd.DataFrame({
    "Columna": df.columns,
    "Valores nulos": df.isnull().sum(),
    "Porcentaje nulos": (df.isnull().sum() / len(df) * 100).round(2)
})

st.dataframe(nulos)

# ==========================================
# ESTADÍSTICAS BÁSICAS
# ==========================================

st.header("Estadísticas básicas")

st.dataframe(df.describe(include="all"))

# ==========================================
# PRIMERA VISUALIZACIÓN
# Comparación por departamento
# ==========================================

st.subheader("Gráfico 1: Casos por departamento")

st.write("Al analizar los datos por departamento, se nota que los casos no están distribuidos de manera uniforme en el país. Hay regiones donde la cantidad es mucho mayor, lo que puede estar relacionado con factores como la cantidad de población, el nivel de urbanización o incluso la forma en que se reportan los casos. Esto muestra que el fenómeno tiene un comportamiento territorial y que no afecta a todas las zonas por igual.")


# 1. COMPARACIÓN ENTRE CATEGORÍAS

casos_departamento = (
    df.groupby("departamento")["cantidad"]
    .sum()
    .reset_index()
    .sort_values(by="cantidad", ascending=False)
    .head(15)
)

fig1 = px.bar(
    casos_departamento,
    x="departamento",
    y="cantidad",
    text="cantidad",
    title="Departamentos con mayor cantidad de casos registrados",
    labels={"departamento": "Departamento", "cantidad": "Cantidad de casos"}
)

fig1.update_traces(texttemplate="%{text:,.0f}", textposition="outside")
fig1.update_layout(title_x=0.5, height=550)

st.plotly_chart(fig1, use_container_width=True)

st.write(
    "Este gráfico permite comparar los departamentos con mayor cantidad de casos registrados. "
    "Se observa que el fenómeno no se distribuye de manera uniforme, sino que se concentra en ciertos territorios."
)


# ==========================================
# SEGUNDA VISUALIZACIÓN
# Distribución de casos por género
# ==========================================

st.subheader("Gráfico 2: Distribución de casos por género")

st.write(
    "La distribución de casos por género permite identificar diferencias importantes "
    "en la forma en que este fenómeno afecta a la población. En el dataset se observa "
    "que algunos géneros concentran una mayor cantidad de registros, lo cual puede estar "
    "relacionado con niveles distintos de exposición al riesgo, dinámicas sociales o "
    "patrones de reporte. Este análisis es útil porque permite entender mejor qué grupos "
    "aparecen con mayor frecuencia en los datos y facilita pensar en acciones de prevención "
    "con un enfoque más específico."
)

casos_genero = (
    df.groupby("genero")["cantidad"]
    .sum()
    .reset_index()
    .sort_values(by="cantidad", ascending=False)
)

fig5 = px.pie(
    casos_genero,
    names="genero",
    values="cantidad",
    hole=0.45,
    title="Distribución de casos según género"
)

fig5.update_layout(title_x=0.5, height=500)

st.plotly_chart(fig5, use_container_width=True)

# ==========================================
# TERCERA VISUALIZACIÓN
# Distribución de casos según grupo etario
# ==========================================

st.subheader("Gráfico 3: Distribución de casos según grupo etario")

st.write(
    "Al analizar la distribución por grupo etario, se observa que los casos no se presentan de forma uniforme "
    "en todas las edades. Algunos grupos concentran una mayor cantidad de registros, lo que puede indicar una "
    "mayor exposición a situaciones de riesgo o una mayor participación en los eventos reportados. Este tipo de "
    "análisis permite identificar qué segmentos de la población son más relevantes dentro del fenómeno estudiado."
)

casos_edad = (
    df.groupby("grupo_etario")["cantidad"]
    .sum()
    .reset_index()
    .sort_values(by="cantidad", ascending=False)
)

fig2 = px.bar(
    casos_edad,
    x="grupo_etario",
    y="cantidad",
    text="cantidad",
    title="Distribución de casos según grupo etario",
    labels={
        "grupo_etario": "Grupo etario",
        "cantidad": "Cantidad de casos"
    }
)

fig2.update_traces(
    texttemplate="%{text:,.0f}",
    textposition="outside"
)

fig2.update_layout(
    title_x=0.5,
    height=550,
    xaxis_title="Grupo etario",
    yaxis_title="Cantidad de casos"
)

st.plotly_chart(fig2, use_container_width=True)

# ==========================================
# 4. EVOLUCIÓN TEMPORAL
# ==========================================

st.subheader("Grafica 4: Evolución temporal de los casos")

st.write(
    "La evolución temporal permite observar cómo cambian los casos registrados a lo largo del tiempo. "
    "Este análisis ayuda a identificar periodos donde los casos aumentan o disminuyen, así como posibles "
    "picos de comportamiento. En el contexto del dataset, esta gráfica es importante porque permite analizar "
    "si el fenómeno mantiene una tendencia estable o si presenta variaciones significativas en determinados momentos."
)


df["fecha_hecho"] = pd.to_datetime(df["fecha_hecho"], errors="coerce")

casos_tiempo = (
    df.dropna(subset=["fecha_hecho"])
    .groupby("fecha_hecho")["cantidad"]
    .sum()
    .reset_index()
    .sort_values(by="fecha_hecho")
)

fig4 = px.line(
    casos_tiempo,
    x="fecha_hecho",
    y="cantidad",
    markers=True,
    title="Evolución de casos registrados a lo largo del tiempo",
    labels={
        "fecha_hecho": "Fecha del hecho",
        "cantidad": "Cantidad de casos"
    }
)

fig4.update_layout(
    title_x=0.5,
    height=550,
    xaxis_title="Fecha del hecho",
    yaxis_title="Cantidad de casos"
)

st.plotly_chart(fig4, use_container_width=True)


# ==========================================
# 5. COMPOSICIÓN O PROPORCIÓN
# ==========================================

st.header("Gráfica 5. Proporción de casos según tipo de arma o medio")
st.write(
    "Este gráfico permite observar cómo se distribuyen los casos según el tipo de arma o medio utilizado. "
    "Se evidencia que algunos mecanismos concentran una mayor proporción del total, lo que indica que el fenómeno "
    "no ocurre de forma aleatoria, sino que sigue patrones específicos. Este tipo de análisis es clave porque permite "
    "identificar los medios más frecuentes y orientar estrategias de prevención hacia aquellos que tienen mayor impacto."
)


casos_arma = (
    df.groupby("armas_medios")["cantidad"]
    .sum()
    .reset_index()
    .sort_values(by="cantidad", ascending=False)
   
)

# Opcional: tomar solo los más representativos
casos_arma = casos_arma.head(6)

fig5 = px.pie(
    casos_arma,
    names="armas_medios",
    values="cantidad",
    hole=0.4,
    title="Distribución proporcional de casos por tipo de arma o medio"
)

fig5.update_traces(
    textinfo="percent+label"
)

fig5.update_layout(
    title_x=0.5,
    height=550
)

st.plotly_chart(fig5, use_container_width=True)


# ==========================================
# ANÁLISIS: GRUPO ETARIO VS GÉNERO
# ==========================================

st.subheader("Gráfica 6: Relación entre grupo etario y género")

st.write(
    "Al analizar la relación entre el grupo etario y el género, se observa que la distribución de los casos "
    "no es uniforme entre los diferentes segmentos de la población. Algunos grupos de edad presentan una mayor "
    "concentración de casos en un género específico, lo que sugiere que la exposición al fenómeno varía dependiendo "
    "de estas dos variables combinadas. Este resultado permite entender mejor qué poblaciones están más representadas "
    "en los datos y aporta información clave para orientar estrategias de prevención más focalizadas."
)

edad_genero = (
    df.groupby(["grupo_etario", "genero"])["cantidad"]
    .sum()
    .reset_index()
)

fig_edad_genero = px.bar(
    edad_genero,
    x="grupo_etario",
    y="cantidad",
    color="genero",
    barmode="group",
    text="cantidad",
    title="Distribución de casos por grupo etario y género",
    labels={
        "grupo_etario": "Grupo etario",
        "cantidad": "Cantidad de casos",
        "genero": "Género"
    }
)

fig_edad_genero.update_traces(
    texttemplate="%{text:,.0f}",
    textposition="outside"
)

fig_edad_genero.update_layout(
    title_x=0.5,
    height=600
)

st.plotly_chart(fig_edad_genero, use_container_width=True)

