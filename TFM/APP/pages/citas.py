import streamlit as st
import plotly.express as px

from consultas import (
    obtener_medicos,
    obtener_citas_por_medico
)

st.title("📅 Citas")
st.caption(
    "Consulta y seguimiento de citas programadas y prioridades asistenciales."
)

# -----------------------
# Selector médico
# -----------------------

df_medicos = obtener_medicos()

medico = st.selectbox(
    "Seleccione un médico",
    df_medicos["nombre"]
)

# -----------------------
# Datos
# -----------------------

df_citas = obtener_citas_por_medico(medico)

# -----------------------
# KPIs
# -----------------------

total_citas = len(df_citas)

pacientes_unicos = df_citas["nombre"].nunique()

prioridad_alta = len(
    df_citas[
        df_citas["prioridad"] == "Urgente"
    ]
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "📅 Total citas",
        total_citas
    )

with col2:
    st.metric(
        "👤 Pacientes únicos",
        pacientes_unicos
    )

with col3:
    st.metric(
        "🚨 Citas urgentes",
        prioridad_alta
    )

# -----------------------
# Tabla
# -----------------------

st.divider()

st.subheader("Listado de citas")

df_citas.columns = [
    "Fecha Cita",
    "Paciente",
    "Edad",
    "Sexo",
    "Prioridad"
]

st.dataframe(
    df_citas,
    use_container_width=True,
    hide_index=True
)

st.divider()

st.subheader("📊 Distribución de prioridades")

df_prioridades = (
    df_citas["Prioridad"]
    .value_counts()
    .reset_index()
)

df_prioridades.columns = [
    "Prioridad",
    "Cantidad"
]

fig = px.pie(
    df_prioridades,
    names="Prioridad",
    values="Cantidad",
    hole=0.4
)

st.plotly_chart(
    fig,
    use_container_width=True
)