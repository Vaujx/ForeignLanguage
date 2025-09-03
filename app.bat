@echo off
SET PROJECT_DIR=J:\Personal stuffs\JJ's projects\foreignwords
SET VENV_DIR=%PROJECT_DIR%\venv
SET SCRIPT_NAME=app.py

echo Activating virtual environment...
call "%VENV_DIR%\Scripts\activate.bat"

if errorlevel 1 (
    echo Failed to activate virtual environment. Ensure it exists or run the 'install' command in the Python script first.
    pause
    exit /b 1
)

echo Running the video title translator...
python "%PROJECT_DIR%\%SCRIPT_NAME%"

echo Deactivating virtual environment...
call "%VENV_DIR%\Scripts\deactivate.bat"

echo Done.
pause