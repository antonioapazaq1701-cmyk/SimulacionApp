"""
Módulo de pruebas de bondad de ajuste
"""

import numpy as np
from scipy import stats
import math


class PruebaChiCuadrado:
    """
    Prueba de bondad de ajuste Chi-cuadrado
    Aplicable a distribuciones discretas y continuas
    """
    
    def __init__(self, datos, tipo_distribucion, parametros, nivel_significancia=0.05):
        """
        Args:
            datos: Lista de valores observados
            tipo_distribucion: Tipo de distribución ('binomial', 'poisson', 'exponencial', 'normal')
            parametros: Diccionario con parámetros de la distribución
            nivel_significancia: Nivel de significancia (alpha)
        """
        self.datos = np.array(datos)
        self.tipo_distribucion = tipo_distribucion
        self.parametros = parametros
        self.alpha = nivel_significancia
        self.n = len(datos)
        
        # Resultados
        self.estadistico = None
        self.p_valor = None
        self.grados_libertad = None
        self.valor_critico = None
        self.frecuencias_observadas = None
        self.frecuencias_esperadas = None
        self.intervalos = None
        self.rechaza_h0 = None
        self.interpretacion = ""
        
    def ejecutar(self):
        """Ejecuta la prueba Chi-cuadrado"""
        try:
            # Determinar número óptimo de clases
            k = self._calcular_numero_clases()
            
            # Crear intervalos y calcular frecuencias
            if self.tipo_distribucion in ['binomial', 'poisson']:
                self._calcular_frecuencias_discretas(k)
            else:
                self._calcular_frecuencias_continuas(k)
            
            # Calcular estadístico Chi-cuadrado
            self._calcular_estadistico()
            
            # Calcular grados de libertad y valor crítico
            self._calcular_grados_libertad()
            
            # Interpretar resultados
            self._interpretar_resultados()
            
            return True
            
        except Exception as e:
            self.interpretacion = f"Error al ejecutar la prueba: {str(e)}"
            return False
    
    def _calcular_numero_clases(self):
        """Calcula el número óptimo de clases usando la regla de Sturges"""
        k = int(1 + 3.322 * math.log10(self.n))
        # Asegurar mínimo de 5 clases para tener suficientes datos
        return max(5, min(k, 20))
    
    def _calcular_frecuencias_discretas(self, k):
        """Calcula frecuencias para distribuciones discretas"""
        # Obtener rango de valores
        min_val = int(min(self.datos))
        max_val = int(max(self.datos))
        
        # Crear intervalos
        valores_posibles = list(range(min_val, max_val + 1))
        
        # Calcular frecuencias observadas
        self.frecuencias_observadas = []
        self.intervalos = []
        
        for valor in valores_posibles:
            freq_obs = np.sum(self.datos == valor)
            if freq_obs > 0:  # Solo incluir valores que aparecen
                self.frecuencias_observadas.append(freq_obs)
                self.intervalos.append(f"{valor}")
        
        # Calcular frecuencias esperadas
        self.frecuencias_esperadas = []
        
        if self.tipo_distribucion == 'binomial':
            n_param = self.parametros['n']
            p = self.parametros['p']
            for valor in valores_posibles:
                if f"{valor}" in self.intervalos:
                    prob = stats.binom.pmf(valor, n_param, p)
                    self.frecuencias_esperadas.append(prob * self.n)
                    
        elif self.tipo_distribucion == 'poisson':
            lambd = self.parametros['lambda']
            for valor in valores_posibles:
                if f"{valor}" in self.intervalos:
                    prob = stats.poisson.pmf(valor, lambd)
                    self.frecuencias_esperadas.append(prob * self.n)
        
        # Combinar clases con frecuencia esperada < 5
        self._combinar_clases_pequenas()
    
    def _calcular_frecuencias_continuas(self, k):
        """Calcula frecuencias para distribuciones continuas"""
        # Crear intervalos
        min_val = min(self.datos)
        max_val = max(self.datos)
        bins = np.linspace(min_val, max_val, k + 1)
        
        # Calcular frecuencias observadas
        self.frecuencias_observadas, _ = np.histogram(self.datos, bins=bins)
        self.frecuencias_observadas = self.frecuencias_observadas.tolist()
        
        # Crear etiquetas de intervalos
        self.intervalos = []
        for i in range(len(bins) - 1):
            self.intervalos.append(f"[{bins[i]:.2f}, {bins[i+1]:.2f})")
        
        # Calcular frecuencias esperadas
        self.frecuencias_esperadas = []
        
        if self.tipo_distribucion == 'exponencial':
            lambd = self.parametros['lambda']
            for i in range(len(bins) - 1):
                prob = stats.expon.cdf(bins[i+1], scale=1/lambd) - stats.expon.cdf(bins[i], scale=1/lambd)
                self.frecuencias_esperadas.append(prob * self.n)
                
        elif self.tipo_distribucion == 'normal':
            mu = self.parametros['mu']
            sigma = self.parametros['sigma']
            for i in range(len(bins) - 1):
                prob = stats.norm.cdf(bins[i+1], loc=mu, scale=sigma) - stats.norm.cdf(bins[i], loc=mu, scale=sigma)
                self.frecuencias_esperadas.append(prob * self.n)
        
        # Combinar clases con frecuencia esperada < 5
        self._combinar_clases_pequenas()
    
    def _combinar_clases_pequenas(self):
        """Combina clases con frecuencia esperada menor a 5"""
        i = 0
        while i < len(self.frecuencias_esperadas):
            if self.frecuencias_esperadas[i] < 5 and len(self.frecuencias_esperadas) > 2:
                if i < len(self.frecuencias_esperadas) - 1:
                    # Combinar con la siguiente clase
                    self.frecuencias_observadas[i] += self.frecuencias_observadas[i + 1]
                    self.frecuencias_esperadas[i] += self.frecuencias_esperadas[i + 1]
                    self.intervalos[i] = f"{self.intervalos[i]} + {self.intervalos[i+1]}"
                    
                    del self.frecuencias_observadas[i + 1]
                    del self.frecuencias_esperadas[i + 1]
                    del self.intervalos[i + 1]
                else:
                    # Combinar con la clase anterior
                    self.frecuencias_observadas[i - 1] += self.frecuencias_observadas[i]
                    self.frecuencias_esperadas[i - 1] += self.frecuencias_esperadas[i]
                    self.intervalos[i - 1] = f"{self.intervalos[i-1]} + {self.intervalos[i]}"
                    
                    del self.frecuencias_observadas[i]
                    del self.frecuencias_esperadas[i]
                    del self.intervalos[i]
                    i -= 1
            i += 1
    
    def _calcular_estadistico(self):
        """Calcula el estadístico Chi-cuadrado"""
        self.estadistico = 0
        for obs, esp in zip(self.frecuencias_observadas, self.frecuencias_esperadas):
            if esp > 0:
                self.estadistico += ((obs - esp) ** 2) / esp
    
    def _calcular_grados_libertad(self):
        """Calcula los grados de libertad"""
        # GL = k - 1 - número de parámetros estimados
        k = len(self.frecuencias_observadas)
        num_parametros = len(self.parametros)
        self.grados_libertad = k - 1 - num_parametros
        
        # Calcular valor crítico y p-valor
        self.valor_critico = stats.chi2.ppf(1 - self.alpha, self.grados_libertad)
        self.p_valor = 1 - stats.chi2.cdf(self.estadistico, self.grados_libertad)
    
    def _interpretar_resultados(self):
        """Genera la interpretación de los resultados"""
        self.rechaza_h0 = self.estadistico > self.valor_critico
        
        if self.rechaza_h0:
            self.interpretacion = (
                f"Con un nivel de significancia de {self.alpha:.4f}, se RECHAZA la hipótesis nula.\n"
                f"Los datos NO parecen seguir una distribución {self.tipo_distribucion}.\n"
                f"(χ² = {self.estadistico:.4f} > χ²crítico = {self.valor_critico:.4f})\n"
                f"P-valor = {self.p_valor:.4f}"
            )
        else:
            self.interpretacion = (
                f"Con un nivel de significancia de {self.alpha:.4f}, NO se rechaza la hipótesis nula.\n"
                f"Los datos PARECEN seguir una distribución {self.tipo_distribucion}.\n"
                f"(χ² = {self.estadistico:.4f} ≤ χ²crítico = {self.valor_critico:.4f})\n"
                f"P-valor = {self.p_valor:.4f}"
            )
    
    def obtener_resultados(self):
        """Retorna un diccionario con todos los resultados"""
        return {
            'estadistico': self.estadistico,
            'p_valor': self.p_valor,
            'grados_libertad': self.grados_libertad,
            'valor_critico': self.valor_critico,
            'rechaza_h0': self.rechaza_h0,
            'interpretacion': self.interpretacion,
            'tabla': {
                'intervalos': self.intervalos,
                'frecuencias_observadas': self.frecuencias_observadas,
                'frecuencias_esperadas': self.frecuencias_esperadas
            }
        }


