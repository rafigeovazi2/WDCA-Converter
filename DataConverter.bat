@echo off
echo ============================================================
echo   WDCA Converter - Stasiun GAW Bukit Kototabang
echo ============================================================
echo.
echo Membuka di browser: http://127.0.0.1:5000
echo Tekan Ctrl+C untuk menghentikan server.
echo.

cd /d "%~dp0"
start "" http://127.0.0.1:5000
python app.py
pause
