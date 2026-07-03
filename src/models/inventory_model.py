"""
Modelo de simulación: Gestión de inventario
============================================

Simula el stock de un producto durante varios días con una política de
reposición (s, Q): cuando el stock cae por debajo del punto de
reposición y no hay pedidos pendientes, se lanza una orden que llega
tras el lead time.

Este caso demuestra que NO toda simulación requiere SimPy. Al ser una
evolución día a día, se resuelve con un ciclo for. Es útil en clase para
mostrar que "simular" es reproducir la dinámica de un sistema, no una
librería concreta.
"""

from dataclasses import dataclass

import random
import pandas as pd


@dataclass
class InventoryParams:
    """Variables modificables del escenario de inventario."""
    days: int = 60                  # horizonte de simulación (días)
    initial_stock: int = 120        # stock inicial (unidades)
    reorder_point: int = 40         # punto de reposición s
    order_quantity: int = 100       # cantidad de pedido Q
    min_daily_demand: int = 5       # demanda diaria mínima
    max_daily_demand: int = 25      # demanda diaria máxima
    lead_time_days: int = 3         # días hasta que llega un pedido
    holding_cost: float = 0.5       # costo por unidad en stock por día
    stockout_cost: float = 8.0      # costo por unidad de demanda perdida
    order_cost: float = 50.0        # costo fijo por emitir un pedido
    seed: int = 42


def run_inventory_simulation(params: InventoryParams):
    """Ejecuta la simulación y devuelve (DataFrame diario, dict de KPIs)."""
    random.seed(params.seed)

    stock = params.initial_stock
    pending_orders = []      # lista de (dia_llegada, cantidad)
    rows = []

    total_holding = 0.0
    total_stockout = 0.0
    total_ordering = 0.0
    num_orders = 0

    for day in range(1, params.days + 1):
        # 1. Recepción de pedidos que llegan hoy
        arrived = 0
        still_pending = []
        for arrival_day, qty in pending_orders:
            if arrival_day == day:
                stock += qty
                arrived += qty
            else:
                still_pending.append((arrival_day, qty))
        pending_orders = still_pending

        # 2. Demanda del día
        demand = random.randint(params.min_daily_demand,
                                params.max_daily_demand)
        served = min(stock, demand)
        lost = max(0, demand - stock)
        stock -= served

        # 3. Política de reposición (s, Q)
        order_placed = 0
        if stock <= params.reorder_point and not pending_orders:
            pending_orders.append((day + params.lead_time_days,
                                   params.order_quantity))
            order_placed = params.order_quantity
            num_orders += 1
            total_ordering += params.order_cost

        # 4. Costos del día
        holding = stock * params.holding_cost
        stockout = lost * params.stockout_cost
        total_holding += holding
        total_stockout += stockout

        rows.append({
            "day": day,
            "arrived": arrived,
            "demand": demand,
            "served": served,
            "lost": lost,
            "stock_end": stock,
            "order_placed": order_placed,
            "holding_cost": round(holding, 2),
            "stockout_cost": round(stockout, 2),
        })

    df = pd.DataFrame(rows)
    kpis = _compute_kpis(df, total_holding, total_stockout,
                         total_ordering, num_orders)
    return df, kpis


def _compute_kpis(df, total_holding, total_stockout, total_ordering, num_orders):
    total_demand = int(df["demand"].sum())
    total_served = int(df["served"].sum())
    stockout_days = int((df["lost"] > 0).sum())
    service_level = round(total_served / total_demand, 3) if total_demand else 0.0
    return {
        "service_level": service_level,
        "stockout_days": stockout_days,
        "avg_stock": round(float(df["stock_end"].mean()), 2),
        "total_cost": round(total_holding + total_stockout + total_ordering, 2),
        "num_orders": int(num_orders),
        "holding_cost": round(total_holding, 2),
        "stockout_cost": round(total_stockout, 2),
        "ordering_cost": round(total_ordering, 2),
    }


if __name__ == "__main__":
    df, kpis = run_inventory_simulation(InventoryParams())
    print(df.head())
    print("\nKPIs:")
    for k, v in kpis.items():
        print(f"  {k}: {v}")
