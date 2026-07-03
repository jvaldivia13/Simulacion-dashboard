"""
Modelo de simulación: Call center con abandono
===============================================

Llamadas entrantes que esperan un agente. Si la espera supera la
paciencia del cliente, la llamada se ABANDONA. Se modela mediante una
"carrera" (race) entre dos eventos de SimPy:

    result = yield req | env.timeout(patience)

Si gana la solicitud del agente, la llamada es atendida; si gana el
timeout de paciencia, la llamada se abandona. La tasa de abandono es el
KPI crítico en centros de contacto.
"""

from dataclasses import dataclass

import random
import pandas as pd
import simpy


@dataclass
class CallCenterParams:
    """Variables modificables del escenario de call center."""
    simulation_time: int = 480       # minutos simulados
    num_agents: int = 4              # número de agentes
    mean_interarrival: float = 2.0   # tiempo promedio entre llamadas (min)
    min_service_time: float = 3.0    # atención mínima (min)
    max_service_time: float = 9.0    # atención máxima (min)
    abandon_threshold: float = 10.0  # paciencia máxima del cliente (min)
    seed: int = 42


def run_callcenter_simulation(params: CallCenterParams):
    """Ejecuta la simulación y devuelve (DataFrame de eventos, dict de KPIs)."""
    random.seed(params.seed)
    env = simpy.Environment()
    agents = simpy.Resource(env, capacity=params.num_agents)

    rows = []
    busy_time = {"total": 0.0}

    def call(env, name, arrival):
        req = agents.request()
        # Paciencia entre 4 min y el umbral de abandono
        patience = random.uniform(4.0, max(4.0, params.abandon_threshold))
        result = yield req | env.timeout(patience)

        if req in result:
            # Llamada atendida
            start = env.now
            waiting = start - arrival
            service = random.uniform(params.min_service_time,
                                     params.max_service_time)
            busy_time["total"] += service
            yield env.timeout(service)
            agents.release(req)
            rows.append({
                "call": name,
                "arrival": round(arrival, 2),
                "wait": round(waiting, 2),
                "service_time": round(service, 2),
                "status": "attended",
            })
        else:
            # Llamada abandonada: liberar la solicitud pendiente
            req.cancel()
            rows.append({
                "call": name,
                "arrival": round(arrival, 2),
                "wait": round(patience, 2),
                "service_time": 0.0,
                "status": "abandoned",
            })

    def arrivals(env):
        i = 0
        while True:
            yield env.timeout(random.expovariate(1.0 / params.mean_interarrival))
            i += 1
            env.process(call(env, f"L{i:03d}", env.now))

    env.process(arrivals(env))
    env.run(until=params.simulation_time)

    df = pd.DataFrame(rows)
    kpis = _compute_kpis(df, params, busy_time["total"])
    return df, kpis


def _compute_kpis(df: pd.DataFrame, params: CallCenterParams, busy_time: float):
    capacity_time = params.num_agents * params.simulation_time
    if df.empty:
        return {
            "total_calls": 0,
            "attended": 0,
            "abandoned": 0,
            "abandon_rate": 0.0,
            "avg_wait": 0.0,
            "utilization": 0.0,
        }
    attended_mask = df["status"] == "attended"
    return {
        "total_calls": int(len(df)),
        "attended": int(attended_mask.sum()),
        "abandoned": int((df["status"] == "abandoned").sum()),
        "abandon_rate": round(float((df["status"] == "abandoned").mean()), 3),
        "avg_wait": round(float(df["wait"].mean()), 2),
        "utilization": round(float(busy_time / capacity_time), 3),
    }


if __name__ == "__main__":
    df, kpis = run_callcenter_simulation(CallCenterParams())
    print(df.head())
    print("\nKPIs:")
    for k, v in kpis.items():
        print(f"  {k}: {v}")