class PruebaKolmogorovSmirnov:
    """
    Prueba de bondad de ajuste Kolmogorov-Smirnov
    Aplicable solo a distribuciones continuas
    """
    
    def __init__(self, datos, tipo_distribucion, parametros, nivel_significancia=0.05):
        """
        Args:
            datos: Lista de valores observados
            tipo_distribucion: Tipo de distribución ('exponencial', 'normal')
            parametros: Diccionario con parámetros de la distribución
            nivel_significancia: Nivel de significancia (alpha)
        """
        self.datos = np.array(datos)
        self.tipo_distribucion = tipo_distribucion
        self.parametros = parametros
        self.alpha = nivel_significancia
        self.n = len(datos)
        
        # Resultados
        self.estadistico = None
        self.p_valor = None
        self.valor_critico = None
        self.rechaza_h0 = None
        self.interpretacion = ""
        
    def ejecutar(self):
        """Ejecuta la prueba Kolmogorov-Smirnov"""
        try:
            if self.tipo_distribucion not in ['exponencial', 'normal']:
                self.interpretacion = "La prueba K-S solo es aplicable a distribuciones continuas (Exponencial, Normal)"
                return False
            
            # Calcular estadístico K-S
            self._calcular_estadistico()
            
            # Calcular valor crítico
            self._calcular_valor_critico()
            
            # Interpretar resultados
            self._interpretar_resultados()
            
            return True
            
        except Exception as e:
            self.interpretacion = f"Error al ejecutar la prueba: {str(e)}"
            return False
    
    def _calcular_estadistico(self):
        """Calcula el estadístico de Kolmogorov-Smirnov"""
        # Ordenar datos
        datos_ordenados = np.sort(self.datos)
        
        # Calcular CDF empírica
        n = len(datos_ordenados)
        cdf_empirica = np.arange(1, n + 1) / n
        
        # Calcular CDF teórica
        if self.tipo_distribucion == 'exponencial':
            lambd = self.parametros['lambda']
            cdf_teorica = stats.expon.cdf(datos_ordenados, scale=1/lambd)
            
        elif self.tipo_distribucion == 'normal':
            mu = self.parametros['mu']
            sigma = self.parametros['sigma']
            cdf_teorica = stats.norm.cdf(datos_ordenados, loc=mu, scale=sigma)
        
        # Calcular estadístico K-S (máxima diferencia)
        diferencias = np.abs(cdf_empirica - cdf_teorica)
        self.estadistico = np.max(diferencias)
        
        # Calcular p-valor usando scipy
        if self.tipo_distribucion == 'exponencial':
            _, self.p_valor = stats.kstest(self.datos, 'expon', args=(0, 1/self.parametros['lambda']))
        elif self.tipo_distribucion == 'normal':
            _, self.p_valor = stats.kstest(self.datos, 'norm', args=(self.parametros['mu'], self.parametros['sigma']))
    
    def _calcular_valor_critico(self):
        """Calcula el valor crítico de K-S"""
        # Valor crítico aproximado para la prueba K-S
        # D_crítico ≈ c(α) / sqrt(n)
        # Donde c(α) depende del nivel de significancia
        if self.alpha == 0.10:
            c_alpha = 1.22
        elif self.alpha == 0.05:
            c_alpha = 1.36
        elif self.alpha == 0.01:
            c_alpha = 1.63
        else:
            # Aproximación para otros valores de alpha
            c_alpha = math.sqrt(-0.5 * math.log(self.alpha / 2))
        
        self.valor_critico = c_alpha / math.sqrt(self.n)
    
    def _interpretar_resultados(self):
        """Genera la interpretación de los resultados"""
        self.rechaza_h0 = self.estadistico > self.valor_critico
        
        if self.rechaza_h0:
            self.interpretacion = (
                f"Con un nivel de significancia de {self.alpha:.4f}, se RECHAZA la hipótesis nula.\n"
                f"Los datos NO parecen seguir una distribución {self.tipo_distribucion}.\n"
                f"(D = {self.estadistico:.4f} > D_crítico = {self.valor_critico:.4f})\n"
                f"P-valor = {self.p_valor:.4f}"
            )
        else:
            self.interpretacion = (
                f"Con un nivel de significancia de {self.alpha:.4f}, NO se rechaza la hipótesis nula.\n"
                f"Los datos PARECEN seguir una distribución {self.tipo_distribucion}.\n"
                f"(D = {self.estadistico:.4f} ≤ D_crítico = {self.valor_critico:.4f})\n"
                f"P-valor = {self.p_valor:.4f}"
            )
    
    def obtener_resultados(self):
        """Retorna un diccionario con todos los resultados"""
        return {
            'estadistico': self.estadistico,
            'p_valor': self.p_valor,
            'valor_critico': self.valor_critico,
            'rechaza_h0': self.rechaza_h0,
            'interpretacion': self.interpretacion
        }


