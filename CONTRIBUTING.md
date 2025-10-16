# Guía de Contribución

¡Gracias por tu interés en contribuir al Sistema de Simulación! Esta guía te ayudará a comenzar.

## 📋 Tabla de Contenidos

1. [Código de Conducta](#código-de-conducta)
2. [¿Cómo puedo contribuir?](#cómo-puedo-contribuir)
3. [Configuración del Entorno](#configuración-del-entorno)
4. [Estilo de Código](#estilo-de-código)
5. [Proceso de Pull Request](#proceso-de-pull-request)
6. [Reportar Bugs](#reportar-bugs)
7. [Sugerir Mejoras](#sugerir-mejoras)

## Código de Conducta

Este proyecto y todos los participantes están comprometidos a mantener un ambiente respetuoso y acogedor. Se espera que todos:

- Usen lenguaje acogedor e inclusivo
- Respeten diferentes puntos de vista
- Acepten críticas constructivas
- Se enfoquen en lo mejor para la comunidad

## ¿Cómo puedo contribuir?

### Reportar Bugs

Si encuentras un bug, por favor:

1. Verifica que no haya sido reportado anteriormente en Issues
2. Incluye información detallada:
   - Versión de Python
   - Sistema operativo
   - Pasos para reproducir
   - Comportamiento esperado vs observado
   - Capturas de pantalla si es aplicable

### Sugerir Nuevas Funcionalidades

¿Tienes ideas para mejorar la aplicación? Nos encantaría escucharlas:

1. Abre un Issue con la etiqueta `enhancement`
2. Describe claramente la funcionalidad
3. Explica por qué sería útil
4. Si es posible, sugiere cómo implementarla

### Agregar Distribuciones

Para agregar una nueva distribución de probabilidad:

1. **Backend** (`core/distribuciones.py`):
```python
class DistribucionNueva(DistribucionBase):
    """
    Distribución Nueva
    X ~ Nueva(parámetros)
    """
    
    def __init__(self, generador, parametro1, parametro2):
        super().__init__(generador)
        self.parametro1 = parametro1
        self.parametro2 = parametro2
        self._validar_parametros()
        
    def _validar_parametros(self):
        """Valida los parámetros"""
        # Tu código aquí
        
    def _generar_uno(self):
        """Genera un valor"""
        # Tu código aquí
        
    def generar(self, cantidad):
        """Genera múltiples valores"""
        return [self._generar_uno() for _ in range(cantidad)]
```

2. **Frontend** (`gui/random_window.py`):
   - Agregar tarjeta en `crear_seccion_distribuciones()`
   - Agregar método `crear_parametros_nueva()`
   - Actualizar `generar_variables()`

3. **Pruebas**:
   - Agregar soporte en `core/pruebas.py`
   - Actualizar `utils/plotter.py` para curva teórica

### Agregar Problemas Monte Carlo

Para agregar un nuevo tipo de simulación:

1. **Backend** (`core/montecarlo.py`):
```python
class NuevaSimulacion(SimulacionMonteCarlo):
    """Nueva simulación Monte Carlo"""
    
    def __init__(self, parametros, semilla=None):
        super().__init__(semilla)
        self.parametros = parametros
        
    def ejecutar(self, num_iteraciones):
        """Ejecuta la simulación"""
        # Tu código aquí
```

2. **Frontend** (`gui/montecarlo_window.py`):
   - Agregar interfaz de configuración
   - Crear graficador específico si es necesario
   - Implementar animación

## Configuración del Entorno

### 1. Fork y Clone

```bash
# Fork el repositorio en GitHub
# Luego clona tu fork:
git clone https://github.com/tu-usuario/SimulacionApp.git
cd SimulacionApp
```

### 2. Crear Rama

```bash
git checkout -b feature/nueva-funcionalidad
# o
git checkout -b fix/corregir-bug
```

### 3. Configurar Entorno

```bash
# Crear entorno virtual
python -m venv venv

# Activar (Windows)
venv\Scripts\activate

# Activar (Linux/Mac)
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

### 4. Ejecutar y Probar

```bash
python main.py
```

## Estilo de Código

### Nomenclatura

```python
# Variables y funciones: snake_case en español
cantidad_valores = 100
def calcular_estadisticas():
    pass

# Clases: PascalCase en español
class GeneradorAleatorio:
    pass

# Constantes: MAYUSCULAS_CON_GUION
TAMANO_MAXIMO = 2000
```

### Documentación

Usa docstrings en español:

```python
def funcion_ejemplo(parametro1, parametro2):
    """
    Descripción breve de la función
    
    Args:
        parametro1: Descripción del parámetro 1
        parametro2: Descripción del parámetro 2
        
    Returns:
        Descripción del valor de retorno
        
    Raises:
        TipoError: Condiciones de error
    """
    pass
```

### Comentarios

```python
# Comentarios breves en español
resultado = calcular()  # Calcular valor final

# Para explicaciones largas, usa múltiples líneas
# Esta función implementa el algoritmo de...
# basándose en el paper de...
```

### Formato

- **Indentación**: 4 espacios (no tabs)
- **Longitud de línea**: Máximo 100 caracteres
- **Líneas en blanco**: 2 entre clases, 1 entre métodos
- **Imports**: Organizados (standard, third-party, local)

```python
# Standard library
import os
import sys

# Third-party
from PyQt6.QtWidgets import QWidget
import numpy as np

# Local
from core.generador import GeneradorLCG
```

## Proceso de Pull Request

### 1. Antes de Enviar

- [ ] El código sigue el estilo establecido
- [ ] Agregaste docstrings a funciones nuevas
- [ ] Probaste tu código localmente
- [ ] No hay errores ni warnings
- [ ] Actualizaste la documentación si es necesario

### 2. Crear Pull Request

1. Push a tu fork:
```bash
git push origin feature/nueva-funcionalidad
```

2. Ve a GitHub y crea el Pull Request

3. Completa la plantilla:
   - **Descripción**: ¿Qué cambios hiciste?
   - **Motivación**: ¿Por qué son necesarios?
   - **Testing**: ¿Cómo lo probaste?
   - **Screenshots**: Si aplica

### 3. Revisión de Código

- Responde a los comentarios de revisión
- Realiza cambios solicitados
- Push los cambios (se actualizan automáticamente)

### 4. Merge

Una vez aprobado, tu PR será merged al proyecto principal.

## Estructura para Nuevas Features

### Agregar Nueva Prueba Estadística

```
1. core/pruebas.py
   └── class PruebaNueva

2. gui/ajuste_window.py
   ├── Agregar checkbox en crear_seccion_configuracion()
   ├── Actualizar realizar_pruebas()
   └── Mostrar resultados en text_resultados

3. Documentación
   ├── Actualizar README.md
   └── Agregar ejemplos en GUIA_USUARIO.md
```

### Agregar Nueva Visualización

```
1. utils/plotter.py
   └── class GraficadorNuevo(GraficadorBase)

2. Ventana correspondiente (random/ajuste/montecarlo)
   ├── Instanciar graficador
   ├── Agregar tab en visualización
   └── Conectar con cambio de tema

3. Testing
   └── Probar con ambos temas (claro/oscuro)
```

## Reportar Bugs

### Plantilla de Issue

```markdown
**Descripción del Bug**
Descripción clara y concisa del problema.

**Pasos para Reproducir**
1. Ve a '...'
2. Click en '....'
3. Scroll hasta '....'
4. Ver error

**Comportamiento Esperado**
Qué esperabas que sucediera.

**Screenshots**
Si aplica, agrega screenshots.

**Entorno:**
 - OS: [e.g., Windows 10]
 - Python: [e.g., 3.10.5]
 - Versión: [e.g., 1.0.0]

**Información Adicional**
Cualquier otro contexto sobre el problema.
```

### Bugs Críticos

Si encuentras un bug que:
- Causa pérdida de datos
- Bloquea funcionalidad principal
- Tiene implicaciones de seguridad

Por favor etiquétalo como `critical` y notifica inmediatamente.

## Sugerir Mejoras

### Plantilla de Enhancement

```markdown
**¿Tu mejora está relacionada con un problema?**
Descripción clara del problema. Ej: Siempre me frustro cuando [...]

**Solución Propuesta**
Descripción clara de lo que quieres que suceda.

**Alternativas Consideradas**
Otras soluciones que has considerado.

**Contexto Adicional**
Screenshots, mockups, o ejemplos de otras aplicaciones.
```

### Áreas de Mejora Bienvenidas

- 🎨 **UI/UX**: Mejoras en la interfaz
- 📊 **Nuevas Distribuciones**: Agregar más distribuciones
- 🧪 **Más Pruebas**: Nuevas pruebas estadísticas
- 🎲 **Simulaciones**: Nuevos problemas Monte Carlo
- 📚 **Documentación**: Mejoras en guías y ejemplos
- ⚡ **Performance**: Optimizaciones de velocidad
- 🌍 **Internacionalización**: Soporte para otros idiomas
- ♿ **Accesibilidad**: Mejoras para usuarios con discapacidades

## Testing

### Manual Testing

Antes de enviar un PR, verifica:

1. **Funcionalidad Básica**
   - [ ] La aplicación inicia sin errores
   - [ ] Todas las pestañas son accesibles
   - [ ] Cambio de tema funciona
   - [ ] Scroll funciona en todas las pestañas

2. **Módulo de Generación**
   - [ ] Todas las distribuciones generan valores
   - [ ] Histogramas se muestran correctamente
   - [ ] Exportación funciona (TXT y CSV)
   - [ ] Pasar a siguiente pestaña funciona

3. **Módulo de Ajuste**
   - [ ] Carga de datos previos funciona
   - [ ] Carga desde archivo funciona
   - [ ] Todas las pruebas ejecutan sin errores
   - [ ] Gráficos se muestran correctamente
   - [ ] Exportación de resultados funciona

4. **Módulo Monte Carlo**
   - [ ] Funciones predefinidas funcionan
   - [ ] Funciones personalizadas aceptan expresiones válidas
   - [ ] Animación se reproduce sin problemas
   - [ ] Pausar/Reanudar funciona
   - [ ] Gráfico de convergencia se muestra
   - [ ] Exportación funciona

5. **Cross-Platform** (si es posible)
   - [ ] Windows
   - [ ] Linux
   - [ ] macOS

### Unit Tests (Futuro)

Planeamos agregar tests automatizados. Si quieres contribuir:

```python
# tests/test_generador.py
import unittest
from core.generador import GeneradorLCG

class TestGeneradorLCG(unittest.TestCase):
    def test_semilla_manual(self):
        gen = GeneradorLCG(semilla=12345)
        self.assertEqual(gen.obtener_semilla(), 12345)
    
    def test_generar_en_rango(self):
        gen = GeneradorLCG()
        valores = gen.generar_lista(1000)
        self.assertTrue(all(0 <= v < 1 for v in valores))
```

## Versionado

Usamos [Semantic Versioning](https://semver.org/):

- **MAJOR**: Cambios incompatibles con versión anterior
- **MINOR**: Nueva funcionalidad compatible
- **PATCH**: Corrección de bugs

Ejemplo: `1.2.3`
- `1`: Versión major
- `2`: Versión minor
- `3`: Versión patch

## Commits

### Formato de Mensaje

```
<tipo>: <descripción breve>

<descripción detallada opcional>

<referencias opcionales>
```

### Tipos de Commit

- `feat`: Nueva funcionalidad
- `fix`: Corrección de bug
- `docs`: Cambios en documentación
- `style`: Formato, falta punto y coma, etc.
- `refactor`: Refactorización de código
- `perf`: Mejoras de performance
- `test`: Agregar tests
- `chore`: Cambios en build, herramientas, etc.

### Ejemplos

```bash
git commit -m "feat: agregar distribución Gamma"

git commit -m "fix: corregir error en cálculo de Chi-cuadrado cuando hay clases vacías"

git commit -m "docs: actualizar guía de usuario con ejemplos de Monte Carlo"

git commit -m "refactor: simplificar lógica de validación de parámetros"
```

## Comunicación

### Canales

- **Issues**: Para bugs, features, y discusiones técnicas
- **Pull Requests**: Para revisión de código
- **Discussions**: Para preguntas generales y ideas

### Mejores Prácticas

1. **Se claro y conciso**: Ve al grano
2. **Se respetuoso**: Todos aprendemos juntos
3. **Proporciona contexto**: Ayuda a otros a entender
4. **Sigue el template**: Facilita la revisión

## Licencia

Al contribuir, aceptas que tu código será distribuido bajo la misma licencia del proyecto (ver LICENSE).

## Recursos Adicionales

### Documentación Relevante

- [PyQt6 Documentation](https://www.riverbankcomputing.com/static/Docs/PyQt6/)
- [NumPy Documentation](https://numpy.org/doc/)
- [SciPy Documentation](https://docs.scipy.org/doc/scipy/)
- [Matplotlib Documentation](https://matplotlib.org/stable/contents.html)

### Tutoriales Recomendados

- **Simulación Monte Carlo**: [Tutorial Stanford](https://web.stanford.edu/class/cs279/lectures/)
- **Pruebas Estadísticas**: [SciPy Stats Tutorial](https://docs.scipy.org/doc/scipy/tutorial/stats.html)
- **PyQt6 GUI**: [Real Python PyQt Tutorial](https://realpython.com/python-pyqt-gui-calculator/)

### Herramientas Útiles

- **Linter**: `pylint` o `flake8` para verificar estilo
- **Formatter**: `black` para formatear código automáticamente
- **Type Checker**: `mypy` para verificación de tipos

```bash
# Instalar herramientas de desarrollo
pip install pylint black mypy

# Ejecutar linter
pylint gui/ core/ utils/

# Formatear código
black gui/ core/ utils/

# Verificar tipos
mypy gui/ core/ utils/
```

## Reconocimientos

Todos los contribuidores serán reconocidos en el README.md. ¡Tu trabajo es valorado!

### Hall of Fame

- Contribuidores principales
- Bug hunters destacados
- Mejoras significativas de documentación
- Revisores de código activos

## Preguntas Frecuentes

**P: ¿Necesito experiencia previa en simulación?**
R: No necesariamente. Si entiendes Python y PyQt6, puedes contribuir en UI/UX, documentación, o testing.

**P: ¿Puedo trabajar en múltiples issues simultáneamente?**
R: Es mejor enfocarse en uno a la vez para mantener calidad.

**P: Mi PR fue rechazado, ¿qué hago?**
R: Lee los comentarios cuidadosamente, pregunta si algo no está claro, y aplica los cambios solicitados.

**P: ¿Cuánto tarda la revisión de un PR?**
R: Típicamente 3-7 días. PRs pequeños y bien documentados se revisan más rápido.

**P: ¿Puedo contribuir desde mi celular?**
R: Para cambios pequeños en documentación, sí. Para código, es mejor usar una computadora.

---

## ¡Gracias por Contribuir!

Tu tiempo y esfuerzo ayudan a hacer este proyecto mejor para toda la comunidad educativa. ¡Esperamos tu contribución! 🚀

**¿Tienes preguntas?** No dudes en abrir un Issue con la etiqueta `question`.

---

**Última actualización**: Octubre 2025