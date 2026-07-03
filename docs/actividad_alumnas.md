# Actividad para el alumnado

Trabaja cada escenario ejecutando su dashboard, moviendo los controles y
registrando los KPIs. Al final, sustenta una recomendación con
indicadores.

---

## 1. Admisión hospitalaria (Streamlit)

```bash
python -m streamlit run src/dashboards/app_streamlit_hospital.py
```

1. Ejecuta el escenario con **1, 3 y 5 ventanillas**.
2. Registra la espera promedio y la utilización en cada caso.
3. Elige la mejor configuración justificando con KPIs.
4. Explica qué pasaría si aumenta la llegada de pacientes en hora punta
   (reduce el tiempo medio entre llegadas y observa).

| Ventanillas | Espera promedio | Utilización |
|-------------|-----------------|-------------|
| 1           |                 |             |
| 3           |                 |             |
| 5           |                 |             |

---

## 2. Atención bancaria (Dash)

```bash
python src/dashboards/app_dash_bank.py
```

5. Compara **1, 2, 3 y 4 cajeros**.
6. Determina en qué punto la utilización deja de ser crítica.
7. Define una recomendación para una agencia bancaria real.
8. Prepara una breve exposición con el histograma de espera.

---

## 3. Gestión de inventario (Gradio)

```bash
python src/dashboards/app_gradio_inventory.py
```

9. Reduce el punto de reposición y observa los quiebres de stock.
10. Aumenta la cantidad de pedido y evalúa el costo total.
11. Propón una política de inventario balanceada.
12. Explica por qué el *lead time* es una variable crítica.

---

## 4. Call center con abandono (Panel)

```bash
panel serve src/dashboards/app_panel_callcenter.py --show
```

13. Ejecuta con **2, 4 y 6 agentes**.
14. Compara la tasa de abandono y la utilización.
15. Explica cuándo conviene contratar más agentes.
16. Propón una meta de abandono máximo aceptable.

---

## 5. Tráfico con semáforo (NiceGUI)

```bash
python src/dashboards/app_nicegui_traffic.py
```

17. Prueba ciclos de **30/30, 45/30 y 30/60** (verde/rojo).
18. Compara la espera promedio y el *throughput* por hora.
19. Discute qué configuración podría funcionar en hora punta.
20. Relaciona el caso con los semáforos inteligentes.

---

## Entregable final

- Tabla comparativa de KPIs por escenario.
- Una recomendación por escenario, sustentada en indicadores.
- Exportar los resultados a Excel/Power BI y armar un reporte ejecutivo
  con tarjetas de KPIs, histograma y comparación por escenario.

```bash
python -m src.models.scenario_runner   # genera los .xlsx en data/output/
```
