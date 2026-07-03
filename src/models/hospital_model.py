"""
Modelo de simulación: Admisión hospitalaria
============================================

Escenario de cola de atención. Los pacientes llegan de forma aleatoria
(tiempos entre llegadas exponenciales), esperan una ventanilla libre,
son atendidos durante un tiempo uniforme y salen del sistema.

Patrón común del proyecto:
    1. Definir parámetros con una dataclass.
    2. Ejecutar la simulación con SimPy.
    3. Registrar cada evento en una tabla (DataFrame).
    4. Calcular KPIs.

Este archivo NO depende de ninguna interfaz gráfica: puede usarse desde
Streamlit, un notebook, main.py o un reporte. Esa separación es clave.
"""

from dataclasses import dataclass

import random
import pandas as pd
import simpy


@dataclass
class HospitalParams:
    """Variables modificables del escenario hospitalario."""
    simulation_time: int = 480      # duración de la simulación (minutos)
    num_windows: int = 3            # número de ventanillas de admisión
    mean_interarrival: float = 5.0  # tiempo promedio entre llegadas (min)
    min_service_time: float = 4.0   # atención mínima (min)
    max_service_time: float = 12.0  # atención máxima (min)
    seed: int = 42                  # semilla para reproducibilidad


def run_hospital_simulation(params: HospitalParams):
    """Ejecuta la simulación y devuelve (DataFrame de eventos, dict de KPIs)."""
    random.seed(params.seed)
    env = simpy.Environment()
    windows = simpy.Resource(env, capacity=params.num_windows)

    rows = []
    busy_time = {"total": 0.0}  # tiempo total de ocupación de las ventanillas

    def patient(env, name, arrival):
        """Ciclo de vida de un paciente: llega, espera, es atendido, sale."""
        with windows.request() as req:
            yield req
            start = env.now
            waiting = start - arrival
            service = random.uniform(params.min_service_time,
                                     params.max_service_time)
            busy_time["total"] += service
            yield env.timeout(service)
            finish = env.now
            rows.append({
                "patient": name,
                "arrival": round(arrival, 2),
                "start_service": round(start, 2),
                "finish": round(finish, 2),
                "wait": round(waiting, 2),
                "service_time": round(service, 2),
                "system_time": round(finish - arrival, 2),
            })

    def arrivals(env):
        """Generador de llegadas de pacientes."""
        i = 0
        while True:
            yield env.timeout(random.expovariate(1.0 / params.mean_interarrival))
            i += 1
            arrival = env.now
            env.process(patient(env, f"P{i:03d}", arrival))

    env.process(arrivals(env))
    env.run(until=params.simulation_time)

    df = pd.DataFrame(rows)
    kpis = _compute_kpis(df, params, busy_time["total"])
    return df, kpis


def _compute_kpis(df: pd.DataFrame, params: HospitalParams, busy_time: float):
    """Calcula los indicadores del escenario."""
    capacity_time = params.num_windows * params.simulation_time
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
    # Prueba rápida por consola
    df, kpis = run_hospital_simulation(HospitalParams())
    print(df.head())
    print("\nKPIs:")
    for k, v in kpis.items():
        print(f"  {k}: {v}")
