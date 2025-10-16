"""
Módulo para crear gráficos y visualizaciones
"""

import matplotlib
matplotlib.use('Qt5Agg')
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats


class GraficadorBase(FigureCanvas):
    """Clase base para todos los gráficos"""
    
    def __init__(self, parent=None, ancho=8, alto=6, dpi=100, modo_oscuro=False):
        """
        Args:
            parent: Widget padre
            ancho: Ancho de la figura en pulgadas
            alto: Alto de la figura en pulgadas
            dpi: Resolución en puntos por pulgada
            modo_oscuro: True para tema oscuro, False para claro
        """
        self.figura = Figure(figsize=(ancho, alto), dpi=dpi)
        super().__init__(self.figura)
        self.setParent(parent)
        
        self.modo_oscuro = modo_oscuro
        self.aplicar_estilo()
        
    def aplicar_estilo(self):
        """Aplica el estilo según el tema"""
        if self.modo_oscuro:
            self.figura.patch.set_facecolor('#2d2d2d')
            self.color_texto = '#e0e0e0'
            self.color_grid = '#3d3d3d'
            self.color_ejes = '#e0e0e0'
        else:
            self.figura.patch.set_facecolor('#ffffff')
            self.color_texto = '#2c3e50'
            self.color_grid = '#e0e0e0'
            self.color_ejes = '#2c3e50'
            
    def cambiar_tema(self, modo_oscuro):
        """Cambia el tema del gráfico"""
        self.modo_oscuro = modo_oscuro
        self.aplicar_estilo()
        

class GraficadorHistograma(GraficadorBase):
    """Gráfico de histograma con curva de densidad teórica"""
    
    def __init__(self, parent=None, modo_oscuro=False):
        super().__init__(parent, ancho=10, alto=6, modo_oscuro=modo_oscuro)
        
    def graficar(self, datos, tipo_distribucion, parametros, bins='auto', titulo="Histograma"):
        """
        Crea un histograma con curva de densidad teórica
        
        Args:
            datos: Lista de valores a graficar
            tipo_distribucion: Tipo de distribución ('binomial', 'poisson', 'exponencial', 'normal')
            parametros: Diccionario con parámetros de la distribución
            bins: Número de bins o 'auto' para automático
            titulo: Título del gráfico
        """
        self.figura.clear()
        ax = self.figura.add_subplot(111)
        
        # Configurar fondo
        if self.modo_oscuro:
            ax.set_facecolor('#2d2d2d')
        else:
            ax.set_facecolor('#ffffff')
        
        # Crear histograma
        n, bins_edges, patches = ax.hist(datos, bins=bins, density=True, 
                                         alpha=0.7, color='#3498db', 
                                         edgecolor='black', linewidth=0.5,
                                         label='Datos generados')
        
        # Agregar curva de densidad teórica
        x_teorico = np.linspace(min(datos), max(datos), 1000)
        y_teorico = self._calcular_densidad_teorica(x_teorico, tipo_distribucion, parametros)
        
        if y_teorico is not None:
            ax.plot(x_teorico, y_teorico, 'r-', linewidth=2, 
                   label='Densidad teórica', color='#e74c3c')
        
        # Configuración del gráfico
        ax.set_xlabel('Valor', color=self.color_texto, fontsize=11)
        ax.set_ylabel('Densidad', color=self.color_texto, fontsize=11)
        ax.set_title(titulo, color=self.color_texto, fontsize=13, fontweight='bold', pad=15)
        ax.legend(facecolor=self.figura.patch.get_facecolor(), 
                 edgecolor=self.color_grid, labelcolor=self.color_texto)
        
        # Configurar grid
        ax.grid(True, alpha=0.3, color=self.color_grid, linestyle='--', linewidth=0.5)
        
        # Configurar colores de ejes y ticks
        ax.spines['bottom'].set_color(self.color_ejes)
        ax.spines['left'].set_color(self.color_ejes)
        ax.spines['top'].set_color(self.color_ejes)
        ax.spines['right'].set_color(self.color_ejes)
        ax.tick_params(colors=self.color_texto)
        
        self.figura.tight_layout()
        self.draw()
        
    def _calcular_densidad_teorica(self, x, tipo_distribucion, parametros):
        """Calcula la densidad teórica según la distribución"""
        try:
            if tipo_distribucion == 'binomial':
                n = parametros['n']
                p = parametros['p']
                # Para distribuciones discretas, usar probabilidad de masa
                x_discrete = np.arange(0, n + 1)
                y = stats.binom.pmf(x_discrete, n, p)
                # Interpolar para mostrar curva suave
                return np.interp(x, x_discrete, y)
                
            elif tipo_distribucion == 'poisson':
                lambd = parametros['lambda']
                # Similar a binomial, usar PMF
                x_discrete = np.arange(0, int(max(x)) + 1)
                y = stats.poisson.pmf(x_discrete, lambd)
                return np.interp(x, x_discrete, y)
                
            elif tipo_distribucion == 'exponencial':
                lambd = parametros['lambda']
                return stats.expon.pdf(x, scale=1/lambd)
                
            elif tipo_distribucion == 'normal':
                mu = parametros['mu']
                sigma = parametros['sigma']
                return stats.norm.pdf(x, loc=mu, scale=sigma)
                
        except Exception as e:
            print(f"Error al calcular densidad teórica: {e}")
            return None


