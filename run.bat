@echo off
REM Script de inicio rápido para Windows
REM Sistema de Simulación de Variables Aleatorias y Monte Carlo
REM Creado por: Antonio Az

title Sistema de Simulacion - Antonio Az

echo.
echo  ========================================
echo    SISTEMA DE SIMULACION
echo    Variables Aleatorias y Monte Carlo
echo  ========================================
echo    Creado por: Antonio Az
echo  ========================================
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python no esta instalado o no esta en el PATH
    echo.
    echo Por favor instala Python 3.8 o superior desde python.org
    echo.
    pause
    exit /b 1
)

echo [OK] Python detectado
python --version
echo.

REM Crear acceso directo automáticamente si no existe
if not exist "▶️ Iniciar Sistema Simulacion.lnk" (
    echo [INFO] Creando acceso directo para uso rapido...
    cscript //nologo crear_acceso_directo.vbs >nul 2>&1
    if exist "▶️ Iniciar Sistema Simulacion.lnk" (
        echo [OK] Acceso directo creado en esta carpeta
        echo      Usa: "▶️ Iniciar Sistema Simulacion" para acceso rapido
        echo.
    )
)

REM Verificar si existe el entorno virtual
if not exist "venv\" (
    echo [INFO] Configuracion inicial (primera vez solamente)...
    echo [INFO] Esto puede tomar 2-3 minutos...
    echo.
    echo [INFO] Creando entorno virtual...
    python -m venv venv
    if errorlevel 1 (
        echo [ERROR] No se pudo crear el entorno virtual
        pause
        exit /b 1
    )
    echo [OK] Entorno virtual creado
    echo.
)

REM Activar entorno virtual
echo [INFO] Activando entorno virtual...
call venv\Scripts\activate.bat

REM Verificar si las dependencias están instaladas
python -c "import PyQt6" >nul 2>&1
if errorlevel 1 (
    echo [INFO] Instalando dependencias necesarias...
    echo [INFO] Esto es solo la primera vez...
    echo.
    pip install --quiet --upgrade pip
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERROR] No se pudieron instalar las dependencias
        pause
        exit /b 1
    )
    echo.
    echo [OK] Dependencias instaladas correctamente
    echo.
    echo  ========================================
    echo    ¡Configuracion completa!
    echo    Las proximas ejecuciones seran instantaneas
    echo  ========================================
    echo.
    timeout /t 3 >nul
)

REM Ejecutar la aplicación
cls
echo.
echo  ========================================
echo    Iniciando Sistema de Simulacion...
echo  ========================================
echo    Creado por: Antonio Az
echo  ========================================
echo.
python main.py

REM Si hubo error, mostrar mensaje
if errorlevel 1 (
    echo.
    echo [ERROR] La aplicacion termino con errores
    echo.
    pause
)

deactivate