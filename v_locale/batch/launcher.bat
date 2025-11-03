@echo off
pushd "%~dp0"
cd ..

where pixi >nul 2>nul
if %errorlevel% neq 0 (
	echo Pixi n'est pas installé ou introuvable dans le PATH.
	echo https://pixi.sh/installation
	pause
	popd
	exit /b
)

if not exist "main.py" (
	echo Erreur : main.py introuvable dans "%cd%"
	pause
	popd
	exit /b
)

pixi run python main.py
popd
pause