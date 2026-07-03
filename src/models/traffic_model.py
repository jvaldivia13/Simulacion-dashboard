"""
Modelo de simulación: Tráfico con semáforo
===========================================

Vehículos que llegan a una intersección y solo pueden cruzar cuando el
semáforo está en verde. El semáforo se modela como un proceso de SimPy
que alterna estados verde/rojo durante toda la simulación.

A diferencia del hospital o el banco, aquí la "capacidad" no depende de
un recurso limitado (ventanilla/cajero), sino de una REGLA TEMPORAL: el
ciclo del semáforo. Es una buena introducción a sistemas urbanos.
"""

from dataclasses import dataclass

import random
import pandas as pd
import simpy


@dataclass
class TrafficParams:
    """Variables modificables del escenario de tráfico."""
    simulation_time: int = 600       # segundos simulados
    green_time: float = 35.0         # duración de la fase verde (s)
    red_time: float = 45.0           # duración de la fase roja (s)
    mean_interarrival: float = 6.0   # tiempo promedio entre llegadas (s)
    cross_time: float = 2.0          # tiempo de cruce por vehículo (s)
    seed: int = 42


def run_traffic_simulation(params: TrafficParams):
    """Ejecuta la simulación y devuelve (DataFrame de eventos, dict de KPIs)."""
    random.seed(params.seed)
    env = simpy.Environment()
    signal = {"green": True}
    lane = simpy.Resource(env, capacity=1)  # cruzan de a uno (fila única)

    rows = []

    def traffic_light(env):
        """Proceso que alterna verde y rojo indefinidamente."""
        while True:
            signal["green"] = True
            yield env.timeout(params.green_time)
            signal["green"] = False
            yield env.timeout(params.red_time)

    def vehicle(env, name, arrival):
        with lane.request() as req:
            yield req
            # Esperar mientras el semáforo esté en rojo
            while not signal["green"]:
                yield env.timeout(0.5)
            start_cross = env.now
            waiting = start_cross - arrival
            yield env.timeout(params.cross_time)
            rows.append({
                "vehicle": name,
                "arrival": round(arrival, 2),
                "cross_start": round(start_cross, 2),
                "wait": round(waiting, 2),
            })

    def arrivals(env):
        i = 0
        while True:
            yield env.timeout(random.expovariate(1.0 / params.mean_interarrival))
            i += 1
            env.process(vehicle(env, f"V{i:04d}", env.now))

    env.process(traffic_light(env))
    env.process(arrivals(env))
    env.run(until=params.simulation_time)

    df = pd.DataFrame(rows)
    kpis = _compute_kpis(df, params)
    return df, kpis


def _compute_kpis(df: pd.DataFrame, params: TrafficParams):
    if df.empty:
        return {
            "processed": 0,
            "avg_wait": 0.0,
            "max_wait": 0.0,
            "throughput_per_hour": 0.0,
        }
    hours = params.simulation_time / 3600.0
    return {
        "processed": int(len(df)),
        "avg_wait": round(float(df["wait"].mean()), 2),
        "max_wait": round(float(df["wait"].max()), 2),
        "throughput_per_hour": round(float(len(df) / hours), 1) if hours else 0.0,
    }


if __name__ == "__main__":
    df, kpis = run_traffic_simulation(TrafficParams())
    print(df.head())
    print("\nKPIs:")
    for k, v in kpis.items():
        print(f"  {k}: {v}")
