@echo off
chcp 65001 >nul
title TCK Hukuk Asistani - Durdur

set "LMS=%USERPROFILE%\.lmstudio\bin\lms.exe"

echo Backend ve arayuz kapatiliyor...
taskkill /FI "WINDOWTITLE eq Hukuk Backend*" /T /F >nul 2>&1
taskkill /FI "WINDOWTITLE eq Hukuk Arayuz*" /T /F >nul 2>&1

for %%P in (8000 5173) do (
    for /f "tokens=5" %%I in ('netstat -ano ^| findstr /R /C:":%%P .*LISTENING"') do (
        taskkill /PID %%I /T /F >nul 2>&1
    )
)

echo LM Studio modeli bellekten cikariliyor ve sunucu durduruluyor...
if exist "%LMS%" (
    "%LMS%" unload --all
    "%LMS%" server stop
)

echo Kapatildi.
timeout /t 3 >nul
