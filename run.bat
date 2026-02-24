@echo off
REM Video to RTSP Converter Launcher for Windows
REM วิดีโอแปลงเป็น RTSP

setlocal enabledelayedexpansion

echo ====================================
echo Video to RTSP Converter
echo ====================================

REM Check if videos folder exists
if not exist "videos" (
    echo Creating videos folder...
    mkdir videos
    echo Please add your video files to the videos folder
)

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found!
    echo Please install Python from https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Check dependencies
echo.
echo Checking dependencies...
pip list | findstr /i "PyYAML" >nul
if errorlevel 1 (
    echo Installing PyYAML...
    pip install -r requirements.txt
)

REM Check FFmpeg
echo.
echo Checking FFmpeg...
ffmpeg -version >nul 2>&1
if errorlevel 1 (
    echo WARNING: FFmpeg not found!
    echo Download from: https://ffmpeg.org/download.html
    echo Add to PATH or place in project folder
)

REM Check MediaMTX
echo.
echo Checking MediaMTX...
mediamtx --version >nul 2>&1
if errorlevel 1 (
    echo WARNING: MediaMTX not found!
    echo Download from: https://github.com/bluenviron/mediamtx/releases
    echo Add to PATH or place in project folder
)

REM Menu
echo.
echo ====================================
echo Select an option:
echo ====================================
echo 1. Run video streamer
echo 2. Run diagnostics
echo 3. Run with custom settings
echo 4. Generate VLC playlist
echo 5. Exit
echo.

set /p choice="Enter choice (1-5): "

if "%choice%"=="1" (
    echo Starting video streamer...
    python main.py
    pause
) else if "%choice%"=="2" (
    echo Running diagnostics...
    python test_rtsp.py
    pause
) else if "%choice%"=="3" (
    echo Running advanced streamer...
    python advanced_example.py
    pause
) else if "%choice%"=="4" (
    echo Generating VLC playlist...
    python test_rtsp.py
    pause
) else if "%choice%"=="5" (
    echo Exiting...
    exit /b 0
) else (
    echo Invalid choice!
    pause
)
