WITH espera_actual AS (
    SELECT 
        ROUND(AVG(c.fecha_cita - s.fecha_solicitud), 2) AS media_espera
    FROM solicitud s
    JOIN cita c
        ON s.id_solicitud = c.id_solicitud
    JOIN especialidad e
        ON s.id_especialidad = e.id_especialidad
    WHERE e.nombre_especialidad = 'Neurología'
)

SELECT
    'Neurología' AS especialidad,
    media_espera AS espera_actual,
    ROUND(media_espera * 0.75, 2) AS espera_simulada,
    ROUND(media_espera - (media_espera * 0.75), 2) AS mejora_dias
FROM espera_actual;