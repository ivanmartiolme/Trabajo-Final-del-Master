import streamlit as st
import plotly.express as px

from consultas import (
    obtener_medicos,
    obtener_resumen_medico,
    obtener_ranking_especialidad
)

st.title("👨‍⚕️ Médicos")
st.caption(
    "Información individual y comparativa de profesionales sanitarios."
)

# -----------------------
# Selector
# -----------------------

df_medicos = obtener_medicos()

medico = st.selectbox(
    "Seleccione un médico",
    df_medicos["nombre"]
)

# -----------------------
# Datos
# -----------------------

df_resumen = obtener_resumen_medico(medico)

especialidad = df_resumen["nombre_especialidad"][0]
hospital = df_resumen["hospital"][0]
activo = df_resumen["activo"][0]
citas = df_resumen["total_citas"][0]

estado = "Activo" if activo else "Inactivo"

# -----------------------
# KPIs
# -----------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "🩺 Especialidad",
        especialidad
    )

with col2:
    st.metric(
        "📅 Citas asignadas",
        citas
    )

with col3:
    st.metric(
        "✅ Estado",
        estado
    )

# -----------------------
# Información adicional
# -----------------------

st.divider()

st.subheader("Información del médico")

st.write(f"**Hospital:** {hospital}")
st.write(f"**Especialidad:** {especialidad}")

st.divider()

st.subheader(
    f"📊 Ranking de médicos - {especialidad}"
)

st.caption(
    f"Comparativa de carga asistencial entre los médicos de {especialidad}"
)

df_ranking = obtener_ranking_especialidad(medico)

fig = px.bar(
    df_ranking,
    x="total_citas",
    y="nombre",
    orientation="h",
    labels={
        "total_citas": "Número de citas",
        "nombre": "Médico"
    }
)

fig.update_traces(
    text=df_ranking["total_citas"],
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