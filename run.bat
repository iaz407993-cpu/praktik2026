@echo off
chcp 65001 >nul
cd /d "%~dp0"
title SrvWatch EDU - dashboard

rem --- PostgreSQL connection (change password if needed) ---
rem DB_MODE: auto = PostgreSQL if available, otherwise SQLite app\events.db
if not defined DB_MODE set DB_MODE=auto
if not defined DB_HOST set DB_HOST=localhost
if not defined DB_PORT set DB_PORT=5432
if not defined DB_NAME set DB_NAME=server_monitoring
if not defined DB_USER set DB_USER=postgres
if not defined DB_PASSWORD set DB_PASSWORD=postgres

echo Installing requirements...
python -m pip install -q -r requirements.txt
if errorlevel 1 (
  echo ERROR: pip failed. Check that Python is installed and added to PATH.
  pause
  exit /b 1
)

python start.py
pause