class GraficadorQQ(GraficadorBase):
    """Gráfico Q-Q para comparar distribuciones"""
    
    def __init__(self, parent=None, modo_oscuro=False):
        super().__init__(parent, ancho=8, alto=8, modo_oscuro=modo_oscuro)
        
    def graficar(self, datos, tipo_distribucion, parametros, titulo="Gráfico Q-Q"):
        """
        Crea un gráfico Q-Q
        
        Args:
            datos: Lista de valores observados
            tipo_distribucion: Tipo de distribución teórica
            parametros: Parámetros de la distribución
            titulo: Título del gráfico
        """
        self.figura.clear()
        ax = self.figura.add_subplot(111)
        
        # Configurar fondo
        if self.modo_oscuro:
            ax.set_facecolor('#2d2d2d')
        else:
            ax.set_facecolor('#ffffff')
        
        # Calcular cuantiles
        datos_ordenados = np.sort(datos)
        n = len(datos_ordenados)
        cuantiles_teoricos = self._calcular_cuantiles_teoricos(n, tipo_distribucion, parametros)
        
        if cuantiles_teoricos is not None:
            # Graficar puntos
            ax.scatter(cuantiles_teoricos, datos_ordenados, 
                      alpha=0.6, s=30, color='#3498db', label='Datos observados')
            
            # Línea de referencia (y=x)
            min_val = min(min(cuantiles_teoricos), min(datos_ordenados))
            max_val = max(max(cuantiles_teoricos), max(datos_ordenados))
            ax.plot([min_val, max_val], [min_val, max_val], 
                   linestyle='--', linewidth=2, label='Línea ideal', color='#e74c3c')
        
        # Configuración del gráfico
        ax.set_xlabel('Cuantiles teóricos', color=self.color_texto, fontsize=11)
        ax.set_ylabel('Cuantiles observados', color=self.color_texto, fontsize=11)
        ax.set_title(titulo, color=self.color_texto, fontsize=13, fontweight='bold', pad=15)
        ax.legend(facecolor=self.figura.patch.get_facecolor(), 
                 edgecolor=self.color_grid, labelcolor=self.color_texto)
        
        # Configurar grid
        ax.grid(True, alpha=0.3, color=self.color_grid, linestyle='--', linewidth=0.5)
        
        # Configurar colores de ejes
        ax.spines['bottom'].set_color(self.color_ejes)
        ax.spines['left'].set_color(self.color_ejes)
        ax.spines['top'].set_color(self.color_ejes)
        ax.spines['right'].set_color(self.color_ejes)
        ax.tick_params(colors=self.color_texto)
        
        self.figura.tight_layout()
        self.draw()
        
    def _calcular_cuantiles_teoricos(self, n, tipo_distribucion, parametros):
        """Calcula los cuantiles teóricos de la distribución"""
        try:
            # Probabilidades uniformes
            p = (np.arange(1, n + 1) - 0.5) / n
            
            if tipo_distribucion == 'binomial':
                n_param = parametros['n']
                p_param = parametros['p']
                return stats.binom.ppf(p, n_param, p_param)
                
            elif tipo_distribucion == 'poisson':
                lambd = parametros['lambda']
                return stats.poisson.ppf(p, lambd)
                
            elif tipo_distribucion == 'exponencial':
                lambd = parametros['lambda']
                return stats.expon.ppf(p, scale=1/lambd)
                
            elif tipo_distribucion == 'normal':
                mu = parametros['mu']
                sigma = parametros['sigma']
                return stats.norm.ppf(p, loc=mu, scale=sigma)
                
        except Exception as e:
            print(f"Error al calcular cuantiles teóricos: {e}")
            return None


