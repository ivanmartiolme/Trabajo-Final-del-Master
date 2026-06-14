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