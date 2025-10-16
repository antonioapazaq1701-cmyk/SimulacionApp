#!/bin/bash
# Script de inicio rápido para Linux/Mac
# Sistema de Simulación de Variables Aleatorias y Monte Carlo
# Creado por: Antonio Az

# Colores para mejor visualización
RED='\033[0;31m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

clear

echo -e "${BLUE}"
echo "  ========================================"
echo "    SISTEMA DE SIMULACION"
echo "    Variables Aleatorias y Monte Carlo"
echo "  ========================================"
echo "    Creado por: Antonio Az"
echo "  ========================================"
echo -e "${NC}"
echo ""

# Verificar si Python está instalado
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}[ERROR] Python3 no está instalado${NC}"
    echo "Por favor instala Python 3.8 o superior"
    exit 1
fi

echo -e "${GREEN}[OK] Python detectado${NC}"
python3 --version
echo ""

# Crear acceso directo simbólico si no existe (Linux/Mac)
if [ ! -f "▶️ Iniciar Sistema" ]; then
    echo -e "${YELLOW}[INFO] Creando acceso directo para uso rápido...${NC}"
    # Crear script ejecutable
    cat > "▶️ Iniciar Sistema" << 'EOF'
#!/bin/bash
cd "$(dirname "$0")"
./run.sh
EOF
    chmod +x "▶️ Iniciar Sistema"
    if [ -f "▶️ Iniciar Sistema" ]; then
        echo -e "${GREEN}[OK] Acceso directo creado en esta carpeta${NC}"
        echo "     Usa: ./▶️ Iniciar Sistema para acceso rápido"
        echo ""
    fi
fi

# Verificar si existe el entorno virtual
if [ ! -d "venv" ]; then
    echo -e "${YELLOW}[INFO] Configuración inicial (primera vez solamente)...${NC}"
    echo -e "${YELLOW}[INFO] Esto puede tomar 2-3 minutos...${NC}"
    echo ""
    echo -e "${YELLOW}[INFO] Creando entorno virtual...${NC}"
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo -e "${RED}[ERROR] No se pudo crear el entorno virtual${NC}"
        exit 1
    fi
    echo -e "${GREEN}[OK] Entorno virtual creado${NC}"
    echo ""
fi

# Activar entorno virtual
echo -e "${YELLOW}[INFO] Activando entorno virtual...${NC}"
source venv/bin/activate

# Verificar si las dependencias están instaladas
python -c "import PyQt6" 2>/dev/null
if [ $? -ne 0 ]; then
    echo -e "${YELLOW}[INFO] Instalando dependencias necesarias...${NC}"
    echo -e "${YELLOW}[INFO] Esto es solo la primera vez...${NC}"
    echo ""
    pip install --quiet --upgrade pip
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo -e "${RED}[ERROR] No se pudieron instalar las dependencias${NC}"
        exit 1
    fi
    echo ""
    echo -e "${GREEN}[OK] Dependencias instaladas correctamente${NC}"
    echo ""
    echo -e "${BLUE}"
    echo "  ========================================"
    echo "    ¡Configuración completa!"
    echo "    Las próximas ejecuciones serán instantáneas"
    echo "  ========================================"
    echo -e "${NC}"
    echo ""
    sleep 3
fi

# Ejecutar la aplicación
clear
echo -e "${BLUE}"
echo "  ========================================"
echo "    Iniciando Sistema de Simulación..."
echo "  ========================================"
echo "    Creado por: Antonio Az"
echo "  ========================================"
echo -e "${NC}"
echo ""
python main.py

# Desactivar entorno virtual
deactivate

# Si hubo error, mostrar mensaje
if [ $? -ne 0 ]; then
    echo ""
    echo -e "${RED}[ERROR] La aplicación terminó con errores${NC}"
    exit 1
fi