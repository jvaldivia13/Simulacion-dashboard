"""
Dashboard Gradio: Gestión de inventario
========================================

Interfaz muy rápida de construir: sliders de entrada, un botón, un
panel JSON con los KPIs, un gráfico de la evolución del stock y una
tabla de resultados diarios.

Ejecutar desde la raíz del proyecto:
    python src/dashboards/app_gradio_inventory.py

Gradio imprime un enlace local (http://127.0.0.1:7860). Ábrelo en el
navegador.
"""

import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

import gradio as gr
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from src.models.inventory_model import InventoryParams, run_inventory_simulation


def simulate(days, initial_stock, reorder_point, order_quantity,
             min_demand, max_demand, lead_time):
    # Asegurar coherencia de la demanda
    min_demand, max_demand = int(min_demand), int(max_demand)
    if min_demand > max_demand:
        min_demand, max_demand = max_demand, min_demand

    params = InventoryParams(
        days=int(days),
        initial_stock=int(initial_stock),
        reorder_point=int(reorder_point),
        order_quantity=int(order_quantity),
        min_daily_demand=min_demand,
        max_daily_demand=max_demand,
        lead_time_days=int(lead_time),
    )
    df, kpis = run_inventory_simulation(params)

    # Gráfico de evolución del stock
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(df["day"], df["stock_end"], marker="o", markersize=3,
            color="#2e7d32", label="Stock al cierre")
    ax.axhline(params.reorder_point, color="#c62828", linestyle="--",
               label="Punto de reposición")
    ax.fill_between(df["day"], 0, df["stock_end"], alpha=0.1, color="#2e7d32")
    ax.set_xlabel("Día")
    ax.set_ylabel("Unidades en stock")
    ax.set_title("Evolución del inventario")
    ax.legend()
    fig.tight_layout()

    kpis_readable = {
        "Nivel de servicio": f"{kpis['service_level'] * 100:.1f}%",
        "Días con quiebre": kpis["stockout_days"],
        "Stock promedio": kpis["avg_stock"],
        "Costo total": kpis["total_cost"],
        "N° de pedidos": kpis["num_orders"],
    }
    return kpis_readable, fig, df


with gr.Blocks(title="Gestión de inventario — Gradio") as demo:
    gr.Markdown("# 📦 Gestión de inventario — Política (s, Q)")
    gr.Markdown("Ajusta la política de reposición y observa el impacto en el "
                "nivel de servicio y el costo total.")

    with gr.Row():
        with gr.Column():
            days = gr.Slider(15, 180, value=60, step=5, label="Días")
            initial_stock = gr.Slider(0, 300, value=120, step=10,
                                      label="Stock inicial")
            reorder_point = gr.Slider(0, 150, value=40, step=5,
                                      label="Punto de reposición (s)")
            order_quantity = gr.Slider(20, 300, value=100, step=10,
                                       label="Cantidad de pedido (Q)")
        with gr.Column():
            min_demand = gr.Slider(0, 40, value=5, step=1,
                                   label="Demanda diaria mínima")
            max_demand = gr.Slider(0, 60, value=25, step=1,
                                   label="Demanda diaria máxima")
            lead_time = gr.Slider(0, 10, value=3, step=1,
                                  label="Lead time (días)")
            button = gr.Button("▶ Ejecutar simulación", variant="primary")

    with gr.Row():
        kpis = gr.JSON(label="KPIs")
        chart = gr.Plot(label="Evolución del stock")

    table = gr.Dataframe(label="Resultados diarios")

    button.click(
        simulate,
        [days, initial_stock, reorder_point, order_quantity,
         min_demand, max_demand, lead_time],
        [kpis, chart, table],
    )


if __name__ == "__main__":
    demo.launch()
