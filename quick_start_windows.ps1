# ============================================================
#  quick_start_windows.ps1
#  Arranque rápido del proyecto simulacion-dashboard-suite
#  en Windows PowerShell (Visual Studio Code).
#
#  Uso (desde la carpeta del proyecto):
#      .\quick_start_windows.ps1
#
#  Si PowerShell bloquea la ejecución de scripts, abre una
#  terminal como administrador y ejecuta una sola vez:
#      Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
# ============================================================

Write-Host "==============================================" -ForegroundColor Cyan
Write-Host " Simulacion Dashboard Suite - Arranque rapido " -ForegroundColor Cyan
Write-Host "==============================================" -ForegroundColor Cyan

# 1. Crear entorno virtual si no existe
if (-Not (Test-Path ".venv")) {
    Write-Host "`n[1/4] Creando entorno virtual .venv ..." -ForegroundColor Yellow
    python -m venv .venv
} else {
    Write-Host "`n[1/4] Entorno virtual .venv ya existe." -ForegroundColor Green
}

# 2. Activar entorno virtual
Write-Host "[2/4] Activando entorno virtual ..." -ForegroundColor Yellow
.\.venv\Scripts\Activate.ps1

# 3. Instalar dependencias mínimas
Write-Host "[3/4] Instalando dependencias minimas ..." -ForegroundColor Yellow
python -m pip install --upgrade pip
python -m pip install -r requirements_minimo.txt

# 4. Validar modelos
Write-Host "[4/4] Validando modelos con main.py ..." -ForegroundColor Yellow
python src/main.py

Write-Host "`nListo. Para lanzar el dashboard hospitalario ejecuta:" -ForegroundColor Green
Write-Host "  python -m streamlit run src/dashboards/app_streamlit_hospital.py" -ForegroundColor White
