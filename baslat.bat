@echo off
chcp 65001 >nul
title TCK Hukuk Asistani - Baslatici
setlocal

set "PROJE=%~dp0"
set "PYTHON=%USERPROFILE%\miniconda3\envs\llm_proje\python.exe"
set "LMS=%USERPROFILE%\.lmstudio\bin\lms.exe"
set "MODEL=google/gemma-4-e2b"
set "BAGLAM=16384"
set "API_ADRESI=http://127.0.0.1:8000/health"
set "ARAYUZ_ADRESI=http://localhost:5173"
set "BEKLEME_SINIRI=60"

rem Model adi .env'deki LM_MODEL_NAME'den okunur (yoksa yukaridaki varsayilan kalir)
if exist "%PROJE%.env" (
    for /f "usebackq tokens=1,* delims==" %%a in ("%PROJE%.env") do (
        if /i "%%a"=="LM_MODEL_NAME" set "MODEL=%%b"
    )
)

echo ================================================
echo   TCK Hukuk Asistani baslatiliyor
echo ================================================
echo.

if not exist "%PYTHON%" (
    echo [HATA] Python ortami bulunamadi: %PYTHON%
    echo        "llm_proje" conda ortamini kurun.
    goto hata
)
if not exist "%LMS%" (
    echo [HATA] LM Studio komut satiri bulunamadi: %LMS%
    goto hata
)
if not exist "%PROJE%frontend\node_modules" (
    echo [HATA] Arayuz paketleri kurulu degil. Once: cd frontend ^&^& npm install
    goto hata
)

echo [1/4] LM Studio sunucusu ve model hazirlaniyor...
"%LMS%" server start --port 1234
"%LMS%" ps | findstr /C:"%MODEL%" | findstr /C:" %BAGLAM% " >nul
if errorlevel 1 (
    "%LMS%" unload --all >nul 2>&1
    echo       Model yukleniyor: %MODEL% ^(baglam %BAGLAM%^)
    "%LMS%" load %MODEL% --context-length %BAGLAM% --parallel 1 --yes
    if errorlevel 1 (
        echo [HATA] Model yuklenemedi.
        goto hata
    )
) else (
    echo       Model zaten dogru baglamla yuklu.
)
echo.

echo [2/4] Backend ^(FastAPI, port 8000^) baslatiliyor...
curl -s -o nul "%API_ADRESI%"
if not errorlevel 1 (
    echo       Backend zaten calisiyor.
) else (
    set "PYTHONIOENCODING=utf-8"
    start "Hukuk Backend" /D "%PROJE%" /min cmd /k call "%PYTHON%" -m uvicorn main:app --app-dir backend --port 8000
    call :bekle "%API_ADRESI%" "Backend"
    if errorlevel 1 goto hata
)
echo.

echo [3/4] Arayuz ^(React, port 5173^) baslatiliyor...
curl -s -o nul "%ARAYUZ_ADRESI%"
if not errorlevel 1 (
    echo       Arayuz zaten calisiyor.
) else (
    start "Hukuk Arayuz" /D "%PROJE%frontend" /min cmd /k node_modules\.bin\vite.cmd --port 5173 --strictPort
    call :bekle "%ARAYUZ_ADRESI%" "Arayuz"
    if errorlevel 1 goto hata
)
echo.

echo [4/4] Tarayici aciliyor: %ARAYUZ_ADRESI%
start "" "%ARAYUZ_ADRESI%"
echo.
echo Hazir. Kapatmak icin durdur.bat dosyasini calistirin.
timeout /t 5 >nul
exit /b 0


:bekle
set /a SAYAC=0
:bekle_dongu
curl -s -o nul "%~1"
if not errorlevel 1 (
    echo       %~2 hazir.
    exit /b 0
)
set /a SAYAC+=1
if %SAYAC% geq %BEKLEME_SINIRI% (
    echo [HATA] %~2 %BEKLEME_SINIRI% denemede acilmadi. Simge durumundaki "Hukuk %~2" penceresine bakin.
    exit /b 1
)
timeout /t 2 /nobreak >nul
goto bekle_dongu


:hata
echo.
echo Baslatma tamamlanamadi.
pause
exit /b 1
