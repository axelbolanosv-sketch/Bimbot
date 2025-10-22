@echo off
chcp 65001 >nul
title LuanAI - Start (sin venv)
cd /d "%~dp0"

echo =========================================
echo     LuanAI Desktop (Python sin venv)
echo =========================================
echo.

where python >nul 2>&1
if %errorlevel% neq 0 (
    echo No se encontro Python en PATH. Instala Python 3.11 o superior.
    pause
    exit /b 1
)

python main.py
echo.
echo (si hubo error, revisa 'error.log')
pause
