import streamlit as st

from consultas import (
    obtener_espera_por_especialidad
)

st.title("🔮 Simulación de Recursos")

st.caption(
    "Estimación del impacto de redistribuir médicos entre especialidades."
)

# ---------------------------------
# Datos actuales
# ---------------------------------

df = obtener_espera_por_especialidad()

especialidades = df["nombre_especialidad"].tolist()

# ---------------------------------
# Selectores
# ---------------------------------

col1, col2 = st.columns(2)

with col1:

    origen = st.selectbox(
        "Especialidad origen",
        especialidades
    )

with col2:

    destino = st.selectbox(
        "Especialidad destino",
        especialidades
    )

medicos = st.slider(
    "Médicos a trasladar",
    1,
    5,
    1
)

# ---------------------------------
# Datos actuales
# ---------------------------------

espera_origen = df.loc[
    df["nombre_especialidad"] == origen,
    "espera_media"
].values[0]

espera_destino = df.loc[
    df["nombre_especialidad"] == destino,
    "espera_media"
].values[0]

# ---------------------------------
# Simulación
# ---------------------------------

nueva_origen = round(
    espera_origen * (1 + medicos * 0.10),
    2
)

nueva_destino = round(
    espera_destino * (1 - medicos * 0.10),
    2
)

# ---------------------------------
# Resultado
# ---------------------------------

st.divider()

st.subheader("📊 Resultado de la simulación")

col1, col2 = st.columns(2)

with col1:

    st.metric(
        f"{origen}",
        f"{espera_origen} días",
        delta=f"+{round(nueva_origen-espera_origen,2)}"
    )

with col2:

    st.metric(
        f"{destino}",
        f"{espera_destino} días",
        delta=f"-{round(espera_destino-nueva_destino,2)}"
    )

st.info(
    f"Trasladando {medicos} médico(s) desde "
    f"{origen} hacia {destino}, "
    f"la espera estimada aumentaría en la especialidad origen "
    f"y disminuiría en la especialidad destino."
)