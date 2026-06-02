@echo off
cls
echo.
echo ============================================================
echo    X-FORTRESS - Windows Setup
echo    Powered by XsiKOM DIGITAL PROJECTS
echo ============================================================
echo.

python --version > nul 2>^&1
if errorlevel 1 (
    echo [FEHLER] Python nicht gefunden!
    echo Bitte installiere Python 3.11+ von:
    echo https://www.python.org/downloads/
    echo WICHTIG: Haken setzen bei Add Python to PATH
    pause
    exit /b 1
)

echo [OK] Python gefunden:
python --version

echo.
echo [INFO] pip wird aktualisiert...
python -m pip install --upgrade pip --quiet

echo [INFO] Pakete werden installiert...
pip install -r requirements.txt --quiet

if not exist .env (
    copy .env.example .env > nul
    echo [OK] .env Datei erstellt
)

if not exist logs mkdir logs

echo.
echo ============================================================
echo    X-FORTRESS Setup abgeschlossen!
echo    Starte Dashboard mit: streamlit run dashboard.py
echo    Oder starte CLI mit:  python main.py
echo    XsiKOM DIGITAL PROJECTS
echo ============================================================
echo.
pause