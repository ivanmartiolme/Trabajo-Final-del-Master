
SELECT COUNT(*) AS total_especialidades FROM especialidad;

SELECT COUNT(*) AS total_medicos FROM medico;

SELECT COUNT(*) AS total_pacientes FROM paciente;

SELECT COUNT(*) AS total_solicitudes FROM solicitud;

SELECT COUNT(*) AS total_citas FROM cita;

#--------------------------------------------------------------------------

SELECT 
    e.nombre_especialidad,
    ROUND(AVG(c.fecha_cita - s.fecha_solicitud), 2) AS espera_media_dias
FROM solicitud s
JOIN cita c
    ON s.id_solicitud = c.id_solicitud
JOIN especialidad e
    ON s.id_especialidad = e.id_especialidad
GROUP BY e.nombre_especialidad
ORDER BY espera_media_dias DESC;
#--------------------------------------------------------------------------

SELECT 
    e.nombre_especialidad,
    COUNT(*) AS pacientes_fuera_de_objetivo
FROM solicitud s
JOIN cita c
    ON s.id_solicitud = c.id_solicitud
JOIN especialidad e
    ON s.id_especialidad = e.id_especialidad
WHERE (c.fecha_cita - s.fecha_solicitud) > e.tiempo_objetivo_maximo
GROUP BY e.nombre_especialidad
ORDER BY pacientes_fuera_de_objetivo DESC;
#--------------------------------------------------------------------------

SELECT 
    m.id_medico,
    m.nombre,
    e.nombre_especialidad,
    COUNT(*) AS total_citas
FROM cita c
JOIN medico m
    ON c.id_medico = m.id_medico
JOIN especialidad e
    ON m.id_especialidad = e.id_especialidad
GROUP BY 
    m.id_medico,
    m.nombre,
    e.nombre_especialidad
ORDER BY total_citas DESC;
#--------------------------------------------------------------------------

SELECT
    'Neurología' AS especialidad,
    68.07 AS espera_actual,
    ROUND(68.07 * 0.75, 2) AS espera_simulada,
    ROUND(68.07 - (68.07 * 0.75), 2) AS mejora_dias;
#--------------------------------------------------------------------------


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
#--------------------------------------------------------------------------