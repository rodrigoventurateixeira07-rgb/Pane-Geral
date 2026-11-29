@echo off
setlocal
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" main.py
) else (
    py -3.12 --version >nul 2>&1
    if not errorlevel 1 (
        py -3.12 main.py
    ) else (
        python main.py
    )
)
if errorlevel 1 (
    echo.
    echo Nao foi possivel iniciar. Consulte o README para instalar Python e pygame.
    pause
)
endlocal
