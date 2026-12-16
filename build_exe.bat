@echo off
title Compilador Temporizador Comodoro (.exe)
python -m pip install --upgrade pip
pip install pywebview pyinstaller
pyinstaller --noconfirm --onefile --windowed --name "Temporizador_Comodoro" --add-data "index.html;." --add-data "icon.svg;." main.py
echo.
echo LISTO! Tu ejecutable esta en: dist\Temporizador_Comodoro.exe
pause