class GraficadorComparacion(GraficadorBase):
    """Gráfico de comparación entre distribución empírica y teórica"""
    
    def __init__(self, parent=None, modo_oscuro=False):
        super().__init__(parent, ancho=10, alto=6, modo_oscuro=modo_oscuro)
        
    def graficar(self, datos, tipo_distribucion, parametros, titulo="Comparación de Distribuciones"):
        """
        Crea un gráfico comparando la distribución empírica con la teórica
        
        Args:
            datos: Lista de valores observados
            tipo_distribucion: Tipo de distribución teórica
            parametros: Parámetros de la distribución
            titulo: Título del gráfico
        """
        self.figura.clear()
        ax = self.figura.add_subplot(111)
        
        # Configurar fondo
        if self.modo_oscuro:
            ax.set_facecolor('#2d2d2d')
        else:
            ax.set_facecolor('#ffffff')
        
        # Calcular ECDF (Función de Distribución Empírica)
        datos_ordenados = np.sort(datos)
        n = len(datos_ordenados)
        ecdf = np.arange(1, n + 1) / n
        
        # Graficar ECDF
        ax.step(datos_ordenados, ecdf, where='post', 
               linewidth=2, label='Distribución empírica', color='#3498db')
        
        # Calcular y graficar CDF teórica
        x_teorico = np.linspace(min(datos), max(datos), 1000)
        cdf_teorica = self._calcular_cdf_teorica(x_teorico, tipo_distribucion, parametros)
        
        if cdf_teorica is not None:
            ax.plot(x_teorico, cdf_teorica, linewidth=2, 
                   label='Distribución teórica', color='#e74c3c')
        
        # Configuración del gráfico
        ax.set_xlabel('Valor', color=self.color_texto, fontsize=11)
        ax.set_ylabel('Probabilidad acumulada', color=self.color_texto, fontsize=11)
        ax.set_title(titulo, color=self.color_texto, fontsize=13, fontweight='bold', pad=15)
        ax.legend(facecolor=self.figura.patch.get_facecolor(), 
                 edgecolor=self.color_grid, labelcolor=self.color_texto)
        
        # Configurar grid
        ax.grid(True, alpha=0.3, color=self.color_grid, linestyle='--', linewidth=0.5)
        
        # Configurar colores de ejes
        ax.spines['bottom'].set_color(self.color_ejes)
        ax.spines['left'].set_color(self.color_ejes)
        ax.spines['top'].set_color(self.color_ejes)
        ax.spines['right'].set_color(self.color_ejes)
        ax.tick_params(colors=self.color_texto)
        
        self.figura.tight_layout()
        self.draw()
        
    def _calcular_cdf_teorica(self, x, tipo_distribucion, parametros):
        """Calcula la CDF teórica según la distribución"""
        try:
            if tipo_distribucion == 'binomial':
                n = parametros['n']
                p = parametros['p']
                return stats.binom.cdf(x, n, p)
                
            elif tipo_distribucion == 'poisson':
                lambd = parametros['lambda']
                return stats.poisson.cdf(x, lambd)
                
            elif tipo_distribucion == 'exponencial':
                lambd = parametros['lambda']
                return stats.expon.cdf(x, scale=1/lambd)
                
            elif tipo_distribucion == 'normal':
                mu = parametros['mu']
                sigma = parametros['sigma']
                return stats.norm.cdf(x, loc=mu, scale=sigma)
                
        except Exception as e:
            print(f"Error al calcular CDF teórica: {e}")
            return None


class GraficadorConvergencia(GraficadorBase):
    """Gráfico de convergencia para simulaciones Monte Carlo"""
    
    def __init__(self, parent=None, modo_oscuro=False):
        super().__init__(parent, ancho=10, alto=6, modo_oscuro=modo_oscuro)
        
    def graficar(self, iteraciones, estimaciones, valor_real=None, titulo="Convergencia de la Simulación"):
        """
        Crea un gráfico de convergencia
        
        Args:
            iteraciones: Lista de números de iteración
            estimaciones: Lista de estimaciones en cada iteración
            valor_real: Valor real (opcional) para mostrar como referencia
            titulo: Título del gráfico
        """
        self.figura.clear()
        ax = self.figura.add_subplot(111)
        
        # Configurar fondo
        if self.modo_oscuro:
            ax.set_facecolor('#2d2d2d')
        else:
            ax.set_facecolor('#ffffff')
        
        # Graficar convergencia
        ax.plot(iteraciones, estimaciones, linewidth=2, 
               color='#3498db', label='Estimación')
        
        # Si hay valor real, graficarlo
        if valor_real is not None:
            ax.axhline(y=valor_real, color='#e74c3c', linestyle='--', 
                      linewidth=2, label=f'Valor real: {valor_real:.4f}')
        
        # Configuración del gráfico
        ax.set_xlabel('Número de iteraciones', color=self.color_texto, fontsize=11)
        ax.set_ylabel('Estimación', color=self.color_texto, fontsize=11)
        ax.set_title(titulo, color=self.color_texto, fontsize=13, fontweight='bold', pad=15)
        ax.legend(facecolor=self.figura.patch.get_facecolor(), 
                 edgecolor=self.color_grid, labelcolor=self.color_texto)
        
        # Configurar grid
        ax.grid(True, alpha=0.3, color=self.color_grid, linestyle='--', linewidth=0.5)
        
        # Configurar colores de ejes
        ax.spines['bottom'].set_color(self.color_ejes)
        ax.spines['left'].set_color(self.color_ejes)
        ax.spines['top'].set_color(self.color_ejes)
        ax.spines['right'].set_color(self.color_ejes)
        ax.tick_params(colors=self.color_texto)
        
        self.figura.tight_layout()
        self.draw()