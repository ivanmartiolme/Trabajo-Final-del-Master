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