# Guía de Usuario - Sistema de Simulación

## Índice
1. [Introducción](#introducción)
2. [Navegación General](#navegación-general)
3. [Módulo 1: Generación de Variables](#módulo-1-generación-de-variables)
4. [Módulo 2: Análisis y Ajuste](#módulo-2-análisis-y-ajuste)
5. [Módulo 3: Monte Carlo](#módulo-3-monte-carlo)
6. [Tips y Trucos](#tips-y-trucos)
7. [Casos de Uso Prácticos](#casos-de-uso-prácticos)

## Introducción

Este sistema está diseñado para facilitar el aprendizaje y aplicación de métodos de simulación computacional. La interfaz está organizada en tres módulos principales, accesibles a través de pestañas en la parte superior.

### Conceptos Clave

- **Variable Aleatoria**: Valor numérico que sigue una distribución de probabilidad específica
- **Bondad de Ajuste**: Pruebas estadísticas para verificar si datos siguen una distribución teórica
- **Monte Carlo**: Método de simulación que usa números aleatorios para resolver problemas matemáticos

## Navegación General

### Estructura de la Interfaz

```
┌─────────────────────────────────────────────────────┐
│  🌙 Sistema de Simulación              [Tema]      │
├─────────────────────────────────────────────────────┤
│  📊 Generar │ 📈 Análisis │ 🎲 Monte Carlo        │
├─────────────────────────────────────────────────────┤
│                                                     │
│  [Contenido con scroll vertical]                   │
│                                                     │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### Uso del Scroll

- **Rueda del mouse**: Desplázate arriba/abajo
- **Barra lateral**: Arrastra para moverte rápidamente
- **Teclado**: Flechas arriba/abajo, Page Up/Down

### Cambio de Tema

1. Click en el botón de tema (esquina superior derecha)
2. El tema se aplica instantáneamente a toda la aplicación
3. Los gráficos se redibujan automáticamente

## Módulo 1: Generación de Variables

### Paso 1: Seleccionar Distribución

Las distribuciones están organizadas en dos categorías:

**Distribuciones Discretas**
- **Binomial**: Experimentos con dos resultados posibles (éxito/fracaso)
  - Ejemplo: Lanzar una moneda 10 veces
  - Parámetros: n (ensayos), p (probabilidad)
  
- **Poisson**: Eventos raros en intervalo fijo
  - Ejemplo: Llamadas telefónicas por hora
  - Parámetro: λ (tasa promedio)

**Distribuciones Continuas**
- **Exponencial**: Tiempo entre eventos
  - Ejemplo: Tiempo entre llegadas de clientes
  - Parámetro: λ (tasa)
  
- **Normal**: Distribución en forma de campana
  - Ejemplo: Alturas de personas
  - Parámetros: μ (media), σ (desviación estándar)

### Paso 2: Configurar Parámetros

#### Semilla
- **Automática**: Genera semilla única basada en tiempo del sistema
- **Manual**: Permite reproducir exactamente los mismos resultados

```
✓ Usar semilla personalizada
  [12345]
```

#### Cantidad de Valores
- Mínimo: 10
- Máximo: 2000
- Recomendado: 1000 para análisis estadístico

### Paso 3: Generar y Visualizar

Una vez generados los datos, verás tres pestañas:

1. **Histograma**
   - Barras azules: Datos generados
   - Línea roja: Densidad teórica
   - Observa qué tan bien se ajustan

2. **Estadísticas**
   - Media, varianza, desviación estándar
   - Mínimo, máximo
   - Semilla utilizada (para reproducibilidad)

3. **Datos (primeros 100)**
   - Tabla con valores individuales
   - Útil para verificar rangos

### Paso 4: Exportar o Continuar

**Exportar Datos**
- Formato TXT: Simple, un valor por línea
- Formato CSV: Compatible con Excel

**Pasar a Análisis**
- Los datos se transfieren automáticamente
- Cambia a la pestaña "Análisis y Ajuste"

## Módulo 2: Análisis y Ajuste

### Origen de los Datos

Tienes dos opciones:

#### Opción A: Usar datos previos
1. Click en "📊 Usar datos de pestaña anterior"
2. Los datos generados se cargan automáticamente
3. La distribución se preselecciona

#### Opción B: Cargar desde archivo
1. Click en "📁 Cargar desde archivo"
2. Configura opciones de lectura:

```
Líneas a omitir: [2]        ← Saltar encabezados
Separador: [Coma (,)]        ← Cómo están separados
☐ Ignorar valores no numéricos
```

3. Si hay errores, se te preguntará si deseas:
   - ✅ Ignorar valores problemáticos
   - ❌ Cancelar y revisar el archivo

### Configuración de la Prueba

#### 1. Seleccionar Distribución
```
Distribución a probar: [Normal ▼]
```

#### 2. Configurar Parámetros

**Opción Manual**
```
☐ Estimar parámetros automáticamente
  μ (media): [0.00]
  σ (desv. est.): [1.00]
```

**Opción Automática**
```
☑ Estimar parámetros automáticamente
```
⚠️ **Advertencia**: Los resultados pueden ser más sensibles

#### 3. Nivel de Significancia
```
α: [0.050]  ← Típicamente 0.05 (5%)
```

#### 4. Seleccionar Pruebas

```
☑ Chi-cuadrado                    ← Siempre disponible
☑ Kolmogorov-Smirnov             ← Solo continuas
☑ Shapiro-Wilk                   ← Solo para Normal
```

### Interpretación de Resultados

#### Resultados Numéricos

```
=== PRUEBA CHI-CUADRADO ===
Con un nivel de significancia de 0.0500, NO se rechaza la hipótesis nula.
Los datos PARECEN seguir una distribución normal.
(χ² = 12.3456 ≤ χ²crítico = 15.5073)
P-valor = 0.1234
```

**¿Qué significa?**
- **NO se rechaza H0**: Los datos son consistentes con la distribución
- **Se RECHAZA H0**: Los datos NO parecen seguir esa distribución
- **P-valor > α**: No rechazar
- **P-valor < α**: Rechazar

#### Tabla de Frecuencias

Muestra comparación entre lo observado y lo esperado:

| Intervalo | Observada | Esperada |
|-----------|-----------|----------|
| [0, 1)    | 45        | 47.3     |
| [1, 2)    | 52        | 48.9     |

**Objetivo**: Que los valores estén cercanos

#### Gráfico Q-Q

- **Puntos cercanos a la línea roja**: Buen ajuste
- **Puntos alejados**: Mal ajuste
- **Patrón curvo**: Asimetría en los datos

#### Comparación CDF

- **Línea azul**: Distribución empírica (tus datos)
- **Línea roja**: Distribución teórica
- **Cuanto más cerca, mejor el ajuste**

## Módulo 3: Monte Carlo

### Configuración

#### Tipo de Función

**Funciones Predefinidas** (Recomendado para empezar)
```
☑ Usar función predefinida
  Seleccionar: [Cuadrática: x² ▼]
```

Opciones disponibles:
- Cuadrática: x²
- Seno: sin(x)
- Exponencial: e^(-x)
- Raíz cuadrada: √x
- Gaussiana: e^(-x²)
- Cúbica: x³
- Logaritmo: ln(x + 1)
- Coseno: cos(x)

**Funciones Personalizadas** (Avanzado)
```
☐ Usar función predefinida
  Expresión f(x): [x**2 + sin(x)]
  Límite inferior (a): [0]
  Límite superior (b): [3.14]
  Valor máximo f(x): [10]
```

Funciones disponibles en expresiones:
- Operadores: `+`, `-`, `*`, `/`, `**` (potencia)
- Trigonométricas: `sin(x)`, `cos(x)`, `tan(x)`
- Otras: `exp(x)`, `log(x)`, `sqrt(x)`, `abs(x)`
- Constantes: `pi`, `e`

#### Parámetros de Simulación

```
Número de iteraciones: [5000]     ← Más = mejor precisión
Velocidad de animación: [━━━━━○━━━━]  ← Rápido/Lento
☐ Usar semilla personalizada
```

### Durante la Simulación

#### Animación en Tiempo Real

Observarás:
- **Puntos verdes**: Bajo la curva (contribuyen al área)
- **Puntos rojos**: Fuera de la curva (no contribuyen)
- **Información actualizada**: Estimación y error en tiempo real

```
Estimación: 2.345678 | Valor real: 2.333333 | Error: 0.53% | Iteración: 2500/5000
```

#### Controles

- **▶️ Iniciar**: Comienza la simulación
- **⏸️ Pausar**: Detiene temporalmente
- **⏯️ Reanudar**: Continúa desde donde pausó

### Resultados Finales

#### Pestaña Convergencia

Muestra cómo la estimación se acerca al valor real:
- **Eje X**: Número de iteraciones
- **Eje Y**: Estimación del área
- **Línea horizontal roja**: Valor real
- **Objetivo**: Que converja a la línea roja

#### Pestaña Resultados

```
Función: f(x) = x²
Intervalo: [0, 2]
Iteraciones: 5000
Puntos dentro: 3345
Puntos fuera: 1655

Área estimada (Monte Carlo): 2.676000
Valor real de la integral: 2.666667
Error absoluto: 0.009333
Error relativo: 0.35%
```

## Tips y Trucos

### Para Mejores Resultados

1. **Generación de Variables**
   - Usa al menos 1000 valores para análisis confiable
   - Guarda la semilla si necesitas reproducir resultados
   - Verifica las estadísticas antes de continuar

2. **Pruebas de Ajuste**
   - Si estimas parámetros automáticamente, usa más datos (n > 100)
   - Prueba múltiples pruebas para confirmar resultados
   - Revisa siempre el gráfico Q-Q visualmente

3. **Monte Carlo**
   - Más iteraciones = mayor precisión (pero más lento)
   - Para funciones complejas, ajusta el valor máximo manualmente
   - Observa la convergencia: debe estabilizarse

### Atajos de Teclado

- **Scroll**: Flechas arriba/abajo
- **Cambio rápido**: Page Up/Down
- **Cerrar aplicación**: Alt+F4 (Windows) / Cmd+Q (Mac)

### Mejores Prácticas

✅ **HACER**
- Exportar datos importantes antes de limpiar
- Verificar parámetros antes de generar
- Usar semilla manual para reproducibilidad
- Revisar gráficos además de números

❌ **EVITAR**
- Generar muy pocos datos (< 30)
- Ignorar advertencias de errores
- Confiar solo en una prueba de ajuste
- Cerrar sin exportar resultados importantes

## Casos de Uso Prácticos

### Caso 1: Validar Normalidad de Datos Experimentales

**Objetivo**: Tienes datos de un experimento y quieres saber si son normales

1. Carga tus datos en "Análisis y Ajuste"
2. Selecciona distribución "Normal"
3. Activa "Estimar parámetros automáticamente"
4. Ejecuta Shapiro-Wilk (específica para normalidad)
5. Si p-valor > 0.05: Los datos son normales ✓

### Caso 2: Comparar Generadores de Números Aleatorios

**Objetivo**: Verificar que tu generador LCG funciona correctamente

1. Genera 2000 valores con distribución Uniforme
2. Pasa a análisis
3. Prueba con Chi-cuadrado
4. Los resultados NO deben rechazar H0
5. Verifica visualmente el histograma (debe ser plano)

### Caso 3: Estimar Integral Difícil

**Objetivo**: Calcular ∫₀¹ e^(-x²) dx (no tiene solución cerrada simple)

1. Ve a Monte Carlo
2. Función personalizada: `exp(-x**2)`
3. Límites: a=0, b=1
4. Máximo: 1
5. Iteraciones: 10000
6. Resultado ≈ 0.746824

### Caso 4: Simular Proceso de Poisson

**Objetivo**: Modelar llegadas de clientes (promedio 5 por hora)

1. Genera 1000 valores con Poisson(λ=5)
2. Exporta los datos
3. Analiza estadísticas: media ≈ 5
4. Usa para simulaciones de colas

---

## Preguntas Frecuentes

**P: ¿Por qué mis datos no pasan la prueba?**
R: Posibles razones:
- Datos insuficientes (< 30)
- Distribución incorrecta
- Parámetros mal estimados
- Los datos realmente no siguen esa distribución

**P: ¿Cuántas iteraciones necesito en Monte Carlo?**
R: Depende de la precisión deseada:
- 1000: Error ~3%
- 5000: Error ~1%
- 10000+: Error <0.5%

**P: ¿Puedo usar mis propios datos?**
R: Sí, en "Análisis y Ajuste" puedes cargar archivos TXT o CSV

**P: ¿Los resultados son reproducibles?**
R: Sí, si usas semilla manual. Sin semilla, los resultados variarán ligeramente.

---

**¿Necesitas más ayuda?** Revisa el README.md o consulta con tu instructor.