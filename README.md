# Sistema de Simulación de Variables Aleatorias y Monte Carlo

Sistema completo de simulación computacional desarrollado en Python con interfaz gráfica (PyQt6) que implementa generación de variables aleatorias, pruebas de bondad de ajuste y simulaciones Monte Carlo.

## 📋 Descripción

Esta aplicación de escritorio permite:

1. **Generar variables aleatorias** de distintas distribuciones usando un generador LCG personalizado
2. **Realizar pruebas de bondad de ajuste** (Chi-cuadrado, Kolmogorov-Smirnov, Shapiro-Wilk)
3. **Ejecutar simulaciones Monte Carlo** para estimar integrales numéricas con visualización animada

## ✨ Características

### Generación de Variables Aleatorias
- **Distribuciones Discretas**: Binomial, Poisson
- **Distribuciones Continuas**: Exponencial, Normal
- Generador LCG (Linear Congruential Generator) personalizado
- Semilla manual o automática basada en tiempo del sistema
- Visualización con histogramas y estadísticas descriptivas
- Exportación de datos a TXT/CSV

### Análisis y Pruebas de Ajuste
- **Prueba Chi-cuadrado**: Para distribuciones discretas y continuas
- **Prueba Kolmogorov-Smirnov**: Para distribuciones continuas
- **Prueba Shapiro-Wilk**: Específica para normalidad
- Gráficos Q-Q y comparación de distribuciones empíricas vs teóricas
- Carga de datos externos con configuración avanzada
- Estimación automática de parámetros desde datos

### Simulación Monte Carlo
- Integración numérica usando el método del trapecio
- 8 funciones predefinidas (cuadrática, seno, exponencial, etc.)
- Soporte para funciones personalizadas
- Animación en tiempo real de la simulación
- Gráfico de convergencia
- Comparación con valor real de la integral

### Interfaz
- **Tema claro y oscuro** intercambiable
- Diseño minimalista con tarjetas seleccionables
- Navegación por pestañas con flujo secuencial
- **Scroll vertical** en todas las pestañas para mejor visualización
- Gráficos interactivos adaptables al tema
- Validación de entradas en tiempo real
- Barra de desplazamiento personalizada según el tema

## 🚀 Instalación

### Requisitos
- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Pasos de instalación

1. **Clonar el repositorio**
```bash
git clone https://github.com/tu-usuario/SimulacionApp.git
cd SimulacionApp
```

2. **Crear entorno virtual (recomendado)**
```bash
python -m venv venv

# Activar en Windows
venv\Scripts\activate

# Activar en Linux/Mac
source venv/bin/activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Ejecutar la aplicación**
```bash
python main.py
```

## 📁 Estructura del Proyecto

```
SimulacionApp/
│
├── main.py                        # Punto de entrada de la aplicación
├── setup.py                       # Configuración de instalación
├── requirements.txt               # Dependencias del proyecto
├── README.md                      # Documentación
├── .gitignore                     # Archivos ignorados por Git
│
├── gui/                           # Módulos de interfaz gráfica
│   ├── __init__.py
│   ├── main_window.py            # Ventana principal con pestañas y scroll
│   ├── random_window.py          # Módulo de generación de variables
│   ├── ajuste_window.py          # Módulo de pruebas de ajuste
│   └── montecarlo_window.py      # Módulo de simulación Monte Carlo
│
├── core/                          # Lógica principal y algoritmos
│   ├── __init__.py
│   ├── generador.py              # Generador LCG personalizado
│   ├── distribuciones.py         # Implementación de distribuciones
│   ├── pruebas.py                # Pruebas de bondad de ajuste
│   └── montecarlo.py             # Simulaciones Monte Carlo
│
├── utils/                         # Utilidades y herramientas
│   ├── __init__.py
│   ├── plotter.py                # Gráficos con matplotlib
│   └── file_manager.py           # Manejo de archivos
│
└── data/                          # Carpeta para archivos
    ├── .gitkeep                  # Mantiene carpeta en Git
    ├── ejemplo_datos_normal.txt  # Archivo de ejemplo
    └── resultados.txt            # Archivos exportados (generados)
