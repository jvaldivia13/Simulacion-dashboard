# Comandos para ejecutar cada dashboard

> Ejecuta **siempre desde la raíz del proyecto** (`simulacion-dashboard-suite/`)
> y con el entorno virtual `.venv` activado.

## 0. Validar los modelos (sin abrir dashboards)

```bash
python src/main.py
```

## 1. Hospital — Streamlit

```bash
python -m streamlit run src/dashboards/app_streamlit_hospital.py
```

Abre automáticamente el navegador en `http://localhost:8501`.

## 2. Banco — Dash

```bash
python src/dashboards/app_dash_bank.py
```

Abre manualmente `http://127.0.0.1:8050`.

## 3. Inventario — Gradio

```bash
python src/dashboards/app_gradio_inventory.py
```

Gradio imprime un enlace local (`http://127.0.0.1:7860`). Ábrelo en el navegador.

## 4. Call center — Panel

```bash
panel serve src/dashboards/app_panel_callcenter.py --show
```

Se abre en `http://localhost:5006`.

## 5. Tráfico — NiceGUI

```bash
python src/dashboards/app_nicegui_traffic.py
```

Abre `http://127.0.0.1:8080`.

## 6. Comparar escenarios y exportar a Excel / Power BI

```bash
python -m src.models.scenario_runner
```

Genera los archivos `.xlsx` en `data/output/`.

---

## Tabla resumen

| Escenario   | Herramienta | Comando                                                        |
|-------------|-------------|----------------------------------------------------------------|
| Hospital    | Streamlit   | `python -m streamlit run src/dashboards/app_streamlit_hospital.py` |
| Banco       | Dash        | `python src/dashboards/app_dash_bank.py`                       |
| Inventario  | Gradio      | `python src/dashboards/app_gradio_inventory.py`               |
| Call center | Panel       | `panel serve src/dashboards/app_panel_callcenter.py --show`   |
| Tráfico     | NiceGUI     | `python src/dashboards/app_nicegui_traffic.py`               |
| Notebook    | Jupyter     | Abrir `notebooks/laboratorio_dashboards_simulacion.ipynb`     |
