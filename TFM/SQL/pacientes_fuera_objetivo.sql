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