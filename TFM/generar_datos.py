import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime, timedelta
import random

fake = Faker('es_ES')
np.random.seed(42)
random.seed(42)

# -----------------------------
# 1. TABLA ESPECIALIDAD
# -----------------------------

especialidades = pd.DataFrame({
    "id_especialidad": range(1, 9),
    "nombre_especialidad": [
        "Cardiología",
        "Dermatología",
        "Traumatología",
        "Oftalmología",
        "Neurología",
        "Digestivo",
        "Otorrinolaringología",
        "Endocrinología"
    ],
    "tiempo_objetivo_maximo": [30, 60, 90, 45, 75, 50, 55, 40]
})

# -----------------------------
# 2. TABLA MÉDICO
# -----------------------------

distribucion_medicos = {
    1: 8,
    2: 5,
    3: 4,
    4: 7,
    5: 3,
    6: 6,
    7: 5,
    8: 4
}

hospitales = [
    "Hospital La Paz",
    "Hospital Gregorio Marañón",
    "Hospital Ramón y Cajal",
    "Hospital Clínico San Carlos"
]

medicos = []
id_medico = 1

for id_esp, cantidad in distribucion_medicos.items():
    for _ in range(cantidad):
        medicos.append({
            "id_medico": id_medico,
            "nombre": fake.name(),
            "id_especialidad": id_esp,
            "hospital": random.choice(hospitales),
            "activo": True
        })
        id_medico += 1

medicos = pd.DataFrame(medicos)

# -----------------------------
# 3. TABLA PACIENTE
# -----------------------------

num_pacientes = 1000

pacientes = []

for i in range(1, num_pacientes + 1):
    pacientes.append({
        "id_paciente": i,
        "nombre": fake.name(),
        "edad": int(np.random.normal(55, 18)),
        "sexo": random.choice(["Hombre", "Mujer"]),
        "comunidad_autonoma": "Madrid"
    })

pacientes = pd.DataFrame(pacientes)

# corregir edades fuera de rango
pacientes["edad"] = pacientes["edad"].clip(18, 90)

# -----------------------------
# 4. TABLA SOLICITUD
# -----------------------------

prioridades = ["Normal", "Preferente", "Urgente"]
prob_prioridad = [0.7, 0.2, 0.1]

solicitudes = []

fecha_inicio = datetime(2025, 6, 1)
fecha_fin = datetime(2026, 5, 31)

for i in range(1, num_pacientes + 1):
    fecha_solicitud = fake.date_between(
        start_date=fecha_inicio,
        end_date=fecha_fin
    )

    solicitudes.append({
        "id_solicitud": i,
        "id_paciente": i,
        "id_especialidad": random.randint(1, 8),
        "fecha_solicitud": fecha_solicitud,
        "prioridad": np.random.choice(
            prioridades,
            p=prob_prioridad
        )
    })

solicitudes = pd.DataFrame(solicitudes)

# -----------------------------
# 5. TABLA CITA
# -----------------------------

rangos_espera = {
    1: (20, 45),
    2: (40, 90),
    3: (60, 120),
    4: (30, 70),
    5: (50, 100),
    6: (35, 75),
    7: (30, 65),
    8: (25, 55)
}

citas = []

for _, solicitud in solicitudes.iterrows():
    esp = solicitud["id_especialidad"]
    prioridad = solicitud["prioridad"]

    espera = random.randint(
        rangos_espera[esp][0],
        rangos_espera[esp][1]
    )

    # Ajuste por prioridad
    if prioridad == "Urgente":
        espera = int(espera * 0.6)
    elif prioridad == "Preferente":
        espera = int(espera * 0.8)

    fecha_cita = solicitud["fecha_solicitud"] + timedelta(days=espera)

    # elegir médico de esa especialidad
    medicos_esp = medicos[
        medicos["id_especialidad"] == esp
    ]
    medico_asignado = medicos_esp.sample(1).iloc[0]["id_medico"]

    citas.append({
        "id_cita": solicitud["id_solicitud"],
        "id_solicitud": solicitud["id_solicitud"],
        "id_medico": medico_asignado,
        "fecha_cita": fecha_cita
    })

citas = pd.DataFrame(citas)

# -----------------------------
# EXPORTAR CSV
# -----------------------------

especialidades.to_csv(
    "especialidades.csv",
    index=False
)

medicos.to_csv(
    "medicos.csv",
    index=False
)

pacientes.to_csv(
    "pacientes.csv",
    index=False
)

solicitudes.to_csv(
    "solicitudes.csv",
    index=False
)

citas.to_csv(
    "citas.csv",
    index=False
)

print("Datos generados correctamente.")