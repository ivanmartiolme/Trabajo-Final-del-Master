SELECT
    'Neurología' AS especialidad,
    68.07 AS espera_actual,
    ROUND(68.07 * 0.75, 2) AS espera_simulada,
    ROUND(68.07 - (68.07 * 0.75), 2) AS mejora_dias;