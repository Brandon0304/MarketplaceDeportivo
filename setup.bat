@echo off
echo 🏆 Configurando SportMarket...
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python no está instalado o no está en el PATH
    echo Por favor instala Python 3.8 o superior desde https://python.org
    pause
    exit /b 1
)

echo ✅ Python encontrado
echo.

REM Crear entorno virtual si no existe
if not exist "venv" (
    echo 📦 Creando entorno virtual...
    python -m venv venv
    if errorlevel 1 (
        echo ❌ Error creando el entorno virtual
        pause
        exit /b 1
    )
    echo ✅ Entorno virtual creado
) else (
    echo ✅ Entorno virtual ya existe
)

echo.

REM Activar entorno virtual
echo 🔧 Activando entorno virtual...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ❌ Error activando el entorno virtual
    pause
    exit /b 1
)

echo ✅ Entorno virtual activado
echo.

REM Instalar dependencias
echo 📚 Instalando dependencias...
pip install -r requirements.txt
if errorlevel 1 (
    echo ❌ Error instalando dependencias
    pause
    exit /b 1
)

echo ✅ Dependencias instaladas
echo.

REM Ejecutar configuración de Django
echo ⚙️ Configurando Django...
python setup.py
if errorlevel 1 (
    echo ❌ Error en la configuración de Django
    pause
    exit /b 1
)

echo.
echo 🎉 ¡SportMarket configurado exitosamente!
echo.
echo Para iniciar el servidor, ejecuta:
echo   python manage.py runserver
echo.
echo Luego abre tu navegador en: http://127.0.0.1:8000
echo.
pause
