"""
Ejecutor de consola para validar todos los modelos sin abrir dashboards.

Corre los cinco escenarios con sus parámetros por defecto, imprime los
KPIs en pantalla y exporta un CSV por escenario en data/output/.

Uso:
    python src/main.py
"""

import os
import sys

# Permite ejecutar el archivo directamente resolviendo los imports "src.*"
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.models.hospital_model import HospitalParams, run_hospital_simulation
from src.models.bank_model import BankParams, run_bank_simulation
from src.models.inventory_model import InventoryParams, run_inventory_simulation
from src.models.callcenter_model import CallCenterParams, run_callcenter_simulation
from src.models.traffic_model import TrafficParams, run_traffic_simulation


def show(name, kpis):
    print("\n" + "=" * 70)
    print(name)
    print("=" * 70)
    for key, value in kpis.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    models = [
        ("Hospital + Streamlit", lambda: run_hospital_simulation(HospitalParams())),
        ("Banco + Dash", lambda: run_bank_simulation(BankParams())),
        ("Inventario + Gradio", lambda: run_inventory_simulation(InventoryParams())),
        ("Call center + Panel", lambda: run_callcenter_simulation(CallCenterParams())),
        ("Trafico + NiceGUI", lambda: run_traffic_simulation(TrafficParams())),
    ]

    os.makedirs("data/output", exist_ok=True)

    for name, fn in models:
        df, kpis = fn()
        safe_name = name.lower().split("+")[0].strip().replace(" ", "_")
        df.to_csv(f"data/output/{safe_name}_resultados.csv", index=False)
        show(name, kpis)

    print("\nArchivos CSV generados en data/output/")
