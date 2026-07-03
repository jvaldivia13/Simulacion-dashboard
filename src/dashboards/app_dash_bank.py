"""
Dashboard Dash: Atención bancaria
=================================

Dashboard más profesional con callbacks y gráficos Plotly. Al mover un
slider, Dash recalcula la simulación y actualiza las tarjetas de KPIs,
el histograma de espera y la tabla de eventos.

Ejecutar desde la raíz del proyecto:
    python src/dashboards/app_dash_bank.py

Luego abrir en el navegador: http://127.0.0.1:8050
"""

import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

import plotly.express as px
from dash import Dash, dcc, html, dash_table
from dash.dependencies import Input, Output

from src.models.bank_model import BankParams, run_bank_simulation


app = Dash(__name__)
app.title = "Atención bancaria — Dash"

CARD_STYLE = {
    "border": "1px solid #e0e0e0", "borderRadius": "10px",
    "padding": "16px", "textAlign": "center", "flex": "1",
    "boxShadow": "0 1px 3px rgba(0,0,0,0.08)", "margin": "6px",
}


def kpi_card(title, value):
    return html.Div([
        html.Div(title, style={"fontSize": "13px", "color": "#666"}),
        html.Div(value, style={"fontSize": "26px", "fontWeight": "bold",
                               "color": "#1f4e79"}),
    ], style=CARD_STYLE)


app.layout = html.Div([
    html.H1("🏦 Atención bancaria — Simulación de cajeros"),
    html.P("Ajusta los parámetros y observa cómo Dash recalcula el escenario "
           "en tiempo real."),

    html.Div([
        html.Div([
            html.Label("Número de cajeros"),
            dcc.Slider(1, 8, 1, value=3, id="cashiers",
                       marks={i: str(i) for i in range(1, 9)}),
        ], style={"marginBottom": "18px"}),

        html.Div([
            html.Label("Tiempo medio entre llegadas (min)"),
            dcc.Slider(1, 12, 1, value=4, id="arrival",
                       marks={i: str(i) for i in range(1, 13)}),
        ], style={"marginBottom": "18px"}),

        html.Div([
            html.Label("Tiempo de simulación (min)"),
            dcc.Slider(120, 720, 60, value=480, id="simtime",
                       marks={i: str(i) for i in range(120, 721, 120)}),
        ]),
    ], style={"maxWidth": "700px", "marginBottom": "24px"}),

    html.Div(id="kpis", style={"display": "flex", "flexWrap": "wrap"}),
    dcc.Graph(id="wait_hist"),

    html.H3("Detalle de eventos"),
    dash_table.DataTable(
        id="events_table",
        page_size=10,
        style_table={"overflowX": "auto"},
        style_cell={"fontSize": "13px", "padding": "6px"},
        style_header={"backgroundColor": "#1f4e79", "color": "white",
                      "fontWeight": "bold"},
    ),
], style={"fontFamily": "Segoe UI, Arial, sans-serif",
          "maxWidth": "1100px", "margin": "0 auto", "padding": "20px"})


@app.callback(
    Output("kpis", "children"),
    Output("wait_hist", "figure"),
    Output("events_table", "data"),
    Output("events_table", "columns"),
    Input("cashiers", "value"),
    Input("arrival", "value"),
    Input("simtime", "value"),
)
def update(cashiers, arrival, simtime):
    df, kpis = run_bank_simulation(BankParams(
        num_cashiers=cashiers,
        mean_interarrival=arrival,
        simulation_time=simtime,
    ))

    cards = [
        kpi_card("Clientes atendidos", kpis["served"]),
        kpi_card("Espera promedio (min)", kpis["avg_wait"]),
        kpi_card("Espera máxima (min)", kpis["max_wait"]),
        kpi_card("Tiempo en sistema (min)", kpis["avg_system_time"]),
        kpi_card("Utilización", f"{kpis['utilization'] * 100:.1f}%"),
    ]

    if not df.empty:
        fig = px.histogram(df, x="wait", nbins=20,
                           title="Distribución de tiempos de espera",
                           labels={"wait": "Espera (min)"},
                           color_discrete_sequence=["#1f4e79"])
    else:
        fig = px.histogram(title="Sin datos con estos parámetros")
    fig.update_layout(bargap=0.05, template="simple_white")

    columns = [{"name": c, "id": c} for c in df.columns]
    return cards, fig, df.to_dict("records"), columns


if __name__ == "__main__":
    app.run(debug=True, port=8050)
