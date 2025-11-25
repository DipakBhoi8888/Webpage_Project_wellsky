@echo off
echo Starting Registration App...
echo.

cd backend
echo Starting FastAPI server...
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

pause