"""
Comparador de escenarios y exportador para Power BI / Excel
===========================================================

Este módulo ejecuta varios escenarios (variando parámetros) y consolida
resultados en archivos Excel. En un curso puede usarse como base para
trabajos grupales donde cada equipo pruebe políticas diferentes.

Uso:
    python src/models/scenario_runner.py
"""

import os

import pandas as pd

from src.models.hospital_model import HospitalParams, run_hospital_simulation
from src.models.bank_model import BankParams, run_bank_simulation
from src.models.inventory_model import InventoryParams, run_inventory_simulation
from src.models.callcenter_model import CallCenterParams, run_callcenter_simulation
from src.models.traffic_model import TrafficParams, run_traffic_simulation


def compare_hospital_windows(
    windows_list=(1, 2, 3, 4, 5, 6),
    output_path="data/output/hospital_escenarios.xlsx",
):
    """Compara la admisión hospitalaria variando el número de ventanillas."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    rows = []
    for windows in windows_list:
        _, kpis = run_hospital_simulation(HospitalParams(num_windows=windows))
        kpis["resources"] = windows
        rows.append(kpis)
    df = pd.DataFrame(rows)
    # Ordenar columnas: recursos primero
    cols = ["resources"] + [c for c in df.columns if c != "resources"]
    df = df[cols]
    df.to_excel(output_path, index=False)
    return df


def compare_bank_cashiers(
    cashiers_list=(1, 2, 3, 4, 5),
    output_path="data/output/bank_escenarios.xlsx",
):
    """Compara la agencia bancaria variando el número de cajeros."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    rows = []
    for cashiers in cashiers_list:
        _, kpis = run_bank_simulation(BankParams(num_cashiers=cashiers))
        kpis["resources"] = cashiers
        rows.append(kpis)
    df = pd.DataFrame(rows)
    cols = ["resources"] + [c for c in df.columns if c != "resources"]
    df = df[cols]
    df.to_excel(output_path, index=False)
    return df


def compare_callcenter_agents(
    agents_list=(2, 4, 6, 8),
    output_path="data/output/callcenter_escenarios.xlsx",
):
    """Compara el call center variando el número de agentes."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    rows = []
    for agents in agents_list:
        _, kpis = run_callcenter_simulation(CallCenterParams(num_agents=agents))
        kpis["resources"] = agents
        rows.append(kpis)
    df = pd.DataFrame(rows)
    cols = ["resources"] + [c for c in df.columns if c != "resources"]
    df = df[cols]
    df.to_excel(output_path, index=False)
    return df


def export_powerbi_sample(output_path="data/output/simulacion_powerbi.xlsx"):
    """Exporta un libro Excel multi-hoja listo para Power BI / Excel.

    Contiene el detalle de cada escenario y una hoja consolidada de KPIs.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    hospital_df, hospital_kpis = run_hospital_simulation(HospitalParams())
    bank_df, bank_kpis = run_bank_simulation(BankParams())
    inventory_df, inventory_kpis = run_inventory_simulation(InventoryParams())
    call_df, call_kpis = run_callcenter_simulation(CallCenterParams())
    traffic_df, traffic_kpis = run_traffic_simulation(TrafficParams())

    kpi_df = pd.DataFrame([
        {"scenario": "Hospital", **hospital_kpis},
        {"scenario": "Bank", **bank_kpis},
        {"scenario": "Inventory", **inventory_kpis},
        {"scenario": "Call center", **call_kpis},
        {"scenario": "Traffic", **traffic_kpis},
    ])

    with pd.ExcelWriter(output_path) as writer:
        hospital_df.to_excel(writer, sheet_name="Hospital", index=False)
        bank_df.to_excel(writer, sheet_name="Bank", index=False)
        inventory_df.to_excel(writer, sheet_name="Inventory", index=False)
        call_df.to_excel(writer, sheet_name="CallCenter", index=False)
        traffic_df.to_excel(writer, sheet_name="Traffic", index=False)
        kpi_df.to_excel(writer, sheet_name="KPIs", index=False)

    return output_path


if __name__ == "__main__":
    print("Comparando ventanillas del hospital...")
    print(compare_hospital_windows(), "\n")
    print("Comparando cajeros del banco...")
    print(compare_bank_cashiers(), "\n")
    print("Comparando agentes del call center...")
    print(compare_callcenter_agents(), "\n")
    print("Exportando libro para Power BI...")
    print("Generado:", export_powerbi_sample())
