@echo off
"%~dp0..\..\venv\Scripts\python.exe" "%~dp0x_jog_controller.py"
if errorlevel 1 pause
