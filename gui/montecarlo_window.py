"""
Módulo de simulación Monte Carlo - Interfaz Gráfica
Incluye: Integración, Ruina del Jugador, Estimación de π y Sistema de Colas
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QLineEdit, QFrame, QTableWidget, 
                             QTableWidgetItem, QFileDialog, QMessageBox, 
                             QTabWidget, QSpinBox, QDoubleSpinBox, QGridLayout,
                             QComboBox, QCheckBox, QTextEdit, QGroupBox, QSlider,
                             QScrollArea, QRadioButton, QButtonGroup)
from PyQt6.QtCore import Qt, pyqtSignal, QTimer
from PyQt6.QtGui import QFont
import traceback
import numpy as np

from core.montecarlo import (IntegracionMonteCarlo, FuncionesPredefinidasMonteCarlo,
                              CalculadorIntegralReal, RuinaJugador, EstimacionPi,
                              SistemaColas)
from utils.plotter import GraficadorConvergencia
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


class GraficadorMonteCarloAnimado(FigureCanvas):
    """Gráfico animado para visualizar simulaciones Monte Carlo"""
    
    def __init__(self, parent=None, modo_oscuro=False):
        self.figura = Figure(figsize=(10, 6), dpi=100)
        super().__init__(self.figura)
        self.setParent(parent)
        
        self.modo_oscuro = modo_oscuro
        self.ax = None
        self.aplicar_estilo()
        
    def aplicar_estilo(self):
        """Aplica el estilo según el tema"""
        if self.modo_oscuro:
            self.figura.patch.set_facecolor('#2d2d2d')
            self.color_texto = '#e0e0e0'
            self.color_grid = '#3d3d3d'
            self.color_ejes = '#e0e0e0'
            self.color_fondo = '#2d2d2d'
        else:
            self.figura.patch.set_facecolor('#ffffff')
            self.color_texto = '#2c3e50'
            self.color_grid = '#e0e0e0'
            self.color_ejes = '#2c3e50'
            self.color_fondo = '#ffffff'
    
    def inicializar_grafico(self, funcion, a, b, valor_max, descripcion):
        """Inicializa el gráfico para INTEGRACIÓN"""
        self.figura.clear()
        self.ax = self.figura.add_subplot(111)
        self.ax.set_facecolor(self.color_fondo)
        
        x_curva = np.linspace(a, b, 500)
        y_curva = [funcion(x) for x in x_curva]
        self.ax.plot(x_curva, y_curva, 'b-', linewidth=2.5, label=descripcion, zorder=5)
        
        self.ax.plot([a, b, b, a, a], [0, 0, valor_max, valor_max, 0], 
                    'k--', linewidth=1.5, alpha=0.5, label='Rectángulo contenedor')
        
        self.ax.set_xlim(a - 0.1*(b-a), b + 0.1*(b-a))
        self.ax.set_ylim(-0.1*valor_max, valor_max * 1.1)
        self.ax.set_xlabel('x', color=self.color_texto, fontsize=11)
        self.ax.set_ylabel('f(x)', color=self.color_texto, fontsize=11)
        self.ax.set_title('Simulación Monte Carlo - Integración Numérica', 
                         color=self.color_texto, fontsize=13, fontweight='bold', pad=15)
        self.ax.legend(facecolor=self.figura.patch.get_facecolor(), 
                      edgecolor=self.color_grid, labelcolor=self.color_texto)
        self.ax.grid(True, alpha=0.3, color=self.color_grid, linestyle='--', linewidth=0.5)
        
        self.ax.spines['bottom'].set_color(self.color_ejes)
        self.ax.spines['left'].set_color(self.color_ejes)
        self.ax.spines['top'].set_color(self.color_ejes)
        self.ax.spines['right'].set_color(self.color_ejes)
        self.ax.tick_params(colors=self.color_texto)
        
        self.figura.tight_layout()
        self.draw()
    
    def inicializar_grafico_pi(self):
        """Inicializa el gráfico para ESTIMACIÓN DE π"""
        self.figura.clear()
        self.ax = self.figura.add_subplot(111)
        self.ax.set_facecolor(self.color_fondo)
        
        # Dibujar círculo unitario
        theta = np.linspace(0, 2*np.pi, 100)
        x_circ = np.cos(theta)
        y_circ = np.sin(theta)
        self.ax.plot(x_circ, y_circ, 'b-', linewidth=2.5, label='Círculo unitario', zorder=5)
        
        # Dibujar cuadrado contenedor
        self.ax.plot([-1, 1, 1, -1, -1], [-1, -1, 1, 1, -1], 
                    'k--', linewidth=1.5, alpha=0.5, label='Cuadrado contenedor')
        
        self.ax.set_xlim(-1.2, 1.2)
        self.ax.set_ylim(-1.2, 1.2)
        self.ax.set_aspect('equal')
        self.ax.set_xlabel('x', color=self.color_texto, fontsize=11)
        self.ax.set_ylabel('y', color=self.color_texto, fontsize=11)
        self.ax.set_title('Estimación de π usando Monte Carlo', 
                         color=self.color_texto, fontsize=13, fontweight='bold', pad=15)
        self.ax.legend(facecolor=self.figura.patch.get_facecolor(), 
                      edgecolor=self.color_grid, labelcolor=self.color_texto)
        self.ax.grid(True, alpha=0.3, color=self.color_grid, linestyle='--', linewidth=0.5)
        
        self.ax.spines['bottom'].set_color(self.color_ejes)
        self.ax.spines['left'].set_color(self.color_ejes)
        self.ax.spines['top'].set_color(self.color_ejes)
        self.ax.spines['right'].set_color(self.color_ejes)
        self.ax.tick_params(colors=self.color_texto)
        
        self.figura.tight_layout()
        self.draw()
    
    def inicializar_grafico_ruina(self, capital_inicial, meta):
        """Inicializa el gráfico para RUINA DEL JUGADOR"""
        self.figura.clear()
        self.ax = self.figura.add_subplot(111)
        self.ax.set_facecolor(self.color_fondo)
        
        # Líneas de referencia
        self.ax.axhline(y=capital_inicial, color='yellow', linestyle='--', 
                       linewidth=2, alpha=0.7, label=f'Inicio: ${capital_inicial}')
        self.ax.axhline(y=meta, color='green', linestyle='--', 
                       linewidth=2, alpha=0.7, label=f'Meta: ${meta}')
        self.ax.axhline(y=0, color='red', linestyle='--', 
                       linewidth=2, alpha=0.7, label='Ruina: $0')
        
        self.ax.set_xlabel('Apuestas', color=self.color_texto, fontsize=11)
        self.ax.set_ylabel('Capital ($)', color=self.color_texto, fontsize=11)
        self.ax.set_title('Ruina del Jugador - Trayectorias de Capital', 
                         color=self.color_texto, fontsize=13, fontweight='bold', pad=15)
        self.ax.legend(facecolor=self.figura.patch.get_facecolor(), 
                      edgecolor=self.color_grid, labelcolor=self.color_texto)
        self.ax.grid(True, alpha=0.3, color=self.color_grid, linestyle='--', linewidth=0.5)
        
        self.ax.spines['bottom'].set_color(self.color_ejes)
        self.ax.spines['left'].set_color(self.color_ejes)
        self.ax.spines['top'].set_color(self.color_ejes)
        self.ax.spines['right'].set_color(self.color_ejes)
        self.ax.tick_params(colors=self.color_texto)
        
        self.figura.tight_layout()
        self.draw()
    
    def inicializar_grafico_colas(self):
        """Inicializa el gráfico para SISTEMA DE COLAS"""
        self.figura.clear()
        self.ax = self.figura.add_subplot(111)
        self.ax.set_facecolor(self.color_fondo)
        
        self.ax.set_xlabel('Tiempo', color=self.color_texto, fontsize=11)
        self.ax.set_ylabel('Clientes en cola', color=self.color_texto, fontsize=11)
        self.ax.set_title('Sistema de Colas M/M/1 - Longitud de Cola vs Tiempo', 
                         color=self.color_texto, fontsize=13, fontweight='bold', pad=15)
        self.ax.grid(True, alpha=0.3, color=self.color_grid, linestyle='--', linewidth=0.5)
        
        self.ax.spines['bottom'].set_color(self.color_ejes)
        self.ax.spines['left'].set_color(self.color_ejes)
        self.ax.spines['top'].set_color(self.color_ejes)
        self.ax.spines['right'].set_color(self.color_ejes)
        self.ax.tick_params(colors=self.color_texto)
        
        self.figura.tight_layout()
        self.draw()
    
    def actualizar_puntos(self, puntos_dentro, puntos_fuera):
        """Actualiza los puntos en el gráfico (INTEGRACIÓN y π)"""
        while len(self.ax.collections) > 0:
            self.ax.collections[0].remove()
        
        if puntos_fuera['x']:
            self.ax.scatter(puntos_fuera['x'], puntos_fuera['y'], 
                          c='red', s=1, alpha=0.3, zorder=3)
        
        if puntos_dentro['x']:
            self.ax.scatter(puntos_dentro['x'], puntos_dentro['y'], 
                          c='green', s=1, alpha=0.3, zorder=4)
        
        self.draw()
    
    def actualizar_trayectorias_ruina(self, trayectorias):
        """Actualiza las trayectorias para RUINA DEL JUGADOR"""
        # Limpiar líneas anteriores (mantener solo líneas de referencia)
        while len(self.ax.lines) > 3:
            self.ax.lines[-1].remove()
        
        # Dibujar trayectorias
        for trayectoria in trayectorias[-20:]:  # Solo últimas 20
            apuestas = list(range(len(trayectoria)))
            self.ax.plot(apuestas, trayectoria, alpha=0.3, linewidth=0.8, color='blue')
        
        self.draw()
    
    def actualizar_grafico_colas(self, tiempos, longitudes):
        """Actualiza el gráfico para SISTEMA DE COLAS"""
        # Limpiar líneas anteriores
        while len(self.ax.lines) > 0:
            self.ax.lines[0].remove()
        
        if tiempos and longitudes:
            self.ax.plot(tiempos, longitudes, 'b-', linewidth=1.5, alpha=0.7)
            self.ax.fill_between(tiempos, 0, longitudes, alpha=0.3, color='blue')
        
        self.draw()
    
    def cambiar_tema(self, modo_oscuro):
        """Cambia el tema del gráfico"""
        self.modo_oscuro = modo_oscuro
        self.aplicar_estilo()


class VentanaMonteCarloWindow(QWidget):
    """Ventana para simulaciones Monte Carlo"""
    
    def __init__(self):
        super().__init__()
        self.simulacion = None
        self.tipo_problema = "integracion"  # integracion, ruina, pi, colas
        
        # Parámetros de integración
        self.funcion_actual = None
        self.a = 0
        self.b = 1
        self.valor_max = 1
        self.valor_real = None
        self.descripcion_funcion = ""
        
        # Parámetros de ruina del jugador
        self.capital_inicial = 50
        self.meta = 100
        self.prob_ganar = 0.48
        
        # Parámetros de colas
        self.tasa_llegada = 0.8
        self.tasa_servicio = 1.0
        self.tiempo_simulacion = 100
        
        self.modo_oscuro = False
        
        # Timer para animación
        self.timer_animacion = QTimer()
        self.timer_animacion.timeout.connect(self.paso_animacion)
        self.iteracion_actual = 0
        self.total_iteraciones = 0
        
        self.inicializar_interfaz()
        
    def inicializar_interfaz(self):
        """Inicializa la interfaz de usuario"""
        layout_principal = QVBoxLayout(self)
        layout_principal.setContentsMargins(0, 0, 0, 0)
        
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        
        contenedor_scroll = QWidget()
        layout_contenido = QVBoxLayout(contenedor_scroll)
        layout_contenido.setSpacing(20)
        layout_contenido.setContentsMargins(20, 20, 20, 20)
        
        # Título
        titulo = QLabel("Simulación Monte Carlo - Problemas Aplicados")
        titulo.setObjectName("tituloSeccion")
        layout_contenido.addWidget(titulo)
        
        # NUEVO: Selector de tipo de problema
        layout_contenido.addWidget(self.crear_selector_problema())
        
        # Sección de configuración (dinámica según problema)
        self.contenedor_config = QFrame()
        self.contenedor_config.setObjectName("contenedorConfiguracion")
        self.layout_config = QVBoxLayout(self.contenedor_config)
        layout_contenido.addWidget(self.contenedor_config)
        
        # Sección de visualización
        layout_contenido.addWidget(self.crear_seccion_visualizacion())
        
        # Botones de acción
        layout_contenido.addWidget(self.crear_botones_accion())
        
        layout_contenido.addStretch()
        
        scroll_area.setWidget(contenedor_scroll)
        layout_principal.addWidget(scroll_area)
        
        # Cargar configuración inicial
        self.cambiar_tipo_problema()
        
    def crear_selector_problema(self):
        """Crea el selector de tipo de problema"""
        contenedor = QGroupBox("Tipo de Simulación Monte Carlo")
        contenedor.setObjectName("grupoSelector")
        layout = QHBoxLayout()
        
        self.grupo_radio = QButtonGroup()
        
        self.radio_integracion = QRadioButton("📊 Integración Numérica")
        self.radio_integracion.setChecked(True)
        self.radio_integracion.toggled.connect(lambda: self.cambiar_tipo_problema() if self.radio_integracion.isChecked() else None)
        self.grupo_radio.addButton(self.radio_integracion, 0)
        layout.addWidget(self.radio_integracion)
        
        self.radio_ruina = QRadioButton("🎰 Ruina del Jugador")
        self.radio_ruina.toggled.connect(lambda: self.cambiar_tipo_problema() if self.radio_ruina.isChecked() else None)
        self.grupo_radio.addButton(self.radio_ruina, 1)
        layout.addWidget(self.radio_ruina)
        
        self.radio_pi = QRadioButton("🥧 Estimación de π")
        self.radio_pi.toggled.connect(lambda: self.cambiar_tipo_problema() if self.radio_pi.isChecked() else None)
        self.grupo_radio.addButton(self.radio_pi, 2)
        layout.addWidget(self.radio_pi)
        
        self.radio_colas = QRadioButton("🏦 Sistema de Colas")
        self.radio_colas.toggled.connect(lambda: self.cambiar_tipo_problema() if self.radio_colas.isChecked() else None)
        self.grupo_radio.addButton(self.radio_colas, 3)
        layout.addWidget(self.radio_colas)
        
        contenedor.setLayout(layout)
        return contenedor
    
    def cambiar_tipo_problema(self):
        """Cambia el tipo de problema y actualiza la interfaz"""
        # Determinar tipo de problema
        if self.radio_integracion.isChecked():
            self.tipo_problema = "integracion"
        elif self.radio_ruina.isChecked():
            self.tipo_problema = "ruina"
        elif self.radio_pi.isChecked():
            self.tipo_problema = "pi"
        elif self.radio_colas.isChecked():
            self.tipo_problema = "colas"
        
        # Limpiar configuración anterior
        while self.layout_config.count():
            item = self.layout_config.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        
        # Cargar nueva configuración
        if self.tipo_problema == "integracion":
            self.layout_config.addWidget(self.crear_config_integracion())
        elif self.tipo_problema == "ruina":
            self.layout_config.addWidget(self.crear_config_ruina())
        elif self.tipo_problema == "pi":
            self.layout_config.addWidget(self.crear_config_pi())
        elif self.tipo_problema == "colas":
            self.layout_config.addWidget(self.crear_config_colas())
        
        # Limpiar simulación anterior
        self.limpiar_simulacion()
    
    def crear_config_integracion(self):
        """Configuración para INTEGRACIÓN"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        label_titulo = QLabel("Configuración de Integración Numérica")
        label_titulo.setObjectName("subtituloSeccion")
        layout.addWidget(label_titulo)
        
        # Teoría
        texto_teoria = QTextEdit()
        texto_teoria.setReadOnly(True)
        texto_teoria.setMaximumHeight(120)
        texto_teoria.setText(
            "TEORÍA:\n"
            "El método Monte Carlo estima ∫ₐᵇ f(x)dx lanzando puntos aleatorios en un\n"
            "rectángulo que contiene la curva. Si N₁ puntos caen bajo f(x) de N total:\n\n"
            "Área ≈ (N₁/N) × Área_rectángulo\n\n"
            "APLICACIÓN: Cálculo de probabilidades, física, finanzas, ingeniería."
        )
        layout.addWidget(texto_teoria)
        
        # Selección de función
        grupo_funcion = QGroupBox("Función a Integrar")
        layout_funcion = QVBoxLayout()
        
        layout_selector = QHBoxLayout()
        self.radio_predefinida = QCheckBox("Usar función predefinida")
        self.radio_predefinida.setChecked(True)
        self.radio_predefinida.toggled.connect(self.toggle_tipo_funcion)
        layout_selector.addWidget(self.radio_predefinida)
        layout_funcion.addLayout(layout_selector)
        
        # Funciones predefinidas
        self.contenedor_predefinidas = QFrame()
        layout_pred = QHBoxLayout(self.contenedor_predefinidas)
        layout_pred.addWidget(QLabel("Seleccionar:"))
        
        self.combo_funciones = QComboBox()
        for clave, nombre in FuncionesPredefinidasMonteCarlo.obtener_lista_funciones():
            self.combo_funciones.addItem(nombre, clave)
        self.combo_funciones.currentIndexChanged.connect(self.cambiar_funcion_predefinida)
        layout_pred.addWidget(self.combo_funciones)
        layout_funcion.addWidget(self.contenedor_predefinidas)
        
        # Función personalizada
        self.contenedor_personalizada = QFrame()
        layout_pers = QGridLayout(self.contenedor_personalizada)
        
        layout_pers.addWidget(QLabel("Expresión f(x):"), 0, 0)
        self.input_expresion = QLineEdit()
        self.input_expresion.setPlaceholderText("Ejemplo: x**2 + sin(x)")
        layout_pers.addWidget(self.input_expresion, 0, 1)
        
        layout_pers.addWidget(QLabel("Límite inferior (a):"), 1, 0)
        self.spin_a = QDoubleSpinBox()
        self.spin_a.setMinimum(-100)
        self.spin_a.setMaximum(100)
        self.spin_a.setValue(0)
        layout_pers.addWidget(self.spin_a, 1, 1)
        
        layout_pers.addWidget(QLabel("Límite superior (b):"), 2, 0)
        self.spin_b = QDoubleSpinBox()
        self.spin_b.setMinimum(-100)
        self.spin_b.setMaximum(100)
        self.spin_b.setValue(2)
        layout_pers.addWidget(self.spin_b, 2, 1)
        
        layout_pers.addWidget(QLabel("Valor máximo f(x):"), 3, 0)
        self.spin_max = QDoubleSpinBox()
        self.spin_max.setMinimum(0.01)
        self.spin_max.setMaximum(1000)
        self.spin_max.setValue(4)
        layout_pers.addWidget(self.spin_max, 3, 1)
        
        self.contenedor_personalizada.setEnabled(False)
        layout_funcion.addWidget(self.contenedor_personalizada)
        
        grupo_funcion.setLayout(layout_funcion)
        layout.addWidget(grupo_funcion)
        
        # Parámetros de simulación
        layout.addWidget(self.crear_parametros_simulacion())
        
        # Cargar función predefinida inicial
        self.cambiar_funcion_predefinida(0)
        
        return widget
    
    def crear_config_ruina(self):
        """Configuración para RUINA DEL JUGADOR"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        label_titulo = QLabel("Configuración de Ruina del Jugador")
        label_titulo.setObjectName("subtituloSeccion")
        layout.addWidget(label_titulo)
        
        # Teoría
        texto_teoria = QTextEdit()
        texto_teoria.setReadOnly(True)
        texto_teoria.setMaximumHeight(140)
        texto_teoria.setText(
            "TEORÍA:\n"
            "Un jugador inicia con capital C y apuesta $1 en cada juego.\n"
            "Gana con probabilidad p o pierde con probabilidad (1-p).\n"
            "El juego termina cuando alcanza la meta M o se arruina ($0).\n\n"
            "P(éxito teórico) = [1-(q/p)^C] / [1-(q/p)^M]  si p≠0.5\n"
            "                 = C/M                         si p=0.5\n\n"
            "APLICACIÓN: Apuestas, finanzas personales, gestión de riesgos."
        )
        layout.addWidget(texto_teoria)
        
        # Parámetros
        grupo_params = QGroupBox("Parámetros del Problema")
        layout_params = QGridLayout()
        
        layout_params.addWidget(QLabel("Capital inicial ($):"), 0, 0)
        self.spin_capital = QSpinBox()
        self.spin_capital.setMinimum(1)
        self.spin_capital.setMaximum(1000)
        self.spin_capital.setValue(50)
        layout_params.addWidget(self.spin_capital, 0, 1)
        
        layout_params.addWidget(QLabel("Meta a alcanzar ($):"), 1, 0)
        self.spin_meta = QSpinBox()
        self.spin_meta.setMinimum(2)
        self.spin_meta.setMaximum(2000)
        self.spin_meta.setValue(100)
        layout_params.addWidget(self.spin_meta, 1, 1)
        
        layout_params.addWidget(QLabel("Probabilidad de ganar:"), 2, 0)
        self.spin_prob_ganar = QDoubleSpinBox()
        self.spin_prob_ganar.setMinimum(0.01)
        self.spin_prob_ganar.setMaximum(0.99)
        self.spin_prob_ganar.setSingleStep(0.01)
        self.spin_prob_ganar.setValue(0.48)
        self.spin_prob_ganar.setDecimals(3)
        layout_params.addWidget(self.spin_prob_ganar, 2, 1)
        
        grupo_params.setLayout(layout_params)
        layout.addWidget(grupo_params)
        
        # Parámetros de simulación
        layout.addWidget(self.crear_parametros_simulacion(label="Número de partidas:"))
        
        return widget
    
    def crear_config_pi(self):
        """Configuración para ESTIMACIÓN DE π"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        label_titulo = QLabel("Configuración de Estimación de π")
        label_titulo.setObjectName("subtituloSeccion")
        layout.addWidget(label_titulo)
        
        # Teoría
        texto_teoria = QTextEdit()
        texto_teoria.setReadOnly(True)
        texto_teoria.setMaximumHeight(120)
        texto_teoria.setText(
            "TEORÍA:\n"
            "Se lanzan puntos aleatorios en un cuadrado [-1,1]×[-1,1].\n"
            "Se cuenta cuántos caen dentro del círculo inscrito de radio 1.\n\n"
            "π ≈ 4 × (puntos_dentro / total_puntos)\n\n"
            "APLICACIÓN: Benchmark histórico de Monte Carlo, cálculos geométricos,\n"
            "validación de generadores aleatorios."
        )
        layout.addWidget(texto_teoria)
        
        # Info adicional
        info_label = QLabel("Este problema es icónico: fue uno de los primeros usos\n"
                           "del método Monte Carlo en la década de 1940.")
        info_label.setStyleSheet("color: #3498db; font-style: italic;")
        layout.addWidget(info_label)
        
        # Parámetros de simulación
        layout.addWidget(self.crear_parametros_simulacion())
        
        return widget
    
    def crear_config_colas(self):
        """Configuración para SISTEMA DE COLAS"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        label_titulo = QLabel("Configuración de Sistema de Colas M/M/1")
        label_titulo.setObjectName("subtituloSeccion")
        layout.addWidget(label_titulo)
        
        # Teoría
        texto_teoria = QTextEdit()
        texto_teoria.setReadOnly(True)
        texto_teoria.setMaximumHeight(150)
        texto_teoria.setText(
            "TEORÍA:\n"
            "Sistema M/M/1: 1 servidor, llegadas y servicios exponenciales.\n"
            "- λ: Tasa de llegada (clientes/tiempo)\n"
            "- μ: Tasa de servicio (clientes atendidos/tiempo)\n"
            "- ρ = λ/μ: Factor de utilización (debe ser < 1 para estabilidad)\n\n"
            "Fórmulas teóricas (Little):\n"
            "• Lq = ρ²/(1-ρ)  : Clientes promedio en cola\n"
            "• Wq = ρ/[μ(1-ρ)] : Tiempo promedio en cola\n\n"
            "APLICACIÓN: Bancos, call centers, servidores web, tráfico."
        )
        layout.addWidget(texto_teoria)
        
        # Parámetros
        grupo_params = QGroupBox("Parámetros del Sistema")
        layout_params = QGridLayout()
        
        layout_params.addWidget(QLabel("Tasa de llegada (λ):"), 0, 0)
        self.spin_lambda = QDoubleSpinBox()
        self.spin_lambda.setMinimum(0.1)
        self.spin_lambda.setMaximum(10)
        self.spin_lambda.setSingleStep(0.1)
        self.spin_lambda.setValue(0.8)
        self.spin_lambda.setDecimals(2)
        layout_params.addWidget(self.spin_lambda, 0, 1)
        
        layout_params.addWidget(QLabel("Tasa de servicio (μ):"), 1, 0)
        self.spin_mu = QDoubleSpinBox()
        self.spin_mu.setMinimum(0.1)
        self.spin_mu.setMaximum(10)
        self.spin_mu.setSingleStep(0.1)
        self.spin_mu.setValue(1.0)
        self.spin_mu.setDecimals(2)
        layout_params.addWidget(self.spin_mu, 1, 1)
        
        layout_params.addWidget(QLabel("Tiempo de simulación:"), 2, 0)
        self.spin_tiempo_sim = QSpinBox()
        self.spin_tiempo_sim.setMinimum(10)
        self.spin_tiempo_sim.setMaximum(10000)
        self.spin_tiempo_sim.setValue(500)
        layout_params.addWidget(self.spin_tiempo_sim, 2, 1)
        
        # Advertencia de estabilidad
        self.label_estabilidad = QLabel("")
        self.label_estabilidad.setWordWrap(True)
        layout_params.addWidget(self.label_estabilidad, 3, 0, 1, 2)
        
        self.spin_lambda.valueChanged.connect(self.actualizar_estabilidad)
        self.spin_mu.valueChanged.connect(self.actualizar_estabilidad)
        self.actualizar_estabilidad()
        
        grupo_params.setLayout(layout_params)
        layout.addWidget(grupo_params)
        
        # Parámetros de simulación
        grupo_sim = QGroupBox("Parámetros de Simulación")
        layout_sim = QGridLayout()
        
        layout_sim.addWidget(QLabel("Velocidad de animación:"), 0, 0)
        self.slider_velocidad_colas = QSlider(Qt.Orientation.Horizontal)
        self.slider_velocidad_colas.setMinimum(1)
        self.slider_velocidad_colas.setMaximum(100)
        self.slider_velocidad_colas.setValue(50)
        layout_sim.addWidget(self.slider_velocidad_colas, 0, 1)
        
        self.check_semilla_manual_colas = QCheckBox("Usar semilla personalizada")
        layout_sim.addWidget(self.check_semilla_manual_colas, 1, 0)
        
        self.input_semilla_colas = QLineEdit()
        self.input_semilla_colas.setPlaceholderText("Semilla")
        self.input_semilla_colas.setEnabled(False)
        self.check_semilla_manual_colas.toggled.connect(lambda c: self.input_semilla_colas.setEnabled(c))
        layout_sim.addWidget(self.input_semilla_colas, 1, 1)
        
        grupo_sim.setLayout(layout_sim)
        layout.addWidget(grupo_sim)
        
        return widget
    
    def actualizar_estabilidad(self):
        """Actualiza el mensaje de estabilidad del sistema de colas"""
        lambda_val = self.spin_lambda.value()
        mu_val = self.spin_mu.value()
        rho = lambda_val / mu_val if mu_val > 0 else float('inf')
        
        if rho < 1:
            self.label_estabilidad.setText(f"✅ Sistema ESTABLE (ρ = {rho:.3f} < 1)")
            self.label_estabilidad.setStyleSheet("color: green; font-weight: bold;")
        else:
            self.label_estabilidad.setText(f"⚠️ Sistema INESTABLE (ρ = {rho:.3f} ≥ 1) - La cola crecerá indefinidamente")
            self.label_estabilidad.setStyleSheet("color: red; font-weight: bold;")
    
    def crear_parametros_simulacion(self, label="Número de iteraciones:"):
        """Crea los parámetros comunes de simulación"""
        grupo_simulacion = QGroupBox("Parámetros de Simulación")
        layout_sim = QGridLayout()
        
        layout_sim.addWidget(QLabel(label), 0, 0)
        self.spin_iteraciones = QSpinBox()
        self.spin_iteraciones.setMinimum(100)
        self.spin_iteraciones.setMaximum(100000)
        self.spin_iteraciones.setSingleStep(1000)
        self.spin_iteraciones.setValue(5000)
        layout_sim.addWidget(self.spin_iteraciones, 0, 1)
        
        layout_sim.addWidget(QLabel("Velocidad de animación:"), 1, 0)
        self.slider_velocidad = QSlider(Qt.Orientation.Horizontal)
        self.slider_velocidad.setMinimum(1)
        self.slider_velocidad.setMaximum(100)
        self.slider_velocidad.setValue(50)
        layout_sim.addWidget(self.slider_velocidad, 1, 1)
        
        self.check_semilla_manual = QCheckBox("Usar semilla personalizada")
        layout_sim.addWidget(self.check_semilla_manual, 2, 0)
        
        self.input_semilla = QLineEdit()
        self.input_semilla.setPlaceholderText("Semilla")
        self.input_semilla.setEnabled(False)
        self.check_semilla_manual.toggled.connect(lambda c: self.input_semilla.setEnabled(c))
        layout_sim.addWidget(self.input_semilla, 2, 1)
        
        grupo_simulacion.setLayout(layout_sim)
        return grupo_simulacion
    
    def crear_seccion_visualizacion(self):
        """Crea la sección de visualización"""
        contenedor = QFrame()
        contenedor.setObjectName("contenedorResultados")
        contenedor.setMinimumHeight(650)
        layout = QVBoxLayout(contenedor)
        
        self.tabs_visualizacion = QTabWidget()
        
        # Tab 1: Animación Monte Carlo
        self.tab_animacion = QWidget()
        layout_animacion = QVBoxLayout(self.tab_animacion)
        layout_animacion.setContentsMargins(5, 5, 5, 5)
        
        self.graficador_animacion = GraficadorMonteCarloAnimado(modo_oscuro=self.modo_oscuro)
        self.graficador_animacion.setMinimumHeight(550)
        layout_animacion.addWidget(self.graficador_animacion)
        
        self.label_info_animacion = QLabel("Estimación actual: -- | Iteración: 0/0")
        self.label_info_animacion.setAlignment(Qt.AlignmentFlag.AlignCenter)
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.label_info_animacion.setFont(font)
        self.label_info_animacion.setMinimumHeight(40)
        layout_animacion.addWidget(self.label_info_animacion)
        
        self.tabs_visualizacion.addTab(self.tab_animacion, "🎬 Animación")
        
        # Tab 2: Convergencia
        self.tab_convergencia = QWidget()
        layout_convergencia = QVBoxLayout(self.tab_convergencia)
        layout_convergencia.setContentsMargins(5, 5, 5, 5)
        self.graficador_convergencia = GraficadorConvergencia(modo_oscuro=self.modo_oscuro)
        self.graficador_convergencia.setMinimumHeight(550)
        layout_convergencia.addWidget(self.graficador_convergencia)
        self.tabs_visualizacion.addTab(self.tab_convergencia, "📈 Convergencia")
        
        # Tab 3: Resultados
        self.tab_resultados = QWidget()
        layout_resultados = QVBoxLayout(self.tab_resultados)
        self.text_resultados = QTextEdit()
        self.text_resultados.setReadOnly(True)
        self.text_resultados.setPlaceholderText("Los resultados aparecerán aquí...")
        self.text_resultados.setMinimumHeight(500)
        layout_resultados.addWidget(self.text_resultados)
        self.tabs_visualizacion.addTab(self.tab_resultados, "📋 Resultados")
        
        layout.addWidget(self.tabs_visualizacion)
        
        return contenedor
    
    def crear_botones_accion(self):
        """Crea los botones de acción"""
        contenedor = QFrame()
        layout = QHBoxLayout(contenedor)
        
        self.boton_iniciar = QPushButton("▶️ Iniciar Simulación")
        self.boton_iniciar.setObjectName("botonPrimario")
        self.boton_iniciar.clicked.connect(self.iniciar_simulacion)
        layout.addWidget(self.boton_iniciar)
        
        self.boton_pausar = QPushButton("⏸️ Pausar")
        self.boton_pausar.setObjectName("botonSecundario")
        self.boton_pausar.setEnabled(False)
        self.boton_pausar.clicked.connect(self.pausar_simulacion)
        layout.addWidget(self.boton_pausar)
        
        self.boton_reanudar = QPushButton("⏯️ Reanudar")
        self.boton_reanudar.setObjectName("botonExito")
        self.boton_reanudar.setEnabled(False)
        self.boton_reanudar.clicked.connect(self.reanudar_simulacion)
        layout.addWidget(self.boton_reanudar)
        
        self.boton_exportar = QPushButton("💾 Exportar Resultados")
        self.boton_exportar.setObjectName("botonSecundario")
        self.boton_exportar.setEnabled(False)
        self.boton_exportar.clicked.connect(self.exportar_resultados)
        layout.addWidget(self.boton_exportar)
        
        self.boton_limpiar = QPushButton("🗑️ Limpiar")
        self.boton_limpiar.setObjectName("botonAdvertencia")
        self.boton_limpiar.clicked.connect(self.limpiar_simulacion)
        layout.addWidget(self.boton_limpiar)
        
        return contenedor
    
    def toggle_tipo_funcion(self, checked):
        """Cambia entre función predefinida y personalizada"""
        self.contenedor_predefinidas.setEnabled(checked)
        self.contenedor_personalizada.setEnabled(not checked)
    
    def cambiar_funcion_predefinida(self, index):
        """Cambia la función predefinida seleccionada"""
        clave = self.combo_funciones.itemData(index)
        if clave:
            try:
                funcion, a, b, valor_max, valor_real, descripcion = \
                    FuncionesPredefinidasMonteCarlo.obtener_funcion(clave)
                
                self.funcion_actual = funcion
                self.a = a
                self.b = b
                self.valor_max = valor_max
                self.valor_real = valor_real
                self.descripcion_funcion = descripcion
                
            except Exception as e:
                QMessageBox.warning(self, "Error", f"Error al cargar función: {str(e)}")
    
    def iniciar_simulacion(self):
        """Inicia la simulación según el tipo de problema"""
        try:
            # Obtener semilla
            semilla = None
            if self.tipo_problema in ["integracion", "ruina", "pi"]:
                if self.check_semilla_manual.isChecked():
                    try:
                        semilla = int(self.input_semilla.text())
                    except ValueError:
                        QMessageBox.warning(self, "Error", "La semilla debe ser un número entero")
                        return
            elif self.tipo_problema == "colas":
                if self.check_semilla_manual_colas.isChecked():
                    try:
                        semilla = int(self.input_semilla_colas.text())
                    except ValueError:
                        QMessageBox.warning(self, "Error", "La semilla debe ser un número entero")
                        return
            
            # Iniciar según tipo de problema
            if self.tipo_problema == "integracion":
                self.iniciar_simulacion_integracion(semilla)
            elif self.tipo_problema == "ruina":
                self.iniciar_simulacion_ruina(semilla)
            elif self.tipo_problema == "pi":
                self.iniciar_simulacion_pi(semilla)
            elif self.tipo_problema == "colas":
                self.iniciar_simulacion_colas(semilla)
            
        except Exception as e:
            QMessageBox.critical(self, "Error", 
                                f"Error al iniciar simulación:\n{str(e)}\n\n{traceback.format_exc()}")
    
    def iniciar_simulacion_integracion(self, semilla):
        """Inicia simulación de integración"""
        # Obtener función
        if self.radio_predefinida.isChecked():
            if not self.funcion_actual:
                QMessageBox.warning(self, "Error", "Seleccione una función")
                return
        else:
            expresion = self.input_expresion.text().strip()
            if not expresion:
                QMessageBox.warning(self, "Error", "Ingrese una expresión")
                return
            
            try:
                self.funcion_actual = FuncionesPredefinidasMonteCarlo.crear_funcion_personalizada(expresion)
                self.a = self.spin_a.value()
                self.b = self.spin_b.value()
                self.valor_max = self.spin_max.value()
                self.valor_real = CalculadorIntegralReal.simpson(self.funcion_actual, self.a, self.b)
                self.descripcion_funcion = f"f(x) = {expresion}"
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Error en la expresión:\n{str(e)}")
                return
        
        # Crear simulación
        self.simulacion = IntegracionMonteCarlo(
            self.funcion_actual, self.a, self.b, self.valor_max, semilla
        )
        
        # Inicializar gráfico
        self.graficador_animacion.inicializar_grafico(
            self.funcion_actual, self.a, self.b, self.valor_max, self.descripcion_funcion
        )
        
        self.configurar_animacion()
    
    def iniciar_simulacion_ruina(self, semilla):
        """Inicia simulación de ruina del jugador"""
        self.capital_inicial = self.spin_capital.value()
        self.meta = self.spin_meta.value()
        self.prob_ganar = self.spin_prob_ganar.value()
        
        if self.capital_inicial >= self.meta:
            QMessageBox.warning(self, "Error", "El capital inicial debe ser menor que la meta")
            return
        
        # Crear simulación
        self.simulacion = RuinaJugador(
            self.capital_inicial, self.meta, self.prob_ganar, semilla
        )
        
        # Inicializar gráfico
        self.graficador_animacion.inicializar_grafico_ruina(
            self.capital_inicial, self.meta
        )
        
        self.configurar_animacion()
    
    def iniciar_simulacion_pi(self, semilla):
        """Inicia simulación de estimación de π"""
        # Crear simulación
        self.simulacion = EstimacionPi(semilla)
        
        # Inicializar gráfico
        self.graficador_animacion.inicializar_grafico_pi()
        
        self.configurar_animacion()
    
    def iniciar_simulacion_colas(self, semilla):
        """Inicia simulación de sistema de colas"""
        self.tasa_llegada = self.spin_lambda.value()
        self.tasa_servicio = self.spin_mu.value()
        self.tiempo_simulacion = self.spin_tiempo_sim.value()
        
        if self.tasa_llegada >= self.tasa_servicio:
            respuesta = QMessageBox.question(
                self, "Sistema Inestable",
                "⚠️ El sistema es inestable (λ ≥ μ).\n"
                "La cola crecerá indefinidamente.\n\n"
                "¿Desea continuar de todos modos?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            if respuesta == QMessageBox.StandardButton.No:
                return
        
        # Crear simulación
        self.simulacion = SistemaColas(
            self.tasa_llegada, self.tasa_servicio, semilla
        )
        
        # Inicializar gráfico
        self.graficador_animacion.inicializar_grafico_colas()
        
        # Para colas, ejecutamos directamente (no es iterativo como los otros)
        self.ejecutar_simulacion_colas()
    
    def ejecutar_simulacion_colas(self):
        """Ejecuta la simulación de colas completa"""
        self.boton_iniciar.setEnabled(False)
        self.label_info_animacion.setText("Ejecutando simulación de colas...")
        
        # Ejecutar simulación
        stats = self.simulacion.ejecutar(self.tiempo_simulacion)
        
        # Actualizar gráfico
        if self.simulacion.historial_tiempos and self.simulacion.historial_longitud:
            self.graficador_animacion.actualizar_grafico_colas(
                self.simulacion.historial_tiempos,
                self.simulacion.historial_longitud
            )
        
        # Mostrar resultados
        self.mostrar_resultados_colas(stats)
        
        self.boton_iniciar.setEnabled(True)
        self.boton_exportar.setEnabled(True)
        self.label_info_animacion.setText(f"Simulación completada - {stats['clientes_atendidos']} clientes atendidos")
    
    def configurar_animacion(self):
        """Configura la animación para problemas iterativos"""
        self.total_iteraciones = self.spin_iteraciones.value()
        self.iteracion_actual = 0
        
        # Calcular tamaño de paso
        velocidad = self.slider_velocidad.value()
        self.paso_iteracion = max(1, int(self.total_iteraciones / (100 - velocidad + 1)))
        
        # Deshabilitar controles
        self.boton_iniciar.setEnabled(False)
        self.boton_pausar.setEnabled(True)
        self.boton_reanudar.setEnabled(False)
        
        # Iniciar timer
        intervalo = max(10, 200 - velocidad * 2)
        self.timer_animacion.start(intervalo)
    
    def paso_animacion(self):
        """Ejecuta un paso de la animación"""
        if self.iteracion_actual >= self.total_iteraciones:
            self.finalizar_simulacion()
            return
        
        iteraciones_este_paso = min(self.paso_iteracion, 
                                    self.total_iteraciones - self.iteracion_actual)
        
        if self.tipo_problema == "integracion":
            self.paso_animacion_integracion(iteraciones_este_paso)
        elif self.tipo_problema == "ruina":
            self.paso_animacion_ruina(iteraciones_este_paso)
        elif self.tipo_problema == "pi":
            self.paso_animacion_pi(iteraciones_este_paso)
    
    def paso_animacion_integracion(self, pasos):
        """Paso de animación para integración"""
        for _ in range(pasos):
            x = self.a + (self.b - self.a) * self.simulacion.generador.siguiente()
            y = self.valor_max * self.simulacion.generador.siguiente()
            
            valor_funcion = self.funcion_actual(x)
            
            if y <= valor_funcion:
                self.simulacion.puntos_dentro += 1
                if len(self.simulacion.puntos_x_dentro) < 5000:
                    self.simulacion.puntos_x_dentro.append(x)
                    self.simulacion.puntos_y_dentro.append(y)
            else:
                self.simulacion.puntos_fuera += 1
                if len(self.simulacion.puntos_x_fuera) < 5000:
                    self.simulacion.puntos_x_fuera.append(x)
                    self.simulacion.puntos_y_fuera.append(y)
            
            self.iteracion_actual += 1
        
        puntos = self.simulacion.obtener_puntos()
        self.graficador_animacion.actualizar_puntos(puntos['dentro'], puntos['fuera'])
        
        if self.iteracion_actual > 0:
            proporcion = self.simulacion.puntos_dentro / self.iteracion_actual
            area_rectangulo = (self.b - self.a) * self.valor_max
            estimacion = proporcion * area_rectangulo
            
            self.simulacion.historial_iteraciones.append(self.iteracion_actual)
            self.simulacion.historial_estimaciones.append(estimacion)
            
            error_abs = abs(estimacion - self.valor_real) if self.valor_real else 0
            error_rel = (error_abs / self.valor_real * 100) if self.valor_real and self.valor_real != 0 else 0
            
            texto_info = f"Estimación: {estimacion:.6f}"
            if self.valor_real:
                texto_info += f" | Valor real: {self.valor_real:.6f} | Error: {error_rel:.2f}%"
            texto_info += f" | Iteración: {self.iteracion_actual}/{self.total_iteraciones}"
            
            self.label_info_animacion.setText(texto_info)
    
    def paso_animacion_ruina(self, pasos):
        """Paso de animación para ruina del jugador"""
        for _ in range(pasos):
            exito, trayectoria, duracion = self.simulacion.simular_partida()
            
            if exito:
                self.simulacion.exitos += 1
            else:
                self.simulacion.ruinas += 1
            
            self.simulacion.duraciones.append(duracion)
            
            if len(self.simulacion.trayectorias) < 100:
                self.simulacion.trayectorias.append(trayectoria)
            
            self.iteracion_actual += 1
        
        # Actualizar gráfico con trayectorias
        self.graficador_animacion.actualizar_trayectorias_ruina(self.simulacion.trayectorias)
        
        if self.iteracion_actual > 0:
            prob_exito = self.simulacion.exitos / self.iteracion_actual
            prob_teorica = self.simulacion.probabilidad_teorica()
            
            self.simulacion.historial_iteraciones.append(self.iteracion_actual)
            self.simulacion.historial_estimaciones.append(prob_exito)
            
            texto_info = f"P(éxito): {prob_exito:.4f} | Teórica: {prob_teorica:.4f} | "
            texto_info += f"Éxitos: {self.simulacion.exitos} | Ruinas: {self.simulacion.ruinas} | "
            texto_info += f"Partida: {self.iteracion_actual}/{self.total_iteraciones}"
            
            self.label_info_animacion.setText(texto_info)
    
    def paso_animacion_pi(self, pasos):
        """Paso de animación para estimación de π"""
        for _ in range(pasos):
            x = 2 * self.simulacion.generador.siguiente() - 1
            y = 2 * self.simulacion.generador.siguiente() - 1
            
            distancia_cuadrada = x**2 + y**2
            
            if distancia_cuadrada <= 1:
                self.simulacion.puntos_dentro += 1
                if len(self.simulacion.puntos_x_dentro) < 5000:
                    self.simulacion.puntos_x_dentro.append(x)
                    self.simulacion.puntos_y_dentro.append(y)
            else:
                self.simulacion.puntos_fuera += 1
                if len(self.simulacion.puntos_x_fuera) < 5000:
                    self.simulacion.puntos_x_fuera.append(x)
                    self.simulacion.puntos_y_fuera.append(y)
            
            self.iteracion_actual += 1
        
        puntos = self.simulacion.obtener_puntos()
        self.graficador_animacion.actualizar_puntos(puntos['dentro'], puntos['fuera'])
        
        if self.iteracion_actual > 0:
            pi_estimado = 4 * self.simulacion.puntos_dentro / self.iteracion_actual
            
            self.simulacion.historial_iteraciones.append(self.iteracion_actual)
            self.simulacion.historial_estimaciones.append(pi_estimado)
            
            error_abs = abs(pi_estimado - np.pi)
            error_rel = (error_abs / np.pi) * 100
            
            texto_info = f"π estimado: {pi_estimado:.6f} | π real: {np.pi:.6f} | Error: {error_rel:.2f}% | "
            texto_info += f"Iteración: {self.iteracion_actual}/{self.total_iteraciones}"
            
            self.label_info_animacion.setText(texto_info)
    
    def pausar_simulacion(self):
        """Pausa la simulación"""
        self.timer_animacion.stop()
        self.boton_pausar.setEnabled(False)
        self.boton_reanudar.setEnabled(True)
    
    def reanudar_simulacion(self):
        """Reanuda la simulación"""
        velocidad = self.slider_velocidad.value()
        intervalo = max(10, 200 - velocidad * 2)
        self.timer_animacion.start(intervalo)
        self.boton_pausar.setEnabled(True)
        self.boton_reanudar.setEnabled(False)
    
    def finalizar_simulacion(self):
        """Finaliza la simulación y muestra resultados"""
        self.timer_animacion.stop()
        
        if self.tipo_problema == "integracion":
            self.mostrar_resultados_integracion()
        elif self.tipo_problema == "ruina":
            self.mostrar_resultados_ruina()
        elif self.tipo_problema == "pi":
            self.mostrar_resultados_pi()
        
        # Gráfico de convergencia
        iteraciones, estimaciones = self.simulacion.obtener_historial()
        valor_ref = None
        titulo = ""
        
        if self.tipo_problema == "integracion":
            valor_ref = self.valor_real
            titulo = "Convergencia de la Estimación Monte Carlo"
        elif self.tipo_problema == "ruina":
            valor_ref = self.simulacion.probabilidad_teorica()
            titulo = "Convergencia de la Probabilidad de Éxito"
        elif self.tipo_problema == "pi":
            valor_ref = np.pi
            titulo = "Convergencia de la Estimación de π"
        
        self.graficador_convergencia.graficar(iteraciones, estimaciones, valor_ref, titulo)
        
        self.boton_iniciar.setEnabled(True)
        self.boton_pausar.setEnabled(False)
        self.boton_reanudar.setEnabled(False)
        self.boton_exportar.setEnabled(True)
    
    def mostrar_resultados_integracion(self):
        """Muestra resultados de integración"""
        stats = self.simulacion.obtener_estadisticas(self.total_iteraciones)
        
        texto = "=" * 70 + "\n"
        texto += "RESULTADOS DE LA SIMULACIÓN MONTE CARLO - INTEGRACIÓN\n"
        texto += "=" * 70 + "\n\n"
        texto += f"Función: {self.descripcion_funcion}\n"
        texto += f"Intervalo: [{self.a}, {self.b}]\n"
        texto += f"Iteraciones totales: {stats['iteraciones']}\n"
        texto += f"Puntos dentro de la curva: {stats['puntos_dentro']}\n"
        texto += f"Puntos fuera de la curva: {stats['puntos_fuera']}\n"
        texto += f"Proporción: {stats['proporcion']:.6f}\n\n"
        
        texto += f"Área del rectángulo: {stats['area_rectangulo']:.6f}\n"
        texto += f"Área estimada (Monte Carlo): {stats['area_estimada']:.6f}\n"
        
        if self.valor_real:
            error_abs = abs(stats['area_estimada'] - self.valor_real)
            error_rel = (error_abs / self.valor_real * 100) if self.valor_real != 0 else 0
            texto += f"Valor real de la integral: {self.valor_real:.6f}\n"
            texto += f"Error absoluto: {error_abs:.6f}\n"
            texto += f"Error relativo: {error_rel:.2f}%\n"
        
        texto += f"\nSemilla utilizada: {stats['semilla_usada']}\n"
        
        self.text_resultados.setText(texto)
    
    def mostrar_resultados_ruina(self):
        """Muestra resultados de ruina del jugador"""
        stats = self.simulacion.obtener_estadisticas(self.total_iteraciones)
        
        texto = "=" * 70 + "\n"
        texto += "RESULTADOS DE LA SIMULACIÓN MONTE CARLO - RUINA DEL JUGADOR\n"
        texto += "=" * 70 + "\n\n"
        texto += f"Capital inicial: ${self.capital_inicial}\n"
        texto += f"Meta: ${self.meta}\n"
        texto += f"Probabilidad de ganar cada apuesta: {self.prob_ganar:.3f}\n"
        texto += f"Partidas simuladas: {stats['partidas']}\n\n"
        
        texto += f"Resultados:\n"
        texto += f"  • Éxitos (llegó a la meta): {stats['exitos']}\n"
        texto += f"  • Ruinas (llegó a $0): {stats['ruinas']}\n\n"
        
        texto += f"Probabilidad de éxito (Monte Carlo): {stats['prob_exito']:.6f}\n"
        texto += f"Probabilidad teórica: {stats['prob_teorica']:.6f}\n"
        texto += f"Error absoluto: {stats['error']:.6f}\n\n"
        
        texto += f"Duración de las partidas:\n"
        texto += f"  • Promedio: {stats['duracion_promedio']:.2f} apuestas\n"
        texto += f"  • Mínima: {stats['duracion_min']} apuestas\n"
        texto += f"  • Máxima: {stats['duracion_max']} apuestas\n\n"
        
        texto += f"Semilla utilizada: {stats['semilla_usada']}\n"
        
        self.text_resultados.setText(texto)
    
    def mostrar_resultados_pi(self):
        """Muestra resultados de estimación de π"""
        stats = self.simulacion.obtener_estadisticas(self.total_iteraciones)
        
        texto = "=" * 70 + "\n"
        texto += "RESULTADOS DE LA SIMULACIÓN MONTE CARLO - ESTIMACIÓN DE π\n"
        texto += "=" * 70 + "\n\n"
        texto += f"Iteraciones totales: {stats['iteraciones']}\n"
        texto += f"Puntos dentro del círculo: {stats['puntos_dentro']}\n"
        texto += f"Puntos fuera del círculo: {stats['puntos_fuera']}\n\n"
        
        texto += f"π estimado (Monte Carlo): {stats['pi_estimado']:.10f}\n"
        texto += f"π real: {stats['pi_real']:.10f}\n"
        texto += f"Error absoluto: {stats['error_absoluto']:.10f}\n"
        texto += f"Error relativo: {stats['error_relativo']:.4f}%\n\n"
        
        texto += f"Semilla utilizada: {stats['semilla_usada']}\n\n"
        
        texto += "NOTA:\n"
        texto += "La precisión mejora con √N iteraciones.\n"
        texto += f"Con {stats['iteraciones']} puntos, el error teórico esperado es ≈ {1/np.sqrt(stats['iteraciones']):.6f}\n"
        
        self.text_resultados.setText(texto)
    
    def mostrar_resultados_colas(self, stats):
        """Muestra resultados de sistema de colas"""
        texto = "=" * 70 + "\n"
        texto += "RESULTADOS DE LA SIMULACIÓN MONTE CARLO - SISTEMA DE COLAS M/M/1\n"
        texto += "=" * 70 + "\n\n"
        
        texto += "PARÁMETROS DEL SISTEMA:\n"
        texto += f"  • Tasa de llegada (λ): {stats['tasa_llegada']:.2f} clientes/tiempo\n"
        texto += f"  • Tasa de servicio (μ): {stats['tasa_servicio']:.2f} clientes/tiempo\n"
        texto += f"  • Factor de utilización (ρ): {stats['utilizacion']:.4f}\n"
        texto += f"  • Estado del sistema: {'ESTABLE ✅' if stats['estable'] else 'INESTABLE ⚠️'}\n"
        texto += f"  • Tiempo simulado: {self.tiempo_simulacion} unidades\n\n"
        
        texto += "RESULTADOS DE LA SIMULACIÓN:\n"
        texto += f"  • Clientes atendidos: {stats['clientes_atendidos']}\n"
        texto += f"  • Tiempo promedio en cola: {stats['tiempo_espera_promedio']:.4f}\n"
        texto += f"  • Longitud promedio de cola: {stats['longitud_cola_promedio']:.4f}\n\n"
        
        if stats['estable']:
            texto += "VALORES TEÓRICOS (Fórmulas de Little):\n"
            texto += f"  • Tiempo promedio en cola (Wq): {stats['tiempo_espera_teorico']:.4f}\n"
            texto += f"  • Longitud promedio de cola (Lq): {stats['longitud_cola_teorica']:.4f}\n"
            texto += f"  • Clientes en sistema (L): {stats['clientes_en_sistema_teorico']:.4f}\n\n"
            
            error_wq = abs(stats['tiempo_espera_promedio'] - stats['tiempo_espera_teorico'])
            error_lq = abs(stats['longitud_cola_promedio'] - stats['longitud_cola_teorica'])
            
            texto += "COMPARACIÓN:\n"
            texto += f"  • Error en Wq: {error_wq:.4f}\n"
            texto += f"  • Error en Lq: {error_lq:.4f}\n"
        else:
            texto += "⚠️ SISTEMA INESTABLE:\n"
            texto += "Cuando ρ ≥ 1, el sistema no tiene equilibrio.\n"
            texto += "La cola crece indefinidamente con el tiempo.\n"
        
        texto += f"\nSemilla utilizada: {stats['semilla_usada']}\n"
        
        self.text_resultados.setText(texto)
    
    def exportar_resultados(self):
        """Exporta los resultados de la simulación"""
        if not self.simulacion:
            QMessageBox.warning(self, "Sin resultados", "No hay resultados para exportar")
            return
        
        opciones = QFileDialog.Option.DontUseNativeDialog
        filtros = "Archivos de texto (*.txt)"
        
        nombre_archivo, _ = QFileDialog.getSaveFileName(
            self, "Exportar resultados", "", filtros, options=opciones
        )
        
        if nombre_archivo:
            try:
                if not nombre_archivo.endswith('.txt'):
                    nombre_archivo += '.txt'
                
                with open(nombre_archivo, 'w', encoding='utf-8') as archivo:
                    archivo.write(self.text_resultados.toPlainText())
                    
                    # Agregar historial de convergencia
                    archivo.write("\n\n" + "=" * 70 + "\n")
                    archivo.write("HISTORIAL DE CONVERGENCIA\n")
                    archivo.write("=" * 70 + "\n\n")
                    
                    iteraciones, estimaciones = self.simulacion.obtener_historial()
                    archivo.write(f"{'Iteración':<15} {'Estimación':<15}\n")
                    archivo.write("-" * 30 + "\n")
                    
                    for it, est in zip(iteraciones, estimaciones):
                        archivo.write(f"{it:<15} {est:<15.6f}\n")
                
                QMessageBox.information(self, "Exportación exitosa", 
                                       f"Resultados exportados a:\n{nombre_archivo}")
                
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Error al exportar:\n{str(e)}")
    
    def limpiar_simulacion(self):
        """Limpia la simulación actual"""
        self.timer_animacion.stop()
        self.simulacion = None
        self.iteracion_actual = 0
        self.total_iteraciones = 0
        
        self.label_info_animacion.setText("Estimación actual: -- | Iteración: 0/0")
        self.text_resultados.clear()
        
        self.boton_iniciar.setEnabled(True)
        self.boton_pausar.setEnabled(False)
        self.boton_reanudar.setEnabled(False)
        self.boton_exportar.setEnabled(False)
        
        # Reinicializar gráfico según tipo de problema
        if self.tipo_problema == "integracion" and self.funcion_actual:
            self.graficador_animacion.inicializar_grafico(
                self.funcion_actual, self.a, self.b, self.valor_max, self.descripcion_funcion
            )
        elif self.tipo_problema == "ruina":
            self.graficador_animacion.inicializar_grafico_ruina(
                self.spin_capital.value(), self.spin_meta.value()
            )
        elif self.tipo_problema == "pi":
            self.graficador_animacion.inicializar_grafico_pi()
        elif self.tipo_problema == "colas":
            self.graficador_animacion.inicializar_grafico_colas()
    
    def cambiar_tema(self, modo_oscuro):
        """Cambia el tema de los gráficos"""
        self.modo_oscuro = modo_oscuro
        self.graficador_animacion.cambiar_tema(modo_oscuro)
        self.graficador_convergencia.cambiar_tema(modo_oscuro)
        
        # Redibujar según problema actual
        if self.tipo_problema == "integracion" and self.funcion_actual:
            self.graficador_animacion.inicializar_grafico(
                self.funcion_actual, self.a, self.b, self.valor_max, self.descripcion_funcion
            )
            
            if self.simulacion and self.iteracion_actual > 0:
                puntos = self.simulacion.obtener_puntos()
                self.graficador_animacion.actualizar_puntos(puntos['dentro'], puntos['fuera'])
        
        elif self.tipo_problema == "ruina":
            capital = self.spin_capital.value() if hasattr(self, 'spin_capital') else 50
            meta = self.spin_meta.value() if hasattr(self, 'spin_meta') else 100
            self.graficador_animacion.inicializar_grafico_ruina(capital, meta)
            
            if self.simulacion and hasattr(self.simulacion, 'trayectorias') and self.simulacion.trayectorias:
                self.graficador_animacion.actualizar_trayectorias_ruina(self.simulacion.trayectorias)
        
        elif self.tipo_problema == "pi":
            self.graficador_animacion.inicializar_grafico_pi()
            
            if self.simulacion and self.iteracion_actual > 0:
                puntos = self.simulacion.obtener_puntos()
                self.graficador_animacion.actualizar_puntos(puntos['dentro'], puntos['fuera'])
        
        elif self.tipo_problema == "colas":
            self.graficador_animacion.inicializar_grafico_colas()
            
            if self.simulacion and hasattr(self.simulacion, 'historial_tiempos'):
                if self.simulacion.historial_tiempos and self.simulacion.historial_longitud:
                    self.graficador_animacion.actualizar_grafico_colas(
                        self.simulacion.historial_tiempos,
                        self.simulacion.historial_longitud
                    )