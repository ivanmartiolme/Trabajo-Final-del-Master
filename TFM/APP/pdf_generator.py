from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak
)

from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime


def generar_informe_pdf(
    espera_media,
    total_citas,
    medicos_activos,
    especialidad_peor,
    espera_peor,
    especialidad_mejor,
    espera_mejor
):

    archivo = "Informe_Hospitalario.pdf"

    doc = SimpleDocTemplate(archivo)

    estilos = getSampleStyleSheet()

    contenido = []

    fecha = datetime.now().strftime("%d/%m/%Y")

    # -------------------------
    # CABECERA
    # -------------------------

    contenido.append(
        Paragraph(
            "SISTEMA INTELIGENTE DE GESTIÓN SANITARIA",
            estilos["Title"]
        )
    )

    contenido.append(
        Paragraph(
            "Informe Ejecutivo Hospitalario",
            estilos["Heading2"]
        )
    )

    contenido.append(
        Paragraph(
            f"Fecha de generación: {fecha}",
            estilos["Normal"]
        )
    )

    contenido.append(Spacer(1, 20))

    # -------------------------
    # RESUMEN
    # -------------------------

    contenido.append(
        Paragraph(
            "Resumen General",
            estilos["Heading1"]
        )
    )

    contenido.append(
        Paragraph(
            f"""
            El hospital dispone actualmente de
            <b>{medicos_activos} médicos activos</b>
            y ha gestionado un total de
            <b>{total_citas} citas médicas</b>.

            El tiempo medio de espera registrado
            es de <b>{espera_media} días</b>.
            """,
            estilos["BodyText"]
        )
    )

    contenido.append(Spacer(1, 15))

    # -------------------------
    # KPIS
    # -------------------------

    contenido.append(
        Paragraph(
            "Indicadores Clave",
            estilos["Heading1"]
        )
    )

    contenido.append(
        Paragraph(
            f"• Tiempo medio de espera: {espera_media} días",
            estilos["Normal"]
        )
    )

    contenido.append(
        Paragraph(
            f"• Citas registradas: {total_citas}",
            estilos["Normal"]
        )
    )

    contenido.append(
        Paragraph(
            f"• Médicos activos: {medicos_activos}",
            estilos["Normal"]
        )
    )

    contenido.append(Spacer(1, 15))

    # -------------------------
    # ESPECIALIDADES
    # -------------------------

    contenido.append(
        Paragraph(
            "Análisis de Especialidades",
            estilos["Heading1"]
        )
    )

    contenido.append(
        Paragraph(
            f"""
            La especialidad con mayor tiempo de espera es
            <b>{especialidad_peor}</b>,
            alcanzando una media de
            <b>{espera_peor} días</b>.
            """,
            estilos["BodyText"]
        )
    )

    contenido.append(
        Paragraph(
            f"""
            La especialidad con menor tiempo de espera es
            <b>{especialidad_mejor}</b>,
            con una media de
            <b>{espera_mejor} días</b>.
            """,
            estilos["BodyText"]
        )
    )

    contenido.append(Spacer(1, 15))

    # -------------------------
    # DIAGNÓSTICO
    # -------------------------

    contenido.append(
        Paragraph(
            "Diagnóstico Automático",
            estilos["Heading1"]
        )
    )

    diferencia = round(
        float(espera_peor) - float(espera_media),
        2
    )

    contenido.append(
        Paragraph(
            f"""
            El análisis realizado identifica a
            <b>{especialidad_peor}</b>
            como la especialidad con mayor presión
            asistencial.

            Su tiempo medio de espera supera la
            media hospitalaria en aproximadamente
            <b>{diferencia} días</b>.
            """,
            estilos["BodyText"]
        )
    )

    contenido.append(Spacer(1, 15))

    # -------------------------
    # RECOMENDACIONES
    # -------------------------

    contenido.append(
        Paragraph(
            "Recomendaciones",
            estilos["Heading1"]
        )
    )

    contenido.append(
        Paragraph(
            f"• Revisar la planificación de {especialidad_peor}.",
            estilos["Normal"]
        )
    )

    contenido.append(
        Paragraph(
            "• Evaluar posibles redistribuciones de recursos sanitarios.",
            estilos["Normal"]
        )
    )

    contenido.append(
        Paragraph(
            "• Realizar seguimiento periódico de los indicadores asistenciales.",
            estilos["Normal"]
        )
    )

    contenido.append(
        Paragraph(
            "• Utilizar el módulo de simulación para analizar escenarios futuros.",
            estilos["Normal"]
        )
    )

    contenido.append(Spacer(1, 15))

    # -------------------------
    # CONCLUSIÓN
    # -------------------------

    contenido.append(
        Paragraph(
            "Conclusión",
            estilos["Heading1"]
        )
    )

    contenido.append(
        Paragraph(
            f"""
            El hospital presenta una situación
            general estable, aunque la especialidad
            de <b>{especialidad_peor}</b> muestra
            tiempos de espera superiores a la media.

            La monitorización continua y el análisis
            de los indicadores permitirán optimizar
            la planificación asistencial y mejorar
            la atención al paciente.
            """,
            estilos["BodyText"]
        )
    )

    doc.build(contenido)

    return archivo