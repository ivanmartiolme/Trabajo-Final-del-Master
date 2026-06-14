import streamlit as st

st.set_page_config(
    page_title="Sistema de Gestión Sanitaria",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 Sistema Inteligente de Gestión Sanitaria")

st.markdown("""
### Plataforma de análisis, optimización y simulación de la actividad hospitalaria

Esta aplicación permite monitorizar indicadores clave relacionados con:

- ⏳ Tiempos de espera de los pacientes.
- 🩺 Rendimiento de las especialidades médicas.
- 👨‍⚕️ Actividad asistencial de los profesionales sanitarios.
- 📅 Gestión y seguimiento de citas médicas.
- 🔮 Simulación de escenarios para apoyar la toma de decisiones.

Utilice el menú lateral para acceder a las diferentes áreas del sistema.
""")

st.divider()

col1, col2 = st.columns(2)

with col1:

    st.info("""
📊 Dashboard

Visualización global de la actividad hospitalaria, indicadores clave y tiempos medios de espera.
""")

    st.info("""
🩺 Especialidades

Análisis detallado de cada especialidad médica, objetivos asistenciales y distribución de carga de trabajo.
""")

    st.info("""
🔮 Simulación

Evaluación de escenarios hipotéticos de redistribución de recursos sanitarios para estimar su impacto sobre los tiempos de espera.
""")

with col2:

    st.info("""
👨‍⚕️ Médicos

Consulta de información individual de los profesionales sanitarios y comparativa dentro de su especialidad.
""")

    st.info("""
📅 Citas

Seguimiento de citas programadas, prioridades asistenciales y pacientes atendidos.
""")

st.divider()

st.success(
    "Sistema conectado a PostgreSQL y actualizado en tiempo real."
)

st.caption(
    "Proyecto desarrollado como Trabajo Fin de Máster (TFM) para el análisis, optimización y simulación de tiempos de espera sanitarios."
)

st.info("""
📄 Informe Ejecutivo

Generación automática de informes de situación hospitalaria y recomendaciones de gestión.
""")