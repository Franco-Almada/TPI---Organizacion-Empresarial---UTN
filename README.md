# TPI - Organizacion Empresarial

## Trabajo Práctico Integrador (TPI) | Organización Empresarial
**Tecnicatura Universitaria en Programación (TUP) - Universidad Tecnológica Nacional (UTN)**

## Integrantes:
* **Almada Franco** (Comisión 3)
* **Segota Milagros Soledad** (Comisión 9)

## Objetivo del Proyecto
Este sistema es un simulador de chatbot desarrollado en Python que automatiza el flujo de solicitud y aprobación de vacaciones para la una empresa a la que llamamos "NovaTech", basándose en el modelo diseñado con BPMN 2.0. 

## Arquitectura
* `csv`**: Utilizado para asegurar la persistencia real de los datos en archivos planos locales, simulando un motor transaccional de base de datos.
* `datetime`**: Utilizado para el cálculo cronológico exacto de los días de vacaciones solicitados y la validación lógica de coherencia temporal.

## Archivos Incluidos
* `tp.py`: Script ejecutable principal.
* `empleados.csv`: Registro maestro simulado del personal (`LEGAJO`, `NOMBRE`, `AREA`, `SUPERVISOR`, `DIAS_DISPONIBLES`).
* `solicitudes.csv`: Registro histórico donde se indexan las solicitudes en estado *Pendiente*, *Aprobada* o *Rechazada*.

## Instrucciones:
### Requisitos Previos
* Tener instalado Python 3.x.
### Pasos para ejecutar localmente:
1. Clone este repositorio.
2. Abra una terminal de comandos situada en la carpeta del proyecto.
3. Ejecute el script principal.