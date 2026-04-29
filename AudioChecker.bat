@echo off
REM Audio Checker - Drag & Drop Batch Script
REM Drag audio files onto this .bat file to analyze them

setlocal enabledelayedexpansion

REM Get the directory where this batch file is located
set SCRIPT_DIR=%~dp0

REM Navigate to the script directory
cd /d "%SCRIPT_DIR%"

REM Activate virtual environment
call .venv\Scripts\activate.bat

REM Check if any files were provided
if "%~1"=="" (
    echo.
    echo Audio Checker - BPM & Key Detector
    echo ==================================
    echo.
    echo Usage: Drag audio files onto this batch file
    echo Supported formats: MP3, WAV, FLAC
    echo.
    pause
    exit /b
)

REM Run Python script with the dragged files
python src\main.py %*

REM Keep the window open to see results
echo.
echo ==================================
echo Analysis complete. Press any key to close...
pause
