import streamlit as st
import plotly.express as px

from consultas import (
    obtener_especialidades,
    obtener_resumen_especialidad,
    obtener_medicos_especialidad
)

st.title("🩺 Especialidades")
st.caption(
    "Análisis de tiempos de espera y carga asistencial por especialidad."
)

# -----------------------
# Selector
# -----------------------

df_especialidades = obtener_especialidades()

especialidad = st.selectbox(
    "Seleccione una especialidad",
    df_especialidades["nombre_especialidad"]
)

# -----------------------
# KPIs
# -----------------------

df_resumen = obtener_resumen_especialidad(especialidad)

espera_media = df_resumen["espera_media"][0]
objetivo = df_resumen["tiempo_objetivo_maximo"][0]
medicos = df_resumen["numero_medicos"][0]

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "⏳ Espera media (días)",
        espera_media
    )

with col2:
    st.metric(
        "🎯 Tiempo objetivo (días)",
        objetivo
    )

with col3:
    st.metric(
        "👨‍⚕️ Médicos asignados",
        medicos
    )

# -----------------------
# Tabla médicos
# -----------------------

st.divider()

st.subheader("👨‍⚕️ Médicos de la especialidad")

df_medicos = obtener_medicos_especialidad(especialidad)

# Empezar numeración en 1
df_medicos.index = range(1, len(df_medicos) + 1)

# Renombrar columnas
df_medicos.columns = [
    "Médico",
    "Citas Totales"
]

st.dataframe(
    df_medicos,
    use_container_width=True,
    hide_index=True
)

# --------------------------------
# Gráfico distribución citas
# --------------------------------

st.divider()

st.subheader(
    f"📊 Distribución de citas - {especialidad}"
)

st.caption(
    f"Comparativa de carga asistencial entre los médicos de {especialidad}"
)

fig = px.bar(
    df_medicos,
    x="Citas Totales",
    y="Médico",
    orientation="h",
    labels={
        "Citas Totales": "Número de citas",
        "Médico": "Médico"
    }
)

fig.update_traces(
    text=df_medicos["Citas Totales"],
    textposition="outside"
)

fig.update_layout(
    xaxis_title="Número de citas",
    yaxis_title="Médico"
)

st.plotly_chart(
    fig,
    use_container_width=True
)