"""
Dashboard NiceGUI: Tráfico con semáforo
========================================

Aplicación web moderna con sliders, tarjetas de KPIs, un gráfico Plotly
y una tabla. NiceGUI corre su propio servidor.

Ejecutar desde la raíz del proyecto:
    python src/dashboards/app_nicegui_traffic.py

Luego abrir: http://127.0.0.1:8080
"""

import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

import plotly.graph_objects as go
from nicegui import ui

from src.models.traffic_model import TrafficParams, run_traffic_simulation


ui.label("🚦 Tráfico con semáforo — Simulación de intersección").classes(
    "text-2xl font-bold")
ui.label("Analiza cómo la duración de las fases verde y roja afecta la espera "
         "vehicular y el flujo por hora.").classes("text-gray-600")

with ui.row().classes("w-full gap-8"):
    with ui.column().classes("w-72"):
        ui.label("Parámetros").classes("text-lg font-semibold")
        ui.label("Tiempo verde (s)")
        green = ui.slider(min=10, max=90, value=35, step=5).props("label-always")
        ui.label("Tiempo rojo (s)")
        red = ui.slider(min=10, max=90, value=45, step=5).props("label-always")
        ui.label("Tiempo medio entre llegadas (s)")
        arrival = ui.slider(min=2, max=20, value=6, step=1).props("label-always")
        ui.label("Tiempo de simulación (s)")
        simtime = ui.slider(min=300, max=1800, value=600, step=60).props(
            "label-always")
        run_btn = ui.button("▶ Ejecutar simulación")

    with ui.column().classes("flex-1"):
        kpi_row = ui.row().classes("gap-4")
        plot = ui.plotly(go.Figure()).classes("w-full")
        table = ui.table(columns=[], rows=[]).classes("w-full")


def kpi_card(container, title, value):
    with container:
        with ui.card().classes("items-center p-3"):
            ui.label(title).classes("text-xs text-gray-500")
            ui.label(str(value)).classes("text-2xl font-bold text-blue-800")


def run():
    params = TrafficParams(
        simulation_time=int(simtime.value),
        green_time=float(green.value),
        red_time=float(red.value),
        mean_interarrival=float(arrival.value),
    )
    df, kpis = run_traffic_simulation(params)

    # KPIs
    kpi_row.clear()
    kpi_card(kpi_row, "Vehículos procesados", kpis["processed"])
    kpi_card(kpi_row, "Espera promedio (s)", kpis["avg_wait"])
    kpi_card(kpi_row, "Espera máxima (s)", kpis["max_wait"])
    kpi_card(kpi_row, "Flujo por hora", kpis["throughput_per_hour"])

    # Gráfico: histograma de esperas
    fig = go.Figure()
    if not df.empty:
        fig.add_trace(go.Histogram(x=df["wait"], nbinsx=20,
                                   marker_color="#1f4e79"))
    fig.update_layout(title="Distribución de tiempos de espera",
                      xaxis_title="Espera (s)", yaxis_title="Vehículos",
                      bargap=0.05, template="simple_white", height=350)
    plot.update_figure(fig)

    # Tabla
    if not df.empty:
        table.columns = [{"name": c, "label": c, "field": c}
                         for c in df.columns]
        table.rows = df.head(50).to_dict("records")
    table.update()


run_btn.on_click(run)

if __name__ in {"__main__", "__mp_main__"}:
    ui.run(title="Tráfico con semáforo", port=8080, reload=False)
