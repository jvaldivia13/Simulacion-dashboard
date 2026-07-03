# Guía docente

Material de apoyo para conducir la sesión práctica de simulación de
sistemas con dashboards interactivos.

## Competencias que se desarrollan

- Identificar entidades, recursos, eventos, colas, variables de entrada
  y KPIs en un sistema real.
- Implementar modelos de simulación discreta con Python y SimPy.
- Ejecutar escenarios alternativos modificando parámetros operativos.
- Interpretar indicadores: tiempo de espera, utilización, nivel de
  servicio, abandono y costo total.
- Comunicar resultados mediante dashboards interactivos y reportes
  ejecutivos.

## Secuencia sugerida de la clase

| Momento        | Actividad docente                                        | Herramienta        | Producto esperado                 |
|----------------|----------------------------------------------------------|--------------------|-----------------------------------|
| Inicio         | Explicar entidades, recursos, colas, eventos y KPIs.     | Pizarra + Notebook | Modelo conceptual del sistema     |
| Demostración 1 | Ejecutar admisión hospitalaria y mover sliders.          | Streamlit          | Interpretación básica de KPIs     |
| Demostración 2 | Comparar cajeros en una agencia bancaria.                | Dash               | Decisión sobre capacidad          |
| Práctica 1     | Modificar la política de inventario.                     | Gradio             | Nivel de servicio y costo         |
| Práctica 2     | Analizar el abandono de llamadas.                        | Panel              | Tasa de abandono y utilización    |
| Cierre         | Exportar resultados y preparar conclusiones.             | Excel / Power BI   | Reporte ejecutivo                 |

**Recomendación:** iniciar con Streamlit y Jupyter por su facilidad,
avanzar con Dash o Panel para dashboards más profesionales y cerrar con
Excel o Power BI para reportes ejecutivos. Así el alumnado recorre todo
el ciclo: modelamiento → simulación → visualización → análisis →
comunicación.

## Interpretaciones esperadas por escenario

- **Hospital (Streamlit):** más ventanillas → menor espera, pero también
  menor utilización. Discutir el equilibrio calidad de servicio vs. costo.
- **Banco (Dash):** identificar el punto donde la utilización deja de ser
  crítica; recomendar un número de cajeros.
- **Inventario (Gradio):** *trade-off* de stock. Stock alto reduce
  quiebres pero sube el costo de mantenimiento; stock bajo hace lo
  contrario. El *lead time* es una variable crítica.
- **Call center (Panel):** una mejora operativa no solo reduce la espera,
  también evita pérdida de demanda por abandono.
- **Tráfico (NiceGUI):** la capacidad no depende de un recurso físico sino
  de una regla temporal (ciclo del semáforo). Introducción a smart cities.

## Rúbrica de evaluación sugerida

| Criterio            | Excelente                                                        | Bueno                                    | En proceso                          |
|---------------------|-----------------------------------------------------------------|------------------------------------------|-------------------------------------|
| Modelo conceptual   | Identifica correctamente entidad, recurso, eventos, cola y KPIs.| Identifica la mayoría con algunas omisiones.| Confunde elementos básicos.       |
| Ejecución técnica   | Ejecuta el proyecto, modifica parámetros y corrige errores.     | Ejecuta con ayuda docente.               | No logra ejecutar/interpretar.      |
| Análisis de escenarios | Compara configuraciones y sustenta una recomendación con KPIs.| Compara pero con análisis limitado.      | Describe sin interpretación.        |
| Uso del dashboard   | Usa controles, gráficos, tablas y exporta resultados.          | Usa parcialmente la interfaz.            | Solo observa sin interactuar.       |
| Comunicación        | Conclusiones claras orientadas a decisión.                     | Conclusiones generales.                  | No conecta resultados con decisiones.|

## Notas de preparación

- Verifica antes de clase: `python src/main.py` debe correr sin errores.
- Ten el `requirements.txt` completo instalado si vas a demostrar los
  cinco dashboards en la misma sesión.
- En Windows usa una ruta corta (`C:\SIM`) para evitar errores de rutas
  largas al instalar Jupyter, Panel o el ecosistema notebook.
