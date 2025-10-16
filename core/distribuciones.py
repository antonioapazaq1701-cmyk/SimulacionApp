"""
Implementación de distribuciones de probabilidad
usando el generador LCG personalizado
"""

import math
from core.generador import GeneradorLCG


class DistribucionBase:
    """Clase base para todas las distribuciones"""
    
    def __init__(self, generador):
        """
        Args:
            generador: Instancia de GeneradorLCG
        """
        self.generador = generador
        
    def generar(self, cantidad):
        """
        Genera una lista de valores de la distribución
        
        Args:
            cantidad: Número de valores a generar
            
        Returns:
            list: Lista de valores generados
        """
        raise NotImplementedError("Debe implementarse en la subclase")


class DistribucionBinomial(DistribucionBase):
    """
    Distribución Binomial usando método de aceptación-rechazo
    X ~ Binomial(n, p)
    """
    
    def __init__(self, generador, n, p):
        """
        Args:
            generador: Instancia de GeneradorLCG
            n: Número de ensayos (entero positivo)
            p: Probabilidad de éxito (0 <= p <= 1)
        """
        super().__init__(generador)
        self.n = n
        self.p = p
        self._validar_parametros()
        
    def _validar_parametros(self):
        """Valida que los parámetros sean correctos"""
        if self.n <= 0:
            raise ValueError("n debe ser mayor que 0")
        if not 0 <= self.p <= 1:
            raise ValueError("p debe estar entre 0 y 1")
    
    def _generar_uno(self):
        """
        Genera un valor de la distribución binomial
        Método: Suma de n ensayos de Bernoulli
        
        Returns:
            int: Número de éxitos
        """
        exitos = 0
        for _ in range(self.n):
            if self.generador.siguiente() < self.p:
                exitos += 1
        return exitos
    
    def generar(self, cantidad):
        """
        Genera múltiples valores de la distribución binomial
        
        Args:
            cantidad: Número de valores a generar
            
        Returns:
            list: Lista de valores binomiales
        """
        return [self._generar_uno() for _ in range(cantidad)]


class DistribucionPoisson(DistribucionBase):
    """
    Distribución de Poisson usando método de Knuth y método de inversión
    X ~ Poisson(λ)
    """
    
    def __init__(self, generador, lambd):
        """
        Args:
            generador: Instancia de GeneradorLCG
            lambd: Tasa de ocurrencia (λ > 0)
        """
        super().__init__(generador)
        self.lambd = lambd
        self._validar_parametros()
        
    def _validar_parametros(self):
        """Valida que los parámetros sean correctos"""
        if self.lambd <= 0:
            raise ValueError("λ (lambda) debe ser mayor que 0")
    
    def _generar_knuth(self):
        """
        Método de Knuth para generar valores Poisson
        Eficiente para λ pequeña
        
        Returns:
            int: Valor de la distribución Poisson
        """
        L = math.exp(-self.lambd)
        k = 0
        p = 1.0
        
        while p > L:
            k += 1
            p *= self.generador.siguiente()
            
        return k - 1
    
    def _generar_inversion(self):
        """
        Método de inversión para generar valores Poisson
        Eficiente para λ grande
        
        Returns:
            int: Valor de la distribución Poisson
        """
        u = self.generador.siguiente()
        k = 0
        p = math.exp(-self.lambd)
        F = p
        
        while u > F:
            k += 1
            p *= self.lambd / k
            F += p
            
        return k
    
    def _generar_uno(self):
        """
        Selecciona el método apropiado según el valor de λ
        
        Returns:
            int: Valor de la distribución Poisson
        """
        # Usar Knuth para λ < 30, inversión para λ >= 30
        if self.lambd < 30:
            return self._generar_knuth()
        else:
            return self._generar_inversion()
    
    def generar(self, cantidad):
        """
        Genera múltiples valores de la distribución Poisson
        
        Args:
            cantidad: Número de valores a generar
            
        Returns:
            list: Lista de valores de Poisson
        """
        return [self._generar_uno() for _ in range(cantidad)]


class DistribucionExponencial(DistribucionBase):
    """
    Distribución Exponencial usando transformación inversa
    X ~ Exponencial(λ)
    """
    
    def __init__(self, generador, lambd):
        """
        Args:
            generador: Instancia de GeneradorLCG
            lambd: Tasa (λ > 0)
        """
        super().__init__(generador)
        self.lambd = lambd
        self._validar_parametros()
        
    def _validar_parametros(self):
        """Valida que los parámetros sean correctos"""
        if self.lambd <= 0:
            raise ValueError("λ (lambda) debe ser mayor que 0")
    
    def _generar_uno(self):
        """
        Genera un valor de la distribución exponencial
        Método: Transformación inversa X = -ln(U) / λ
        
        Returns:
            float: Valor de la distribución exponencial
        """
        u = self.generador.siguiente()
        # Evitar log(0)
        while u == 0:
            u = self.generador.siguiente()
        return -math.log(u) / self.lambd
    
    def generar(self, cantidad):
        """
        Genera múltiples valores de la distribución exponencial
        
        Args:
            cantidad: Número de valores a generar
            
        Returns:
            list: Lista de valores exponenciales
        """
        return [self._generar_uno() for _ in range(cantidad)]


class DistribucionNormal(DistribucionBase):
    """
    Distribución Normal usando el método Box-Muller
    X ~ Normal(μ, σ²)
    """
    
    def __init__(self, generador, mu, sigma):
        """
        Args:
            generador: Instancia de GeneradorLCG
            mu: Media (μ)
            sigma: Desviación estándar (σ > 0)
        """
        super().__init__(generador)
        self.mu = mu
        self.sigma = sigma
        self._validar_parametros()
        self._valor_extra = None  # Para almacenar el segundo valor de Box-Muller
        
    def _validar_parametros(self):
        """Valida que los parámetros sean correctos"""
        if self.sigma <= 0:
            raise ValueError("σ (sigma) debe ser mayor que 0")
    
    def _generar_par_box_muller(self):
        """
        Método Box-Muller para generar dos valores normales estándar
        
        Returns:
            tuple: Par de valores N(0,1)
        """
        u1 = self.generador.siguiente()
        u2 = self.generador.siguiente()
        
        # Evitar log(0)
        while u1 == 0:
            u1 = self.generador.siguiente()
        
        # Transformación Box-Muller
        z0 = math.sqrt(-2.0 * math.log(u1)) * math.cos(2.0 * math.pi * u2)
        z1 = math.sqrt(-2.0 * math.log(u1)) * math.sin(2.0 * math.pi * u2)
        
        return z0, z1
    
    def _generar_uno(self):
        """
        Genera un valor de la distribución normal
        
        Returns:
            float: Valor de la distribución normal
        """
        # Si tenemos un valor extra guardado, usarlo
        if self._valor_extra is not None:
            z = self._valor_extra
            self._valor_extra = None
        else:
            # Generar par de valores y guardar uno
            z0, z1 = self._generar_par_box_muller()
            z = z0
            self._valor_extra = z1
        
        # Transformar a N(μ, σ²)
        return self.mu + self.sigma * z
    
    def generar(self, cantidad):
        """
        Genera múltiples valores de la distribución normal
        
        Args:
            cantidad: Número de valores a generar
            
        Returns:
            list: Lista de valores normales
        """
        valores = []
        for _ in range(cantidad):
            valores.append(self._generar_uno())
        return valores