class PruebaShapiroWilk:
    """
    Prueba de Shapiro-Wilk para normalidad
    Específica para probar si los datos siguen una distribución normal
    """
    
    def __init__(self, datos, nivel_significancia=0.05):
        """
        Args:
            datos: Lista de valores observados
            nivel_significancia: Nivel de significancia (alpha)
        """
        self.datos = np.array(datos)
        self.alpha = nivel_significancia
        self.n = len(datos)
        
        # Resultados
        self.estadistico = None
        self.p_valor = None
        self.rechaza_h0 = None
        self.interpretacion = ""
        
    def ejecutar(self):
        """Ejecuta la prueba Shapiro-Wilk"""
        try:
            # Verificar que haya suficientes datos (mínimo 3, máximo 5000)
            if self.n < 3:
                self.interpretacion = "Se necesitan al menos 3 observaciones para la prueba Shapiro-Wilk"
                return False
            
            if self.n > 5000:
                self.interpretacion = "La prueba Shapiro-Wilk es más confiable con n ≤ 5000. Considere usar K-S."
            
            # Calcular estadístico usando scipy
            self.estadistico, self.p_valor = stats.shapiro(self.datos)
            
            # Interpretar resultados
            self._interpretar_resultados()
            
            return True
            
        except Exception as e:
            self.interpretacion = f"Error al ejecutar la prueba: {str(e)}"
            return False
    
    def _interpretar_resultados(self):
        """Genera la interpretación de los resultados"""
        self.rechaza_h0 = self.p_valor < self.alpha
        
        if self.rechaza_h0:
            self.interpretacion = (
                f"Con un nivel de significancia de {self.alpha:.4f}, se RECHAZA la hipótesis nula.\n"
                f"Los datos NO parecen seguir una distribución normal.\n"
                f"(W = {self.estadistico:.4f}, P-valor = {self.p_valor:.4f})\n"
                f"Nota: Valores de W cercanos a 1 indican normalidad."
            )
        else:
            self.interpretacion = (
                f"Con un nivel de significancia de {self.alpha:.4f}, NO se rechaza la hipótesis nula.\n"
                f"Los datos PARECEN seguir una distribución normal.\n"
                f"(W = {self.estadistico:.4f}, P-valor = {self.p_valor:.4f})\n"
                f"Nota: Valores de W cercanos a 1 indican normalidad."
            )
    
    def obtener_resultados(self):
        """Retorna un diccionario con todos los resultados"""
        return {
            'estadistico': self.estadistico,
            'p_valor': self.p_valor,
            'rechaza_h0': self.rechaza_h0,
            'interpretacion': self.interpretacion
        }