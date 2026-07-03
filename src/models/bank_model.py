"""
Modelo de simulación: Atención bancaria
========================================

Una agencia bancaria donde los clientes llegan, esperan un cajero
disponible, son atendidos y se retiran. Estructuralmente es un modelo
de colas M/M/c con servicio uniforme.

La función run_bank_simulation devuelve un DataFrame de eventos y un
diccionario de KPIs, igual que el resto de modelos del proyecto.
"""

from dataclasses import dataclass

import random
import pandas as pd
import simpy


@dataclass
class BankParams:
    """Variables modificables del escenario bancario."""
    simulation_time: int = 480      # minutos simulados
    num_cashiers: int = 3           # número de cajeros
    mean_interarrival: float = 4.0  # tiempo promedio entre llegadas (min)
    min_service_time: float = 3.0   # atención mínima (min)
    max_service_time: float = 10.0  # atención máxima (min)
    seed: int = 42


def run_bank_simulation(params: BankParams):
    """Ejecuta la simulación y devuelve (DataFrame de eventos, dict de KPIs)."""
    random.seed(params.seed)
    env = simpy.Environment()
    cashier = simpy.Resource(env, capacity=params.num_cashiers)

    rows = []
    busy_time = {"total": 0.0}

    def customer(env, name, arrival):
        with cashier.request() as req:
            yield req
            start = env.now
            waiting = start - arrival
            service = random.uniform(params.min_service_time,
                                     params.max_service_time)
            busy_time["total"] += service
            yield env.timeout(service)
            finish = env.now
            rows.append({
                "customer": name,
                "arrival": round(arrival, 2),
                "start_service": round(start, 2),
                "finish": round(finish, 2),
                "wait": round(waiting, 2),
                "service_time": round(service, 2),
                "system_time": round(finish - arrival, 2),
            })

    def arrivals(env):
        i = 0
        while True:
            yield env.timeout(random.expovariate(1.0 / params.mean_interarrival))
            i += 1
            env.process(customer(env, f"C{i:03d}", env.now))

    env.process(arrivals(env))
    env.run(until=params.simulation_time)

    df = pd.DataFrame(rows)
    kpis = _compute_kpis(df, params, busy_time["total"])
    return df, kpis


def _compute_kpis(df: pd.DataFrame, params: BankParams, busy_time: float):
    capacity_time = params.num_cashiers * params.simulation_time
    if df.empty:
        return {
            "served": 0,
            "avg_wait": 0.0,
            "max_wait": 0.0,
            "avg_system_time": 0.0,
            "utilization": 0.0,
        }
    return {
        "served": int(len(df)),
        "avg_wait": round(float(df["wait"].mean()), 2),
        "max_wait": round(float(df["wait"].max()), 2),
        "avg_system_time": round(float(df["system_time"].mean()), 2),
        "utilization": round(float(busy_time / capacity_time), 3),
    }


if __name__ == "__main__":
    df, kpis = run_bank_simulation(BankParams())
    print(df.head())
    print("\nKPIs:")
    for k, v in kpis.items():
        print(f"  {k}: {v}")