``` Gráficos con matplotlib
│   └── file_manager.py        # Manejo de archivos
│
├── data/                       # Carpeta para archivos exportados
│   └── resultados.txt
│
├── requirements.txt            # Dependencias del proyecto
└── README.md                   # Este archivo
```

## 🎯 Uso de la Aplicación

### 1. Generación de Variables Aleatorias

1. Selecciona una distribución (tarjeta clickeable)
2. Configura los parámetros de la distribución
3. Elige cantidad de valores a generar (slider de 10 a 2000)
4. Opcional: Activa semilla personalizada
5. Click en "Generar Variables"
6. Visualiza resultados en:
   - **Histograma**: Con curva de densidad teórica
   - **Estadísticas**: Media, varianza, desv. estándar, etc.
   - **Tabla**: Primeros 100 valores generados
7. Exporta datos a archivo TXT o CSV
8. Click en "Pasar a Análisis" para continuar

### 2. Análisis y Pruebas de Ajuste

1. Carga datos:
   - Usa datos de la pestaña anterior, O
   - Carga desde archivo (TXT/CSV) con opciones de:
     - Líneas a omitir
     - Tipo de separador
     - Ignorar valores no numéricos
2. Selecciona la distribución a probar
3. Configura parámetros:
   - Manualmente, O
   - Estimación automática desde datos
4. Elige nivel de significancia (α)
5. Selecciona pruebas a realizar:
   - Chi-cuadrado (siempre disponible)
   - Kolmogorov-Smirnov (solo continuas)
   - Shapiro-Wilk (solo para Normal)
6. Click en "Realizar Pruebas"
7. Visualiza resultados en:
   - **Resultados**: Interpretación automática
   - **Frecuencias**: Tabla observada vs esperada
   - **Gráfico Q-Q**: Comparación de cuantiles
   - **Comparación CDF**: Distribución empírica vs teórica
8. Exporta resultados
9. Click en "Pasar a Monte Carlo" para continuar

### 3. Simulación Monte Carlo

1. Elige función a integrar:
   - **Predefinida**: Selecciona de 8 funciones disponibles
   - **Personalizada**: Ingresa tu propia expresión matemática
     - Ejemplo: `x**2 + sin(x)`
     - Funciones disponibles: sin, cos, tan, exp, log, sqrt, abs
2. Configura parámetros:
   - Número de iteraciones (100 a 100,000)
   - Velocidad de animación (slider)
   - Opcional: Semilla personalizada
3. Click en "Iniciar Simulación"
4. Observa la animación:
   - Puntos verdes: Dentro de la curva
   - Puntos rojos: Fuera de la curva
   - Información en tiempo real de la estimación
5. Controles disponibles:
   - **Pausar**: Detiene la simulación
   - **Reanudar**: Continúa desde donde pausó
6. Al finalizar, visualiza:
   - **Animación**: Resultado final con todos los puntos
   - **Convergencia**: Evolución de la estimación
   - **Resultados**: Estadísticas completas y error
7. Exporta resultados con historial de convergencia

## 🎨 Cambio de Tema

- Click en el botón de tema (esquina superior derecha)
- Alterna entre **Tema Claro** ☀️ y **Tema Oscuro** 🌙
- Todos los gráficos se actualizan automáticamente

## 📊 Métodos Implementados

### Generación de Variables Aleatorias
- **LCG**: `X(n+1) = (a * X(n) + c) mod m`
- **Binomial**: Método de aceptación-rechazo
- **Poisson**: Método de Knuth (λ < 30) e inversión (λ ≥ 30)
- **Exponencial**: Transformación inversa `X = -ln(U) / λ`
- **Normal**: Método Box-Muller

### Pruebas de Bondad de Ajuste
- **Chi-cuadrado**: 
  - Cálculo automático de clases (regla de Sturges)
  - Combinación de clases con frecuencia esperada < 5
- **Kolmogorov-Smirnov**: Máxima diferencia entre CDFs
- **Shapiro-Wilk**: Estadístico W específico para normalidad

