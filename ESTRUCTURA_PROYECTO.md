# Estructura del Proyecto - Documentación Completa

## 📁 Árbol de Archivos Completo

```
SimulacionApp/
│
├── 📄 main.py                          # Punto de entrada principal
├── 📄 setup.py                         # Configuración de instalación
├── 📄 requirements.txt                 # Dependencias Python
├── 📄 .gitignore                       # Archivos ignorados por Git
├── 📄 LICENSE                          # Licencia MIT
│
├── 📄 README.md                        # Documentación principal
├── 📄 GUIA_USUARIO.md                  # Guía detallada de uso
├── 📄 CONTRIBUTING.md                  # Guía para contribuidores
├── 📄 ESTRUCTURA_PROYECTO.md           # Este archivo
│
├── 📄 run.bat                          # Script de inicio (Windows)
├── 📄 run.sh                           # Script de inicio (Linux/Mac)
│
├── 📂 gui/                             # Módulos de interfaz gráfica
│   ├── 📄 __init__.py                 # Inicialización del paquete
│   ├── 📄 main_window.py              # Ventana principal y temas
│   ├── 📄 random_window.py            # Generación de variables
│   ├── 📄 ajuste_window.py            # Pruebas de ajuste
│   └── 📄 montecarlo_window.py        # Simulación Monte Carlo
│
├── 📂 core/                            # Lógica y algoritmos
│   ├── 📄 __init__.py                 # Inicialización del paquete
│   ├── 📄 generador.py                # Generador LCG
│   ├── 📄 distribuciones.py           # Distribuciones de probabilidad
│   ├── 📄 pruebas.py                  # Pruebas estadísticas
│   └── 📄 montecarlo.py               # Simulaciones Monte Carlo
│
├── 📂 utils/                           # Utilidades
│   ├── 📄 __init__.py                 # Inicialización del paquete
│   ├── 📄 plotter.py                  # Gráficos con matplotlib
│   └── 📄 file_manager.py             # Manejo de archivos
│
└── 📂 data/                            # Datos y resultados
    ├── 📄 .gitkeep                    # Mantiene carpeta en Git
    ├── 📄 ejemplo_datos_normal.txt    # Archivo de ejemplo
    └── 📄 resultados.txt              # Archivos generados (no en Git)
```

## 📦 Descripción de Cada Archivo

### Raíz del Proyecto

#### `main.py` (23 líneas)
- **Propósito**: Punto de entrada de la aplicación
- **Responsabilidades**:
  - Inicializar QApplication
  - Crear ventana principal
  - Manejar errores fatales
  - Ejecutar event loop

#### `setup.py` (47 líneas)
- **Propósito**: Configuración de instalación del paquete
- **Uso**: `pip install -e .` para instalación en modo desarrollo
- **Incluye**: Metadatos, dependencias, entry points

#### `requirements.txt` (10 líneas)
- **Dependencias principales**:
  - PyQt6 >= 6.4.0 (GUI)
  - numpy >= 1.21.0 (Cálculo numérico)
  - scipy >= 1.7.0 (Estadística)
  - matplotlib >= 3.5.0 (Gráficos)
  - pandas >= 1.3.0 (Opcional)

#### Scripts de Inicio

**`run.bat`** (Windows)
- Crea entorno virtual automáticamente
- Instala dependencias si faltan
- Ejecuta la aplicación
- Maneja errores comunes

**`run.sh`** (Linux/Mac)
- Similar a run.bat
- Usa bash en lugar de batch
- Requiere permisos de ejecución: `chmod +x run.sh`

### 📂 Paquete `gui/`

#### `__init__.py` (14 líneas)
- Exporta todas las clases de ventanas
- Facilita imports: `from gui import VentanaPrincipal`

#### `main_window.py` (~800 líneas)
**Clase Principal**: `VentanaPrincipal(QMainWindow)`

**Componentes**:
```python
- encabezado: Header con título y botón de tema
- pestanas: QTabWidget con 3 pestañas
  ├── ventana_generacion: Generación de variables
  ├── ventana_ajuste: Análisis y ajuste
  └── ventana_montecarlo: Simulación Monte Carlo
```

**Funcionalidades**:
- Cambio de tema (claro/oscuro)
- Gestión de scroll en todas las pestañas
- Comunicación entre pestañas mediante señales
- Estilos CSS para ambos temas

**Señales**:
- `tema_cambiado(bool)`: Notifica cambio de tema

#### `random_window.py` (~650 líneas)
**Clase Principal**: `VentanaGeneracionAleatoria(QWidget)`

**Secciones**:
1. **Selección de distribución** (tarjetas)
2. **Configuración** (parámetros, semilla, cantidad)
3. **Resultados** (histograma, estadísticas, tabla)
4. **Acciones** (generar, exportar, siguiente, limpiar)

**Distribuciones soportadas**:
- Binomial (n, p)
- Poisson (λ)
- Exponencial (λ)
- Normal (μ, σ)

**Señales**:
- `datos_generados(list, str, dict)`: Datos listos para análisis

