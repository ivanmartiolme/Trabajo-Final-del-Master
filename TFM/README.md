# 🏥 Sistema Inteligente de Gestión Sanitaria

## Descripción

Aplicación desarrollada como Trabajo Fin de Máster (TFM) orientada al análisis y optimización de los tiempos de espera sanitarios mediante una base de datos centralizada.

El sistema permite almacenar, consultar y analizar información relacionada con pacientes, solicitudes, citas médicas, especialidades y profesionales sanitarios. Además, incorpora herramientas de visualización, simulación de escenarios y generación automática de informes para apoyar la toma de decisiones hospitalarias.

---

## Objetivos del proyecto

* Centralizar la información sanitaria en una base de datos relacional.
* Analizar los tiempos de espera de los pacientes.
* Identificar especialidades con mayor presión asistencial.
* Evaluar la carga de trabajo de los profesionales sanitarios.
* Simular posibles redistribuciones de recursos médicos.
* Generar informes ejecutivos para la dirección hospitalaria.

---

## Tecnologías utilizadas

* Python
* PostgreSQL
* Streamlit
* Pandas
* Plotly
* ReportLab

---

## Funcionalidades principales

### 📊 Dashboard General

Visualización global de los principales indicadores hospitalarios:

* Tiempo medio de espera.
* Número total de citas.
* Médicos activos.
* Comparativa de tiempos de espera por especialidad.

### 🩺 Gestión de Especialidades

Análisis detallado de cada especialidad médica:

* Tiempo medio de espera.
* Objetivo máximo recomendado.
* Número de médicos asignados.
* Distribución de carga asistencial.

### 👨‍⚕️ Gestión de Médicos

Consulta individual de profesionales sanitarios:

* Especialidad.
* Hospital asignado.
* Estado activo/inactivo.
* Número de citas realizadas.
* Comparativa con otros médicos de la misma especialidad.

### 📅 Gestión de Citas

Seguimiento de la actividad asistencial:

* Listado de citas.
* Pacientes atendidos.
* Distribución por prioridad.
* Indicadores de actividad médica.

### 🔮 Simulación de Recursos

Módulo de simulación orientado a la toma de decisiones:

* Evaluación del impacto de incorporar médicos adicionales.
* Estimación de reducción de tiempos de espera.
* Análisis de escenarios de planificación sanitaria.

### 📄 Informe Ejecutivo

Generación automática de informes hospitalarios en formato PDF:

* Resumen de indicadores clave.
* Análisis de especialidades.
* Diagnóstico automático.
* Recomendaciones de gestión.

---

## Arquitectura del sistema

El proyecto se basa en una arquitectura compuesta por:

1. Base de datos PostgreSQL para el almacenamiento de información.
2. Consultas SQL para el análisis de los datos.
3. Aplicación web desarrollada con Streamlit.
4. Sistema de generación de informes en PDF.
5. Módulo de simulación para apoyo a la planificación sanitaria.

---

## Instalación

Instalar las dependencias del proyecto:

```bash
pip install -r requirements.txt
```

Ejecutar la aplicación:

```bash
streamlit run app.py
```

---

## Resultados esperados

La aplicación proporciona una visión centralizada de la actividad hospitalaria, facilitando el análisis de tiempos de espera, la identificación de cuellos de botella y la evaluación de posibles medidas de optimización de recursos.

---

## Autor

Iván Martínez Olmedo

Trabajo Fin de Máster (TFM)

Sistema Inteligente de Gestión Sanitaria
