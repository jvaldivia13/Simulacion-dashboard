"""
Dashboard Panel: Call center con abandono
==========================================

Panel trabaja bien con widgets técnicos, plantillas y tablas Tabulator.
Es útil cuando se quiere combinar análisis y presentación en un mismo
dashboard.

Ejecutar desde la raíz del proyecto:
    panel serve src/dashboards/app_panel_callcenter.py --show
"""

import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

import pandas as pd
import panel as pn

from src.models.callcenter_model import CallCenterParams, run_callcenter_simulation

pn.extension("tabulator", "plotly")

# ----- Widgets -----
agents = pn.widgets.IntSlider(name="Agentes", start=1, end=12, value=4)
arrival = pn.widgets.FloatSlider(name="Tiempo medio entre llamadas (min)",
                                 start=0.5, end=6.0, value=2.0, step=0.5)
abandon = pn.widgets.FloatSlider(name="Umbral de abandono (min)",
                                 start=5.0, end=20.0, value=10.0, step=1.0)
simtime = pn.widgets.IntSlider(name="Tiempo de simulación (min)",
                               start=120, end=720, value=480, step=60)


def kpi_card(title, value, color="#1f4e79"):
    return pn.pane.HTML(
        f"""
        <div style="border:1px solid #e0e0e0;border-radius:10px;padding:14px;
                    text-align:center;box-shadow:0 1px 3px rgba(0,0,0,.08);">
          <div style="font-size:13px;color:#666;">{title}</div>
          <div style="font-size:24px;font-weight:bold;color:{color};">{value}</div>
        </div>
        """, width=180,
    )


@pn.depends(agents, arrival, abandon, simtime)
def view(num_agents, mean_interarrival, abandon_threshold, simulation_time):
    df, kpis = run_callcenter_simulation(CallCenterParams(
        num_agents=num_agents,
        mean_interarrival=mean_interarrival,
        abandon_threshold=abandon_threshold,
        simulation_time=simulation_time,
    ))

    abandon_color = "#c62828" if kpis["abandon_rate"] > 0.1 else "#2e7d32"
    cards = pn.Row(
        kpi_card("Llamadas totales", kpis["total_calls"]),
        kpi_card("Atendidas", kpis["attended"]),
        kpi_card("Abandonadas", kpis["abandoned"], "#c62828"),
        kpi_card("Tasa de abandono", f"{kpis['abandon_rate'] * 100:.1f}%",
                 abandon_color),
        kpi_card("Espera promedio", f"{kpis['avg_wait']} min"),
        kpi_card("Utilización", f"{kpis['utilization'] * 100:.1f}%"),
    )

    if not df.empty:
        status_counts = df["status"].value_counts().rename_axis("estado")
        status_counts = status_counts.reset_index(name="cantidad")
        bar = status_counts.hvplot.bar(
            x="estado", y="cantidad", color="#1f4e79",
            title="Llamadas atendidas vs abandonadas", height=300,
        ) if _has_hvplot() else pn.pane.DataFrame(status_counts, index=False)
        table = pn.widgets.Tabulator(df, height=280, pagination="local",
                                     page_size=10)
    else:
        bar = pn.pane.Markdown("*Sin datos con estos parámetros.*")
        table = pn.pane.Markdown("")

    return pn.Column(cards, bar, "### Detalle de llamadas", table)


def _has_hvplot():
    try:
        import hvplot.pandas  # noqa: F401
        return True
    except Exception:
        return False


dashboard = pn.template.FastListTemplate(
    title="📞 Call center con abandono — Panel",
    sidebar=[
        "## Parámetros",
        agents, arrival, abandon, simtime,
        pn.pane.Markdown(
            "---\n**Idea clave:** una mejora operativa no solo reduce la "
            "espera, también evita la pérdida de demanda por abandono."
        ),
    ],
    main=[view],
    accent_base_color="#1f4e79",
    header_background="#1f4e79",
)
dashboard.servable()
