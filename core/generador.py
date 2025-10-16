"""
Generador de números pseudoaleatorios usando LCG
(Linear Congruential Generator)
"""

import time


class GeneradorLCG:
    """
    Generador de números pseudoaleatorios usando el método
    Linear Congruential Generator (LCG)
    
    Formula: X(n+1) = (a * X(n) + c) mod m
    """
    
    def __init__(self, semilla=None):
        """
        Inicializa el generador LCG
        
        Args:
            semilla: Semilla inicial. Si es None, se genera automáticamente
        """
        # Parámetros del LCG (valores de Numerical Recipes)
        self.a = 1664525          # Multiplicador
        self.c = 1013904223       # Incremento
        self.m = 2**32            # Módulo (2^32)
        
        # Establecer la semilla
        if semilla is None:
            self.semilla = self._generar_semilla_automatica()
        else:
            self.semilla = semilla
            
        self.estado_actual = self.semilla
        
    def _generar_semilla_automatica(self):
        """
        Genera una semilla pseudoaleatoria basada en el tiempo del sistema
        Combina tiempo en nanosegundos con operaciones bit a bit
        
        Returns:
            int: Semilla generada automáticamente
        """
        # Obtener tiempo en nanosegundos
        tiempo_ns = time.time_ns()
        
        # Aplicar operaciones para mezclar los bits
        semilla = tiempo_ns & 0xFFFFFFFF  # Tomar solo 32 bits
        semilla ^= (tiempo_ns >> 32) & 0xFFFFFFFF  # XOR con bits superiores
        semilla = (semilla * 2654435761) & 0xFFFFFFFF  # Multiplicar por número primo
        
        return semilla
    
    def siguiente(self):
        """
        Genera el siguiente número pseudoaleatorio
        
        Returns:
            float: Número aleatorio en el rango [0, 1)
        """
        self.estado_actual = (self.a * self.estado_actual + self.c) % self.m
        return self.estado_actual / self.m
    
    def generar_lista(self, cantidad):
        """
        Genera una lista de números pseudoaleatorios
        
        Args:
            cantidad: Número de valores a generar
            
        Returns:
            list: Lista de números aleatorios en [0, 1)
        """
        return [self.siguiente() for _ in range(cantidad)]
    
    def reiniciar(self, nueva_semilla=None):
        """
        Reinicia el generador con una nueva semilla
        
        Args:
            nueva_semilla: Nueva semilla. Si es None, genera una automáticamente
        """
        if nueva_semilla is None:
            self.semilla = self._generar_semilla_automatica()
        else:
            self.semilla = nueva_semilla
            
        self.estado_actual = self.semilla
    
    def obtener_semilla(self):
        """
        Retorna la semilla actual
        
        Returns:
            int: Semilla utilizada
        """
        return self.semilla