"""
Módulo de simulaciones Monte Carlo
Incluye: Integración, Ruina del Jugador, Estimación de π y Sistema de Colas
"""

import numpy as np
import math
from core.generador import GeneradorLCG


class SimulacionMonteCarlo:
    """Clase base para simulaciones Monte Carlo"""
    
    def __init__(self, semilla=None):
        """
        Args:
            semilla: Semilla para el generador aleatorio
        """
        self.generador = GeneradorLCG(semilla)
        self.historial_estimaciones = []
        self.historial_iteraciones = []
        
    def ejecutar(self, num_iteraciones):
        """
        Ejecuta la simulación
        
        Args:
            num_iteraciones: Número de iteraciones a realizar
        """
        raise NotImplementedError("Debe implementarse en la subclase")
    
    def obtener_historial(self):
        """Retorna el historial de estimaciones"""
        return self.historial_iteraciones, self.historial_estimaciones


# ============================================================================
# 1. INTEGRACIÓN MONTE CARLO (YA EXISTENTE)
# ============================================================================

class IntegracionMonteCarlo(SimulacionMonteCarlo):
    """
    Simulación Monte Carlo para estimar integrales (áreas bajo curvas)
    usando el método del trapecio con puntos aleatorios
    """
    
    def __init__(self, funcion, limite_inferior, limite_superior, 
                 valor_maximo_funcion=None, semilla=None):
        """
        Args:
            funcion: Función a integrar (debe aceptar x y retornar f(x))
            limite_inferior: Límite inferior de integración (a)
            limite_superior: Límite superior de integración (b)
            valor_maximo_funcion: Valor máximo de f(x) en [a,b]
            semilla: Semilla para el generador aleatorio
        """
        super().__init__(semilla)
        self.funcion = funcion
        self.a = limite_inferior
        self.b = limite_superior
        self.valor_max = valor_maximo_funcion
        
        if self.valor_max is None:
            self.valor_max = self._estimar_maximo()
        
        self.puntos_dentro = 0
        self.puntos_fuera = 0
        self.puntos_x_dentro = []
        self.puntos_y_dentro = []
        self.puntos_x_fuera = []
        self.puntos_y_fuera = []
        
    def _estimar_maximo(self):
        """Estima el valor máximo de la función en el intervalo"""
        x_valores = np.linspace(self.a, self.b, 1000)
        y_valores = [self.funcion(x) for x in x_valores]
        return max(y_valores) * 1.1
    
    def ejecutar(self, num_iteraciones, guardar_puntos=True):
        """Ejecuta la simulación Monte Carlo para estimar la integral"""
        self.puntos_dentro = 0
        self.puntos_fuera = 0
        
        if guardar_puntos:
            self.puntos_x_dentro = []
            self.puntos_y_dentro = []
            self.puntos_x_fuera = []
            self.puntos_y_fuera = []
        
        self.historial_estimaciones = []
        self.historial_iteraciones = []
        
        area_rectangulo = (self.b - self.a) * self.valor_max
        
        for i in range(1, num_iteraciones + 1):
            x = self.a + (self.b - self.a) * self.generador.siguiente()
            y = self.valor_max * self.generador.siguiente()
            
            valor_funcion = self.funcion(x)
            
            if y <= valor_funcion:
                self.puntos_dentro += 1
                if guardar_puntos and len(self.puntos_x_dentro) < 5000:
                    self.puntos_x_dentro.append(x)
                    self.puntos_y_dentro.append(y)
            else:
                self.puntos_fuera += 1
                if guardar_puntos and len(self.puntos_x_fuera) < 5000:
                    self.puntos_x_fuera.append(x)
                    self.puntos_y_fuera.append(y)
            
            proporcion = self.puntos_dentro / i
            estimacion = proporcion * area_rectangulo
            
            if i % max(1, num_iteraciones // 100) == 0 or i == num_iteraciones:
                self.historial_iteraciones.append(i)
                self.historial_estimaciones.append(estimacion)
        
        proporcion_final = self.puntos_dentro / num_iteraciones
        area_estimada = proporcion_final * area_rectangulo
        
        return area_estimada
    
    def obtener_puntos(self):
        """Retorna las coordenadas de los puntos generados"""
        return {
            'dentro': {'x': self.puntos_x_dentro, 'y': self.puntos_y_dentro},
            'fuera': {'x': self.puntos_x_fuera, 'y': self.puntos_y_fuera}
        }
    
    def obtener_estadisticas(self, num_iteraciones):
        """Retorna estadísticas de la simulación"""
        proporcion = self.puntos_dentro / num_iteraciones if num_iteraciones > 0 else 0
        area_rectangulo = (self.b - self.a) * self.valor_max
        area_estimada = proporcion * area_rectangulo
        
        return {
            'iteraciones': num_iteraciones,
            'puntos_dentro': self.puntos_dentro,
            'puntos_fuera': self.puntos_fuera,
            'proporcion': proporcion,
            'area_rectangulo': area_rectangulo,
            'area_estimada': area_estimada,
            'semilla_usada': self.generador.obtener_semilla()
        }


# ============================================================================
# 2. RUINA DEL JUGADOR (NUEVO)
# ============================================================================

class RuinaJugador(SimulacionMonteCarlo):
    """
    Simulación de la Ruina del Jugador
    
    Problema: Un jugador empieza con capital inicial y apuesta $1 en cada juego.
    Gana con probabilidad p o pierde con probabilidad (1-p).
    ¿Llegará a la meta antes de arruinarse?
    """
    
    def __init__(self, capital_inicial, meta, probabilidad_ganar, semilla=None):
        """
        Args:
            capital_inicial: Dinero inicial del jugador
            meta: Capital objetivo a alcanzar
            probabilidad_ganar: Probabilidad de ganar cada apuesta (0 < p < 1)
            semilla: Semilla para el generador
        """
        super().__init__(semilla)
        self.capital_inicial = capital_inicial
        self.meta = meta
        self.p = probabilidad_ganar
        
        # Estadísticas
        self.exitos = 0
        self.ruinas = 0
        self.duraciones = []
        self.trayectorias = []  # Lista de listas de capitales
        
    def simular_partida(self):
        """
        Simula UNA partida completa hasta éxito o ruina
        
        Returns:
            tuple: (exito, trayectoria, duracion)
        """
        capital = self.capital_inicial
        trayectoria = [capital]
        
        while 0 < capital < self.meta:
            # Generar número aleatorio [0,1]
            r = self.generador.siguiente()
            
            if r < self.p:
                capital += 1  # Gana
            else:
                capital -= 1  # Pierde
            
            trayectoria.append(capital)
        
        exito = (capital == self.meta)
        duracion = len(trayectoria) - 1
        
        return exito, trayectoria, duracion
    
    def ejecutar(self, num_partidas, guardar_trayectorias=True):
        """
        Ejecuta múltiples partidas
        
        Args:
            num_partidas: Número de simulaciones a realizar
            guardar_trayectorias: Si True, guarda trayectorias para graficar
            
        Returns:
            float: Probabilidad estimada de éxito
        """
        self.exitos = 0
        self.ruinas = 0
        self.duraciones = []
        self.trayectorias = []
        
        self.historial_estimaciones = []
        self.historial_iteraciones = []
        
        for i in range(1, num_partidas + 1):
            exito, trayectoria, duracion = self.simular_partida()
            
            if exito:
                self.exitos += 1
            else:
                self.ruinas += 1
            
            self.duraciones.append(duracion)
            
            # Guardar algunas trayectorias (máximo 100)
            if guardar_trayectorias and len(self.trayectorias) < 100:
                self.trayectorias.append(trayectoria)
            
            # Actualizar historial
            prob_exito_actual = self.exitos / i
            if i % max(1, num_partidas // 100) == 0 or i == num_partidas:
                self.historial_iteraciones.append(i)
                self.historial_estimaciones.append(prob_exito_actual)
        
        prob_exito = self.exitos / num_partidas
        return prob_exito
    
    def probabilidad_teorica(self):
        """
        Calcula la probabilidad teórica de éxito usando la fórmula matemática
        
        P(éxito) = { 1 - (q/p)^i / 1 - (q/p)^N   si p ≠ 0.5
                   { i/N                          si p = 0.5
        
        donde i = capital inicial, N = meta, q = 1-p
        """
        if abs(self.p - 0.5) < 1e-10:  # p ≈ 0.5
            return self.capital_inicial / self.meta
        else:
            q = 1 - self.p
            ratio = q / self.p
            numerador = 1 - ratio ** self.capital_inicial
            denominador = 1 - ratio ** self.meta
            return numerador / denominador if abs(denominador) > 1e-10 else 0
    
    def obtener_estadisticas(self, num_partidas):
        """Retorna estadísticas completas"""
        prob_exito = self.exitos / num_partidas if num_partidas > 0 else 0
        prob_teorica = self.probabilidad_teorica()
        duracion_promedio = np.mean(self.duraciones) if self.duraciones else 0
        
        return {
            'partidas': num_partidas,
            'exitos': self.exitos,
            'ruinas': self.ruinas,
            'prob_exito': prob_exito,
            'prob_teorica': prob_teorica,
            'error': abs(prob_exito - prob_teorica),
            'duracion_promedio': duracion_promedio,
            'duracion_min': min(self.duraciones) if self.duraciones else 0,
            'duracion_max': max(self.duraciones) if self.duraciones else 0,
            'semilla_usada': self.generador.obtener_semilla()
        }


# ============================================================================
# 3. ESTIMACIÓN DE π (NUEVO)
# ============================================================================

class EstimacionPi(SimulacionMonteCarlo):
    """
    Estimación de π usando Monte Carlo
    
    Método: Lanzar puntos aleatorios en un cuadrado [-1,1]×[-1,1]
    y contar cuántos caen dentro del círculo inscrito de radio 1.
    
    π ≈ 4 × (puntos_dentro_circulo / total_puntos)
    """
    
    def __init__(self, semilla=None):
        super().__init__(semilla)
        self.puntos_dentro = 0
        self.puntos_fuera = 0
        self.puntos_x_dentro = []
        self.puntos_y_dentro = []
        self.puntos_x_fuera = []
        self.puntos_y_fuera = []
        
    def ejecutar(self, num_iteraciones, guardar_puntos=True):
        """
        Ejecuta la simulación para estimar π
        
        Returns:
            float: Estimación de π
        """
        self.puntos_dentro = 0
        self.puntos_fuera = 0
        
        if guardar_puntos:
            self.puntos_x_dentro = []
            self.puntos_y_dentro = []
            self.puntos_x_fuera = []
            self.puntos_y_fuera = []
        
        self.historial_estimaciones = []
        self.historial_iteraciones = []
        
        for i in range(1, num_iteraciones + 1):
            # Generar punto en [-1, 1] × [-1, 1]
            x = 2 * self.generador.siguiente() - 1
            y = 2 * self.generador.siguiente() - 1
            
            # Calcular distancia al origen
            distancia_cuadrada = x**2 + y**2
            
            if distancia_cuadrada <= 1:
                self.puntos_dentro += 1
                if guardar_puntos and len(self.puntos_x_dentro) < 5000:
                    self.puntos_x_dentro.append(x)
                    self.puntos_y_dentro.append(y)
            else:
                self.puntos_fuera += 1
                if guardar_puntos and len(self.puntos_x_fuera) < 5000:
                    self.puntos_x_fuera.append(x)
                    self.puntos_y_fuera.append(y)
            
            # Estimar π
            pi_estimado = 4 * self.puntos_dentro / i
            
            if i % max(1, num_iteraciones // 100) == 0 or i == num_iteraciones:
                self.historial_iteraciones.append(i)
                self.historial_estimaciones.append(pi_estimado)
        
        pi_final = 4 * self.puntos_dentro / num_iteraciones
        return pi_final
    
    def obtener_puntos(self):
        """Retorna coordenadas de puntos"""
        return {
            'dentro': {'x': self.puntos_x_dentro, 'y': self.puntos_y_dentro},
            'fuera': {'x': self.puntos_x_fuera, 'y': self.puntos_y_fuera}
        }
    
    def obtener_estadisticas(self, num_iteraciones):
        """Retorna estadísticas"""
        pi_estimado = 4 * self.puntos_dentro / num_iteraciones if num_iteraciones > 0 else 0
        pi_real = np.pi
        error_abs = abs(pi_estimado - pi_real)
        error_rel = (error_abs / pi_real) * 100
        
        return {
            'iteraciones': num_iteraciones,
            'puntos_dentro': self.puntos_dentro,
            'puntos_fuera': self.puntos_fuera,
            'pi_estimado': pi_estimado,
            'pi_real': pi_real,
            'error_absoluto': error_abs,
            'error_relativo': error_rel,
            'semilla_usada': self.generador.obtener_semilla()
        }


# ============================================================================
# 4. SISTEMA DE COLAS M/M/1 (NUEVO)
# ============================================================================

class SistemaColas(SimulacionMonteCarlo):
    """
    Simulación de un sistema de colas M/M/1
    
    M/M/1 significa:
    - M: Llegadas siguen distribución exponencial (Markoviana)
    - M: Tiempos de servicio exponenciales
    - 1: Un solo servidor
    
    Aplicación: Bancos, call centers, servidores web, etc.
    """
    
    def __init__(self, tasa_llegada, tasa_servicio, semilla=None):
        """
        Args:
            tasa_llegada (λ): Clientes por unidad de tiempo
            tasa_servicio (μ): Clientes atendidos por unidad de tiempo
            semilla: Semilla para el generador
        """
        super().__init__(semilla)
        self.lambda_llegada = tasa_llegada
        self.mu_servicio = tasa_servicio
        
        # Factor de utilización del sistema
        self.rho = tasa_llegada / tasa_servicio
        
        # Estadísticas
        self.clientes_atendidos = 0
        self.tiempos_espera = []
        self.longitudes_cola = []
        self.historial_tiempos = []
        self.historial_longitud = []
        
    def generar_exponencial(self, tasa):
        """
        Genera un tiempo aleatorio con distribución exponencial
        
        T ~ Exp(λ) => T = -ln(U)/λ donde U ~ Uniform(0,1)
        """
        u = self.generador.siguiente()
        # Evitar ln(0)
        if u < 1e-10:
            u = 1e-10
        return -np.log(u) / tasa
    
    def ejecutar(self, tiempo_simulacion):
        """
        Simula el sistema de colas durante un tiempo dado
        
        Args:
            tiempo_simulacion: Tiempo total a simular
            
        Returns:
            dict: Estadísticas del sistema
        """
        # Inicializar
        tiempo_actual = 0
        tiempo_proximo_llegada = self.generar_exponencial(self.lambda_llegada)
        tiempo_proximo_salida = float('inf')  # Sin clientes al inicio
        
        cola = []  # Lista de tiempos de llegada de clientes en cola
        servidor_ocupado = False
        
        self.clientes_atendidos = 0
        self.tiempos_espera = []
        self.longitudes_cola = []
        self.historial_tiempos = []
        self.historial_longitud = []
        
        eventos_procesados = 0
        
        while tiempo_actual < tiempo_simulacion:
            # Determinar próximo evento
            if tiempo_proximo_llegada < tiempo_proximo_salida:
                # Evento: LLEGADA
                tiempo_actual = tiempo_proximo_llegada
                
                if not servidor_ocupado:
                    # Servidor libre, atender inmediatamente
                    servidor_ocupado = True
                    tiempo_servicio = self.generar_exponencial(self.mu_servicio)
                    tiempo_proximo_salida = tiempo_actual + tiempo_servicio
                    self.tiempos_espera.append(0)  # No esperó
                else:
                    # Servidor ocupado, agregar a cola
                    cola.append(tiempo_actual)
                
                # Programar próxima llegada
                tiempo_proximo_llegada = tiempo_actual + self.generar_exponencial(self.lambda_llegada)
                
            else:
                # Evento: SALIDA
                tiempo_actual = tiempo_proximo_salida
                self.clientes_atendidos += 1
                
                if len(cola) > 0:
                    # Atender próximo cliente en cola
                    tiempo_llegada_cliente = cola.pop(0)
                    tiempo_espera = tiempo_actual - tiempo_llegada_cliente
                    self.tiempos_espera.append(tiempo_espera)
                    
                    tiempo_servicio = self.generar_exponencial(self.mu_servicio)
                    tiempo_proximo_salida = tiempo_actual + tiempo_servicio
                else:
                    # Cola vacía, servidor queda libre
                    servidor_ocupado = False
                    tiempo_proximo_salida = float('inf')
            
            # Registrar estado del sistema
            eventos_procesados += 1
            if eventos_procesados % max(1, int(tiempo_simulacion * self.lambda_llegada / 100)) == 0:
                self.longitudes_cola.append(len(cola))
                self.historial_tiempos.append(tiempo_actual)
                self.historial_longitud.append(len(cola))
        
        return self.obtener_estadisticas()
    
    def obtener_estadisticas(self):
        """Calcula estadísticas teóricas y empíricas"""
        # Estadísticas empíricas
        tiempo_espera_promedio = np.mean(self.tiempos_espera) if self.tiempos_espera else 0
        longitud_cola_promedio = np.mean(self.longitudes_cola) if self.longitudes_cola else 0
        
        # Estadísticas teóricas (fórmulas M/M/1)
        if self.rho < 1:  # Sistema estable
            # Fórmulas de Pollaczek-Khinchine
            L_teorico = self.rho / (1 - self.rho)  # Clientes en sistema
            Lq_teorico = self.rho**2 / (1 - self.rho)  # Clientes en cola
            W_teorico = 1 / (self.mu_servicio - self.lambda_llegada)  # Tiempo en sistema
            Wq_teorico = self.rho / (self.mu_servicio - self.lambda_llegada)  # Tiempo en cola
        else:
            L_teorico = Lq_teorico = W_teorico = Wq_teorico = float('inf')
        
        return {
            'clientes_atendidos': self.clientes_atendidos,
            'tasa_llegada': self.lambda_llegada,
            'tasa_servicio': self.mu_servicio,
            'utilizacion': self.rho,
            'estable': self.rho < 1,
            'tiempo_espera_promedio': tiempo_espera_promedio,
            'tiempo_espera_teorico': Wq_teorico if self.rho < 1 else float('inf'),
            'longitud_cola_promedio': longitud_cola_promedio,
            'longitud_cola_teorica': Lq_teorico if self.rho < 1 else float('inf'),
            'clientes_en_sistema_teorico': L_teorico if self.rho < 1 else float('inf'),
            'semilla_usada': self.generador.obtener_semilla()
        }


# ============================================================================
# FUNCIONES PREDEFINIDAS (YA EXISTENTE)
# ============================================================================

class FuncionesPredefinidasMonteCarlo:
    """Funciones predefinidas para integración Monte Carlo"""
    
    @staticmethod
    def obtener_funcion(nombre):
        funciones = {
            'cuadratica': (lambda x: x**2, 0, 2, 4, 8/3, "f(x) = x²"),
            'seno': (lambda x: np.sin(x), 0, np.pi, 1, 2, "f(x) = sin(x)"),
            'exponencial': (lambda x: np.exp(-x), 0, 2, 1, 1 - np.exp(-2), "f(x) = e^(-x)"),
            'raiz': (lambda x: np.sqrt(x), 0, 4, 2, 16/3, "f(x) = √x"),
            'gaussiana': (lambda x: np.exp(-x**2), -2, 2, 1, np.sqrt(np.pi) * (math.erf(2) - math.erf(-2)), "f(x) = e^(-x²)"),
            'cubica': (lambda x: x**3, 0, 2, 8, 4, "f(x) = x³"),
            'logaritmo': (lambda x: np.log(x + 1), 0, 3, 1.5, 3*np.log(4) - 3, "f(x) = ln(x + 1)"),
            'coseno': (lambda x: np.cos(x), 0, np.pi/2, 1, 1, "f(x) = cos(x)")
        }
        
        if nombre not in funciones:
            raise ValueError(f"Función '{nombre}' no encontrada")
        
        return funciones[nombre]
    
    @staticmethod
    def obtener_lista_funciones():
        return [
            ('cuadratica', 'Cuadrática: x²'),
            ('seno', 'Seno: sin(x)'),
            ('exponencial', 'Exponencial: e^(-x)'),
            ('raiz', 'Raíz cuadrada: √x'),
            ('gaussiana', 'Gaussiana: e^(-x²)'),
            ('cubica', 'Cúbica: x³'),
            ('logaritmo', 'Logaritmo: ln(x + 1)'),
            ('coseno', 'Coseno: cos(x)')
        ]
    
    @staticmethod
    def crear_funcion_personalizada(expresion):
        try:
            namespace = {
                'x': 0, 'sin': np.sin, 'cos': np.cos, 'tan': np.tan,
                'exp': np.exp, 'log': np.log, 'sqrt': np.sqrt,
                'abs': abs, 'pi': np.pi, 'e': np.e
            }
            
            eval(expresion, {"__builtins__": {}}, namespace)
            
            def funcion_personalizada(x):
                namespace['x'] = x
                return eval(expresion, {"__builtins__": {}}, namespace)
            
            return funcion_personalizada
            
        except Exception as e:
            raise ValueError(f"Expresión inválida: {str(e)}")


class CalculadorIntegralReal:
    """Utilidad para calcular integrales reales"""
    
    @staticmethod
    def simpson(funcion, a, b, n=10000):
        if n % 2 == 1:
            n += 1
        
        h = (b - a) / n
        x = np.linspace(a, b, n + 1)
        y = [funcion(xi) for xi in x]
        
        integral = y[0] + y[-1]
        
        for i in range(1, n, 2):
            integral += 4 * y[i]
        
        for i in range(2, n-1, 2):
            integral += 2 * y[i]
        
        integral *= h / 3
        
        return integral