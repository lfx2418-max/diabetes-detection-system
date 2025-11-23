@echo off
echo Starting Backend Server in Background...

cd backend
start /B cmd /c "venv\Scripts\activate && uvicorn app:app --port 8000 > backend.log 2>&1"

echo Backend server started in background!
echo Check backend\backend.log for logs
echo.
echo Backend running at: http://localhost:8000
echo.
pause

