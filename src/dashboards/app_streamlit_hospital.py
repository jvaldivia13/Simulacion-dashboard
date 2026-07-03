"""
Dashboard Streamlit: Admisión hospitalaria
===========================================

Interfaz más amigable para iniciar la clase. Controles en la barra
lateral, tarjetas de KPIs y un histograma de tiempos de espera.

Ejecutar desde la raíz del proyecto:
    python -m streamlit run src/dashboards/app_streamlit_hospital.py
"""

import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

import pandas as pd
import streamlit as st

from src.models.hospital_model import HospitalParams, run_hospital_simulation


st.set_page_config(page_title="Admisión hospitalaria", page_icon="🏥",
                   layout="wide")

st.title("🏥 Admisión hospitalaria — Simulación de colas")
st.caption("Modifica los parámetros en la barra lateral y observa cómo "
           "cambian los indicadores.")

# ----- Controles -----
st.sidebar.header("Parámetros del escenario")
simulation_time = st.sidebar.slider("Tiempo de simulación (min)", 60, 720, 480, 30)
num_windows = st.sidebar.slider("Número de ventanillas", 1, 10, 3)
mean_interarrival = st.sidebar.slider("Tiempo medio entre llegadas (min)",
                                      1.0, 15.0, 5.0, 0.5)
min_service = st.sidebar.slider("Atención mínima (min)", 1.0, 10.0, 4.0, 0.5)
max_service = st.sidebar.slider("Atención máxima (min)", 5.0, 25.0, 12.0, 0.5)
seed = st.sidebar.number_input("Semilla", value=42, step=1)

params = HospitalParams(
    simulation_time=simulation_time,
    num_windows=num_windows,
    mean_interarrival=mean_interarrival,
    min_service_time=min_service,
    max_service_time=max_service,
    seed=int(seed),
)

df, kpis = run_hospital_simulation(params)

# ----- KPIs -----
st.subheader("Indicadores clave (KPIs)")
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Pacientes atendidos", kpis["served"])
c2.metric("Espera promedio (min)", kpis["avg_wait"])
c3.metric("Espera máxima (min)", kpis["max_wait"])
c4.metric("Tiempo en sistema (min)", kpis["avg_system_time"])
c5.metric("Utilización", f"{kpis['utilization'] * 100:.1f}%")

# ----- Gráficos -----
col_a, col_b = st.columns(2)
with col_a:
    st.markdown("**Distribución de tiempos de espera**")
    if not df.empty:
        st.bar_chart(df["wait"].value_counts(bins=15).sort_index())
    else:
        st.info("No hubo pacientes atendidos con estos parámetros.")

with col_b:
    st.markdown("**Evolución de la espera por paciente**")
    if not df.empty:
        st.line_chart(df.set_index("patient")["wait"])
    else:
        st.info("Sin datos para graficar.")

# ----- Tabla y descarga -----
st.subheader("Detalle de eventos simulados")
st.dataframe(df, use_container_width=True, height=300)

if not df.empty:
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("⬇️ Descargar resultados (CSV)", csv,
                       "hospital_resultados.csv", "text/csv")

with st.expander("💡 Interpretación esperada en clase"):
    st.write(
        "Si aumenta el número de ventanillas, normalmente baja la espera "
        "promedio, pero también puede disminuir la utilización. Esto permite "
        "discutir el equilibrio entre calidad de servicio y costo operativo."
    )
