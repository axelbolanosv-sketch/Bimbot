@echo off
chcp 65001 >nul
title LuanAI - Build EXE (onefile)
pushd "%~dp0"
echo =========================================
echo   Build .exe portable (sin Python)
echo =========================================
echo.

where python >nul 2>&1
IF ERRORLEVEL 1 (
  echo ❌ Necesitas Python para construir el .exe (solo para el build).
  pause
  exit /b 1
)

python -m pip install --upgrade pip
python -m pip install "pyinstaller>=6.10"

REM Modo onefile + windowed, incluye assets
python -m PyInstaller --noconfirm --clean --onefile --windowed ^
  --add-data "app/assets;app/assets" ^
  main.py --name LuanAI_Portable

IF ERRORLEVEL 1 (
  echo ❌ Fallo el build.
  pause
  exit /b 1
)

echo ✅ Hecho. Revisa la carpeta dist\ (LuanAI_Portable.exe)
if exist "dist\" start "" "dist\"
echo.
pause
