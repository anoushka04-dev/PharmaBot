@echo off
start "" dist\app.exe
timeout /t 3 /nobreak >nul
start "" index.html