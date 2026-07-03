# Simulación Dashboard Suite

Proyecto educativo de **simulación de sistemas** con Python, SimPy y
dashboards interactivos. Un mismo enfoque de simulación se representa
mediante varias interfaces gráficas —desde Streamlit y Gradio hasta Dash,
Panel y NiceGUI— para que el alumnado comprenda que la simulación no es
solo ejecutar código, sino experimentar con políticas, visualizar
resultados y sustentar decisiones con indicadores.

> **Idea central:** la simulación permite experimentar con un sistema
> antes de modificarlo en la realidad. El dashboard convierte esa
> experimentación en una experiencia visual, interactiva y pedagógica.

---

## Escenarios incluidos

| # | Escenario                  | Modelo                          | Herramienta | Concepto clave                         |
|---|----------------------------|---------------------------------|-------------|----------------------------------------|
| 1 | Admisión hospitalaria      | `hospital_model.py`             | Streamlit   | Cola con recurso limitado (M/M/c)      |
| 2 | Atención bancaria          | `bank_model.py`                 | Dash        | Dimensionar cajeros vs. utilización    |
| 3 | Gestión de inventario      | `inventory_model.py`            | Gradio      | Política (s, Q), nivel de servicio     |
| 4 | Call center con abandono   | `callcenter_model.py`           | Panel       | Carrera atención vs. paciencia         |
| 5 | Tráfico con semáforo       | `traffic_model.py`              | NiceGUI     | Capacidad por regla temporal           |

Además: laboratorio en **Jupyter + ipywidgets** y exportación a
**Excel / Power BI** para reportes ejecutivos.

---

## Estructura del proyecto

```
simulacion-dashboard-suite/
├── data/
│   ├── input/
│   └── output/                # CSV y XLSX generados
├── docs/
│   ├── guia_docente.md
│   └── actividad_alumnas.md
├── notebooks/
│   └── laboratorio_dashboards_simulacion.ipynb
├── src/
│   ├── main.py                # valida todos los modelos por consola
│   ├── models/                # LÓGICA de simulación (sin interfaz)
│   │   ├── hospital_model.py
│   │   ├── bank_model.py
│   │   ├── inventory_model.py
│   │   ├── callcenter_model.py
│   │   ├── traffic_model.py
│   │   └── scenario_runner.py # compara escenarios y exporta a Excel
│   └── dashboards/            # INTERFACES gráficas
│       ├── app_streamlit_hospital.py
│       ├── app_dash_bank.py
│       ├── app_gradio_inventory.py
│       ├── app_panel_callcenter.py
│       └── app_nicegui_traffic.py
├── requirements.txt
├── requirements_minimo.txt
├── quick_start_windows.ps1
├── run_all_dashboards.md
└── README.md
```

La separación **models / dashboards** es clave: el mismo modelo se
reutiliza desde cualquier interfaz, notebook o reporte.

---

## Instalación (Visual Studio Code)

### Windows (recomendado usar ruta corta, p. ej. `C:\SIM` o `D:\SIM`)

```powershell
cd "D:\SIM\simulacion-dashboard-suite"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements_minimo.txt
python src/main.py
```

O usa el atajo:

```powershell
.\quick_start_windows.ps1
```

### macOS / Linux

```bash
cd simulacion-dashboard-suite
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements_minimo.txt
python src/main.py
```

> Para los dashboards de Dash, Gradio, Panel y NiceGUI instala el
> `requirements.txt` completo.

---

## Cómo ejecutar

Consulta **[run_all_dashboards.md](run_all_dashboards.md)** para el
comando de cada dashboard. Resumen rápido:

```bash
python src/main.py                                              # validar modelos
python -m streamlit run src/dashboards/app_streamlit_hospital.py  # hospital
python src/dashboards/app_dash_bank.py                          # banco
python src/dashboards/app_gradio_inventory.py                   # inventario
panel serve src/dashboards/app_panel_callcenter.py --show       # call center
python src/dashboards/app_nicegui_traffic.py                    # tráfico
python -m src.models.scenario_runner                            # comparar + Excel
```

---

## Patrón común de todos los modelos

```python
@dataclass
class Params:
    simulation_time: int = 480
    capacity: int = 3
    mean_interarrival: float = 5.0
    seed: int = 42

def run_simulation(params):
    # 1. Crear ambiente de simulación
    # 2. Crear recursos
    # 3. Generar entidades
    # 4. Registrar eventos
    # 5. Calcular KPIs
    return df_results, kpis
```

| Concepto de simulación | Representación en el código           | Ejemplo                       |
|------------------------|----------------------------------------|-------------------------------|
| Entidad                | `env.process(...)`                     | Paciente, cliente, llamada    |
| Recurso                | `simpy.Resource(env, capacity=n)`      | Ventanillas, cajeros, agentes |
| Evento                 | `yield env.timeout(...)` / `request`   | Llegada, inicio/fin atención  |
| Cola                   | Requests esperando el recurso          | Pacientes esperando ventanilla|
| Variable de entrada    | Atributo de la dataclass `Params`      | `num_windows`, `reorder_point`|
| KPI                    | Diccionario final `kpis`               | `avg_wait`, `utilization`     |

---

## Solución de problemas frecuentes

| Error                                | Causa probable                       | Solución                                                        |
|--------------------------------------|--------------------------------------|-----------------------------------------------------------------|
| `No module named pandas / simpy`     | Dependencias no instaladas en `.venv`| Activar `.venv` e instalar `requirements_minimo.txt`.          |
| `streamlit no se reconoce`           | Ejecutable no está en PATH           | Usar `python -m streamlit run ...`.                            |
| Windows Long Path support            | Ruta demasiado larga al instalar     | Mover el proyecto a `C:\SIM` o `D:\SIM` y habilitar rutas largas.|
| Panel no abre                        | Panel/hvplot no instalados           | `python -m pip install panel hvplot`, luego `panel serve ...`.  |
| Dash abre pero no actualiza          | Error de importación o callback      | Ejecutar desde la raíz y revisar `sys.path`/imports.            |
| Gradio demora en iniciar             | Carga inicial de dependencias        | Esperar el enlace local y abrirlo en el navegador.             |

---

*Material de apoyo académico para clases prácticas de simulación de
sistemas en Visual Studio Code.*