#### `ajuste_window.py` (~850 líneas)
**Clase Principal**: `VentanaAnalisisAjuste(QWidget)`

**Secciones**:
1. **Carga de datos** (previos o archivo)
2. **Configuración** (distribución, parámetros, α, pruebas)
3. **Resultados** (numéricos, frecuencias, Q-Q, comparación)
4. **Acciones** (realizar, exportar, siguiente, limpiar)

**Pruebas implementadas**:
- Chi-cuadrado
- Kolmogorov-Smirnov
- Shapiro-Wilk

**Señales**:
- `analisis_completado(dict)`: Análisis terminado

#### `montecarlo_window.py` (~900 líneas)
**Clase Principal**: `VentanaMonteCarloWindow(QWidget)`

**Secciones**:
1. **Configuración** (función, parámetros, iteraciones)
2. **Visualización** (animación, convergencia, resultados)
3. **Acciones** (iniciar, pausar, reanudar, exportar, limpiar)

**Funciones predefinidas** (8):
- Cuadrática, Seno, Exponencial, Raíz
- Gaussiana, Cúbica, Logaritmo, Coseno

**Características**:
- Animación en tiempo real con QTimer
- Control de velocidad
- Pausar/reanudar
- Cálculo de error

### 📂 Paquete `core/`

#### `__init__.py` (36 líneas)
- Exporta todas las clases de lógica
- Importaciones agrupadas por módulo

#### `generador.py` (~95 líneas)
**Clase Principal**: `GeneradorLCG`

**Algoritmo**: Linear Congruential Generator
```
X(n+1) = (a * X(n) + c) mod m
```

**Parámetros**:
- a = 1664525 (multiplicador)
- c = 1013904223 (incremento)
- m = 2³² (módulo)

**Métodos**:
- `siguiente()`: Genera número en [0, 1)
- `generar_lista(n)`: Genera n números
- `reiniciar(semilla)`: Reinicia con nueva semilla
- `_generar_semilla_automatica()`: Basada en tiempo del sistema

#### `distribuciones.py` (~330 líneas)
**Clases**:

1. **`DistribucionBase`** (abstracta)
   - Interfaz común para todas las distribuciones

2. **`DistribucionBinomial`**
   - Método: Suma de n ensayos de Bernoulli
   - Parámetros: n, p

3. **`DistribucionPoisson`**
   - Método Knuth (λ < 30)
   - Método inversión (λ ≥ 30)
   - Parámetro: λ

4. **`DistribucionExponencial`**
   - Método: Transformación inversa
   - Fórmula: X = -ln(U) / λ
   - Parámetro: λ

5. **`DistribucionNormal`**
   - Método: Box-Muller
   - Genera pares de valores
   - Parámetros: μ, σ

#### `pruebas.py` (~530 líneas)
**Clases**:

1. **`PruebaChiCuadrado`**
   - Cálculo automático de clases (Sturges)
   - Combina clases con E < 5
   - Grados de libertad: k - 1 - #parámetros
   - Genera interpretación automática

2. **`PruebaKolmogorovSmirnov`**
   - Solo para distribuciones continuas
   - Calcula máxima diferencia entre CDFs
   - Valor crítico aproximado
   - P-valor con scipy

3. **`PruebaShapiroWilk`**
   - Específica para normalidad
   - Usa scipy.stats.shapiro
   - Válida para 3 ≤ n ≤ 5000

#### `montecarlo.py` (~270 líneas)
**Clases**:

1. **`SimulacionMonteCarlo`** (base abstracta)
   - Estructura común para simulaciones

2. **`IntegracionMonteCarlo`**
   - Estimación de integrales
   - Método del trapecio con puntos aleatorios
   - Guarda historial para convergencia
   - Limita puntos guardados (memoria)

3. **`FuncionesPredefinidasMonteCarlo`**
   - 8 funciones predefinidas
   - Valores reales de integrales
   - Parsing seguro de expresiones

4. **`CalculadorIntegralReal`**
   - Método de Simpson (comparación)
   - 10,000 subdivisiones por defecto

### 📂 Paquete `utils/`

#### `__init__.py` (20 líneas)
- Exporta clases de utilidades
- Graficadores y gestor de archivos

#### `plotter.py` (~360 líneas)
**Clases base**:

1. **`GraficadorBase(FigureCanvas)`**
   - Clase base con adaptación de tema
   - Colores personalizados según tema
   - Grid configurable

**Graficadores especializados**:

2. **`GraficadorHistograma`**
   - Histograma + curva teórica
   - Densidad sobrepuesta
   - Bins automáticos o manuales

3. **`GraficadorQQ`**
   - Gráfico cuantil-cuantil
   - Línea de referencia y=x
   - Scatter plot

4. **`GraficadorComparacion`**
   - CDF empírica vs teórica
   - Función escalón para empírica
   - Curva suave para teórica

5. **`GraficadorConvergencia`**
   - Evolución de estimación
   - Línea de valor real
   - Para Monte Carlo

#### `file_manager.py` (~280 líneas)
**Clases**:

1. **`GestorArchivos`** (métodos estáticos)
   - `leer_archivo()`: Lectura con configuración
     - Omitir líneas
     - Detectar/usar separador
     - Ignorar no numéricos
   - `escribir_archivo_simple()`: TXT simple
   - `escribir_archivo_csv()`: CSV con metadata
   - `generar_nombre_archivo()`: Con timestamp
   - `validar_datos_numericos()`: Validación
   - `obtener_estadisticas_archivo()`: Info del archivo

2. **`DialogoConfiguracionLectura`**
   - Almacena configuración de lectura
   - Facilita paso entre componentes

### 📂 Carpeta `data/`

#### `.gitkeep` (2 líneas)
- Mantiene la carpeta en el repositorio
- Git ignora carpetas vacías

#### `ejemplo_datos_normal.txt` (100 valores)
- Datos de ejemplo con distribución Normal(0, 1)
- Incluye metadata en comentarios
- Útil para testing

#### `resultados.txt` (generado)
- No incluido en Git
- Se crea al exportar datos
- Cada archivo tiene metadata

## 🔄 Flujo de Datos

### Flujo Principal (Feliz Path)

```
1. Usuario → Generación
   ├── Selecciona distribución
   ├── Configura parámetros
   ├── Genera valores
   └── [datos, tipo, params]
         ↓
2. Automático → Análisis
   ├── Recibe datos previos
   ├── Preselecciona distribución
   ├── Usuario ejecuta pruebas
   └── [resultados, estadísticos]
         ↓
3. Automático → Monte Carlo
   ├── Información disponible
   └── Usuario configura simulación
```

### Flujo Alternativo

```
Usuario → Análisis (directamente)
   ├── Carga archivo externo
   ├── Configura pruebas
   └── Analiza datos
```

## 🎨 Sistema de Temas

### Arquitectura

```
VentanaPrincipal (main_window.py)
   ├── Controla tema global
   ├── Emite señal tema_cambiado
   └── Aplica estilos CSS

Ventanas hijas
   ├── Reciben señal de cambio
   ├── Actualizan graficadores
   └── Redibujan si es necesario

Graficadores (plotter.py)
   ├── Método cambiar_tema()
   ├── Colores adaptativos
   └── Fondo configurable
```

### Paleta de Colores

**Tema Claro**:
```python
fondo_principal: #f5f5f5
fondo_widgets: #ffffff
texto: #2c3e50
bordes: #e0e0e0
acento: #3498db
grid: #e0e0e0
scroll: #bdc3c7
```

**Tema Oscuro**:
```python
fondo_principal: #1e1e1e
fondo_widgets: #2d2d2d
texto: #e0e0e0
bordes: #3d3d3d
acento: #3498db
grid: #3d3d3d
scroll: #5a6c7d
```

## 📊 Dependencias y Relaciones

### Mapa de Imports

```
main.py
   └── gui.main_window

gui.main_window
   ├── gui.random_window
   ├── gui.ajuste_window
   └── gui.montecarlo_window

gui.random_window
   ├── core.generador
   ├── core.distribuciones
   └── utils.plotter

gui.ajuste_window
   ├── core.pruebas
   ├── utils.file_manager
   └── utils.plotter

gui.montecarlo_window
   ├── core.montecarlo
   └── utils.plotter

core.distribuciones
   └── core.generador

core.montecarlo
   └── core.generador

utils.plotter
   └── scipy.stats (para cálculos)
```

## 💾 Gestión de Memoria

### Limitaciones Implementadas

1. **Puntos de Monte Carlo**: Máximo 5,000 puntos guardados
2. **Historial de convergencia**: Muestreo cada 1% de iteraciones
3. **Tabla de datos**: Muestra solo primeros 100 valores

### Optimizaciones

- Generación perezosa cuando es posible
- Limpieza de memoria al cambiar de pestaña
- Reutilización de graficadores

## 🧪 Testing y Calidad

### Verificación Manual

Checklist para cada release:
- [ ] Inicialización sin errores
- [ ] Cada distribución genera correctamente
- [ ] Pruebas estadísticas calculan valores razonables
- [ ] Monte Carlo converge a valores esperados
- [ ] Exportación funciona
- [ ] Cambio de tema sin errores
- [ ] Scroll funciona en todas las pestañas
- [ ] Cross-platform (Windows, Linux, Mac)

### Casos de Prueba

Ver `GUIA_USUARIO.md` sección "Casos de Uso Prácticos"

## 📈 Métricas del Proyecto

- **Total de líneas**: ~4,000
- **Archivos Python**: 15
- **Clases**: 28
- **Funciones/Métodos**: ~150
- **Distribuciones**: 4
- **Pruebas estadísticas**: 3
- **Graficadores**: 5
- **Funciones Monte Carlo**: 8 predefinidas + personalizadas

## 🚀 Roadmap Futuro

Ver `CONTRIBUTING.md` para ideas de mejoras y cómo contribuir.

---

**Última actualización**: Octubre 2025  
**Versión del proyecto**: 1.0.0