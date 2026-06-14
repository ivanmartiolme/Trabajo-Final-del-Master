import streamlit as st

from consultas import (
    obtener_resumen_hospital,
    obtener_espera_por_especialidad
)

from pdf_generator import generar_informe_pdf

st.title("📄 Informe Ejecutivo")

st.caption(
    "Resumen automático de la situación hospitalaria."
)

# ----------------------------------
# Datos generales
# ----------------------------------

df_resumen = obtener_resumen_hospital()

espera_media = df_resumen["espera_media"][0]
citas = df_resumen["total_citas"][0]
medicos = df_resumen["medicos_activos"][0]

# ----------------------------------
# Especialidades
# ----------------------------------

df_esp = obtener_espera_por_especialidad()

peor = df_esp.iloc[0]
mejor = df_esp.iloc[-1]

# ----------------------------------
# Informe visual
# ----------------------------------

st.subheader("Resumen General")

st.write(
    f"""
El hospital dispone actualmente de **{medicos} médicos activos**
y ha gestionado **{citas} citas médicas**.

El tiempo medio de espera registrado es de
**{espera_media} días**.
"""
)

st.subheader("Especialidades")

st.write(
    f"""
La especialidad con mayor tiempo de espera es
**{peor['nombre_especialidad']}**
con una media de **{peor['espera_media']} días**.

La especialidad con menor tiempo de espera es
**{mejor['nombre_especialidad']}**
con una media de **{mejor['espera_media']} días**.
"""
)

st.subheader("Recomendaciones")

if peor["espera_media"] > espera_media:

    st.warning(
        f"""
Se recomienda revisar la planificación de
{peor['nombre_especialidad']},
ya que presenta tiempos de espera superiores
a la media hospitalaria.
"""
    )

st.success(
    """
El sistema recomienda monitorizar
periódicamente la carga asistencial y
evaluar posibles redistribuciones de recursos.
"""
)

st.divider()

# ----------------------------------
# PDF
# ----------------------------------

if st.button("📄 Generar Informe PDF"):

    archivo = generar_informe_pdf(
        espera_media,
        citas,
        medicos,
        peor["nombre_especialidad"],
        peor["espera_media"],
        mejor["nombre_especialidad"],
        mejor["espera_media"]
    )

    with open(archivo, "rb") as pdf:

        st.download_button(
            label="📥 Descargar Informe",
            data=pdf,
            file_name="Informe_Hospitalario.pdf",
            mime="application/pdf"
        )