### Simulación Monte Carlo
- **Integración numérica**: Método del trapecio con puntos aleatorios
- **Comparación**: Regla de Simpson para valor real

## 📝 Formato de Archivos

### Entrada de Datos
```
# Comentarios con #
# Se pueden omitir líneas desde el inicio
valor1
valor2
valor3
...
```

O con separadores:
```
valor1, valor2, valor3
valor4, valor5, valor6
```

### Salida de Datos
```
# ==============================================================
# Archivo generado: 2025-10-14 15:30:45
# Distribución: normal
# Parámetros: {'mu': 0, 'sigma': 1}
# Semilla: 1234567890
# Cantidad: 1000
# ==============================================================
#
0.123456
-0.987654
1.234567
...
```

## 🔬 Ejemplos de Uso Académico

### Ejemplo 1: Verificar Normalidad de Datos
1. Genera 1000 valores con distribución Normal(μ=0, σ=1)
2. Pasa a análisis y selecciona distribución Normal
3. Ejecuta Shapiro-Wilk
4. Observa que p-valor > 0.05 (no rechaza H0)

### Ejemplo 2: Estimar π
1. Configura función personalizada: `sqrt(1 - x**2)`
2. Límites: a=0, b=1, máximo=1
3. El resultado × 4 ≈ π

### Ejemplo 3: Comparar Distribuciones
1. Genera datos con Poisson(λ=5)
2. En análisis, prueba ajuste con Binomial(n=10, p=0.5)
3. Chi-cuadrado rechazará H0 (distribuciones diferentes)

## ⚠️ Notas Importantes

- Los datos generados son **pseudoaleatorios** (usando LCG)
- Para reproducibilidad, usa **semilla personalizada**
- Las pruebas de bondad de ajuste asumen:
  - Datos independientes
  - Muestra suficientemente grande (n ≥ 30 recomendado)
- La estimación de parámetros desde datos puede aumentar la sensibilidad de las pruebas
- Las simulaciones Monte Carlo convergen con más iteraciones

## 🐛 Solución de Problemas

### La aplicación no inicia
```bash
# Verificar versión de Python
python --version  # Debe ser 3.8+

# Reinstalar dependencias
pip install --upgrade -r requirements.txt
```

### Problemas con el scroll
- Si el contenido no se muestra correctamente, intenta redimensionar la ventana
- El scroll aparece automáticamente cuando el contenido excede el tamaño visible
- Usa la rueda del mouse o arrastra la barra lateral para desplazarte

### Error al cargar archivo
- Verifica que el archivo existe y tiene permisos de lectura
- Asegúrate de configurar correctamente el separador
- Activa "Ignorar valores no numéricos" si hay texto en el archivo
- Prueba con el archivo de ejemplo en `data/ejemplo_datos_normal.txt`

### Gráficos no se muestran
- Verifica que matplotlib esté instalado: `pip install matplotlib`
- En algunos sistemas Linux puede requerir: `sudo apt-get install python3-tk`

### Ventana demasiado grande para la pantalla
- La aplicación ajusta automáticamente el tamaño inicial (1700x900)
- Si tu pantalla es más pequeña, la ventana se redimensionará automáticamente
- Todas las pestañas tienen scroll vertical para contenido extenso

### Error "Unable to set geometry"
- Este es solo un warning, no afecta la funcionalidad
- La aplicación ajusta automáticamente la geometría a tu pantalla
- Puedes ignorar este mensaje de forma segura

## 👥 Autores

**Proyecto Parcial - Primera Unidad**  
Simulación Computacional  
Universidad Nacional del Altiplano (UNA)

## 📄 Licencia

Este proyecto es de uso académico para el curso de Simulación Computacional.

## 🙏 Agradecimientos

- Documentación de SciPy para métodos estadísticos
- Comunidad PyQt6 por ejemplos de interfaz gráfica
- Numerical Recipes para implementación de algoritmos

---

**Fecha de entrega**: 14-10-2025, 23:59 Hrs  
**Exposición**: A partir del 15 de octubre