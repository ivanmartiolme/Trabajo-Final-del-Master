from database import get_connection
import pandas as pd


def obtener_kpis_generales():

    conn = get_connection()

    query = """
    SELECT
        ROUND(AVG(c.fecha_cita - s.fecha_solicitud),2) AS espera_media,
        COUNT(*) AS total_citas
    FROM solicitud s
    JOIN cita c
        ON s.id_solicitud = c.id_solicitud
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df


def obtener_dashboard():

    conn = get_connection()

    query = """
    SELECT
        ROUND(AVG(c.fecha_cita - s.fecha_solicitud),2) AS espera_media,
        COUNT(*) AS total_citas,
        (
            SELECT COUNT(*)
            FROM medico
            WHERE activo = TRUE
        ) AS medicos_activos
    FROM solicitud s
    JOIN cita c
        ON s.id_solicitud = c.id_solicitud
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df

#==========================================
#                ESPECIALIDADES
#==========================================

def obtener_espera_por_especialidad():

    conn = get_connection()

    query = """
    SELECT
        e.nombre_especialidad,
        ROUND(AVG(c.fecha_cita - s.fecha_solicitud),2) AS espera_media
    FROM solicitud s
    JOIN cita c
        ON s.id_solicitud = c.id_solicitud
    JOIN especialidad e
        ON s.id_especialidad = e.id_especialidad
    GROUP BY e.nombre_especialidad
    ORDER BY espera_media DESC
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df


def obtener_especialidades():

    conn = get_connection()

    query = """
    SELECT nombre_especialidad
    FROM especialidad
    ORDER BY nombre_especialidad
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df


def obtener_resumen_especialidad(nombre_especialidad):

    conn = get_connection()

    query = f"""
    SELECT
        e.nombre_especialidad,
        e.tiempo_objetivo_maximo,
        ROUND(AVG(c.fecha_cita - s.fecha_solicitud),2) AS espera_media,
        COUNT(DISTINCT m.id_medico) AS numero_medicos
    FROM especialidad e
    JOIN solicitud s
        ON e.id_especialidad = s.id_especialidad
    JOIN cita c
        ON s.id_solicitud = c.id_solicitud
    JOIN medico m
        ON e.id_especialidad = m.id_especialidad
    WHERE e.nombre_especialidad = '{nombre_especialidad}'
    GROUP BY
        e.nombre_especialidad,
        e.tiempo_objetivo_maximo
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df

def obtener_medicos_especialidad(nombre_especialidad):

    conn = get_connection()

    query = f"""
    SELECT
        m.nombre,
        COUNT(c.id_cita) AS total_citas
    FROM medico m
    LEFT JOIN cita c
        ON m.id_medico = c.id_medico
    JOIN especialidad e
        ON m.id_especialidad = e.id_especialidad
    WHERE e.nombre_especialidad = '{nombre_especialidad}'
    GROUP BY m.nombre
    ORDER BY total_citas DESC
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df

#==========================================
#                MEDICOS
#==========================================
def obtener_medicos():

    conn = get_connection()

    query = """
    SELECT nombre
    FROM medico
    ORDER BY nombre
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df


def obtener_resumen_medico(nombre_medico):

    conn = get_connection()

    query = f"""
    SELECT
        m.nombre,
        e.nombre_especialidad,
        m.hospital,
        m.activo,
        COUNT(c.id_cita) AS total_citas
    FROM medico m
    LEFT JOIN cita c
        ON m.id_medico = c.id_medico
    JOIN especialidad e
        ON m.id_especialidad = e.id_especialidad
    WHERE m.nombre = '{nombre_medico}'
    GROUP BY
        m.nombre,
        e.nombre_especialidad,
        m.hospital,
        m.activo
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df

#==========================================
#                CITAS
#==========================================
def obtener_citas_por_medico(nombre_medico):

    conn = get_connection()

    query = f"""
    SELECT
        c.fecha_cita,
        p.nombre,
        p.edad,
        p.sexo,
        s.prioridad
    FROM cita c
    JOIN solicitud s
        ON c.id_solicitud = s.id_solicitud
    JOIN paciente p
        ON s.id_paciente = p.id_paciente
    JOIN medico m
        ON c.id_medico = m.id_medico
    WHERE m.nombre = '{nombre_medico}'
    ORDER BY c.fecha_cita
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df

#==========================================
#           RANKING ESPECIALIDADES
#==========================================
def obtener_ranking_especialidad(nombre_medico):

    conn = get_connection()

    query = f"""
    SELECT
        m2.nombre,
        COUNT(c.id_cita) AS total_citas
    FROM medico m
    JOIN especialidad e
        ON m.id_especialidad = e.id_especialidad
    JOIN medico m2
        ON e.id_especialidad = m2.id_especialidad
    LEFT JOIN cita c
        ON m2.id_medico = c.id_medico
    WHERE m.nombre = '{nombre_medico}'
    GROUP BY m2.nombre
    ORDER BY total_citas DESC
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df

#==========================================
#      RECOMENDACIONES DE GESTIÓN
#==========================================

def obtener_recomendaciones_gestion():

    df = obtener_espera_por_especialidad()

    media_hospital = df["espera_media"].mean()

    recomendaciones = df[
        df["espera_media"] > media_hospital
    ]

    return recomendaciones

#==========================================
#           INFORME EJECUTIVO
#==========================================

def obtener_resumen_hospital():

    conn = get_connection()

    query = """
    SELECT
        ROUND(
            AVG(c.fecha_cita - s.fecha_solicitud),
            2
        ) AS espera_media,

        COUNT(*) AS total_citas,

        (
            SELECT COUNT(*)
            FROM medico
            WHERE activo = TRUE
        ) AS medicos_activos

    FROM solicitud s
    JOIN cita c
        ON s.id_solicitud = c.id_solicitud
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df