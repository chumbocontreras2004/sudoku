@echo off
echo Instalando dependencias...
py -m pip install --upgrade pyinstaller numpy
echo Creando Sudoku.exe...
py -m PyInstaller --onefile --noconsole --name Sudoku --add-data "index.html;." sudoku.py
echo.
echo Listo. Tu programa esta en la carpeta dist\Sudoku.exe
pause
