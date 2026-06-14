import streamlit as st
import plotly.express as px

from consultas import (
    obtener_dashboard,
    obtener_espera_por_especialidad,
    obtener_recomendaciones_gestion
)

st.title("📊 Dashboard General")
st.caption(
    "Visión global de la actividad hospitalaria y los tiempos de espera."
)


# -----------------------------
# KPIs
# -----------------------------

df = obtener_dashboard()

espera_media = df["espera_media"][0]
total_citas = df["total_citas"][0]
medicos_activos = df["medicos_activos"][0]

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "⏳ Espera media (días)",
        espera_media
    )

with col2:
    st.metric(
        "📅 Citas programadas",
        total_citas
    )

with col3:
    st.metric(
        "👨‍⚕️ Médicos activos",
        medicos_activos
    )

# -----------------------------
# GRÁFICO
# -----------------------------

st.divider()

st.subheader("Tiempo medio de espera por especialidad (días)")

df_esperas = obtener_espera_por_especialidad()

fig = px.bar(
    df_esperas,
    x="espera_media",
    y="nombre_especialidad",
    orientation="h",
    labels={
        "espera_media": "Días de espera",
        "nombre_especialidad": "Especialidad"
    }
)

fig.update_traces(
    text=df_esperas["espera_media"],
    textposition="outside"
)

fig.update_layout(
    xaxis_title="Días de espera",
    yaxis_title="Especialidad"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("💡 Recomendaciones de gestión")

df_recomendaciones = obtener_recomendaciones_gestion()

for _, fila in df_recomendaciones.iterrows():

    st.warning(
        f"Se recomienda revisar la dotación de personal en "
        f"{fila['nombre_especialidad']} "
        f"(espera media: {fila['espera_media']} días)."
    )

especialidad_critica = df_esperas.iloc[0]

st.warning(
    f"⚠️ Especialidad con mayor tiempo de espera: "
    f"{especialidad_critica['nombre_especialidad']} "
    f"({especialidad_critica['espera_media']} días)"
)