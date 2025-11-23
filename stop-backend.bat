@echo off
echo Stopping Backend Server...

taskkill /F /IM uvicorn.exe 2>nul
taskkill /F /FI "WINDOWTITLE eq Backend Server*" 2>nul

echo Backend server stopped!
pause

